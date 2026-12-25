"""C66: a certificate that, under Schinzel's Hypothesis H, the 5 graphs of C65 have uniform
labellings, so that C50 (K1) is false under H.

Pre-registration and the conditional argument: drafts/2026-12-24-hypothesis-H.md. This script
checks 224 explicit polynomials per graph for the hypotheses of H, and the graph hypotheses of
C62. Fixed prime divisors are checked here for r <= 392; for r > 392 the draft excludes them
from content 1 and total degree 392. It does not look for a labelling.

Polynomials are tuples of integers, lowest degree first.

Run from scripts/:  python hypH.py     (writes results/hypH.json)
"""
import hashlib
import json
import os
import random
import sys
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, prod

from sympy import Poly, Symbol, factor_list, factorint, primerange

import cubic

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 'hypH.json')
SEED = 20261224
DRAW_MAX = 10 ** 6
MAX_DRAWS = 20
DEGREE = 392
SMALL = list(primerange(2, DEGREE + 1))         # 2 and the odd primes r <= 392
M = 4 * prod(SMALL[1:])
M_SMALL = 4 * 3 * 5 * 7                         # sanity check only
TS = (1, 2, 3)
T = Symbol('t')


# --- polynomials --------------------------------------------------------------

def add(f, g):
    n = max(len(f), len(g))
    f, g = f + (0,) * (n - len(f)), g + (0,) * (n - len(g))
    return tuple(a + b for a, b in zip(f, g))


def mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return tuple(out)


def half(f):
    if any(c % 2 for c in f):
        raise ValueError('odd coefficient in a sum: the half is not integral')
    return tuple(c // 2 for c in f)


def at(f, t):
    return sum(c * t ** i for i, c in enumerate(f))


# --- graph and family -----------------------------------------------------------

def graph_checks(adj):
    n = len(adj)
    edges = edges_of(adj)
    return {
        'simple': all(v not in adj[v] and all(v in adj[w] for w in adj[v]) for v in range(n)),
        '3-regular': cubic.is_cubic(adj),
        '14 vertices, 21 edges': (n, len(edges)) == (14, 21),
        'no two vertices with two common neighbours': not cubic.has_4_cycle(adj),
        'two disjoint edges': any(not set(e) & set(f) for e, f in combinations(edges, 2)),
        'only the identity automorphism': cubic.automorphisms(adj) == [tuple(range(n))],
    }


def edges_of(adj):
    return [(u, v) for u in range(len(adj)) for v in sorted(adj[u]) if u < v]


def draw(rng, n):
    return [(rng.randint(1, DRAW_MAX), rng.randint(0, DRAW_MAX)) for _ in range(n)]


def family(adj, ab, m=M):
    """(vertex, adjacent, disjoint): v -> p_v, (v, w, x) -> (p_w + p_x)/2 with w < x
    neighbours of v, (edge, edge) -> (p_u p_w + p_x p_y)/2."""
    p = {v: (1 + m * b, m * a) for v, (a, b) in enumerate(ab)}
    adjacent = {(v, w, x): half(add(p[w], p[x]))
                for v in range(len(adj)) for w, x in combinations(sorted(adj[v]), 2)}
    disjoint = {(e, f): half(add(mul(p[e[0]], p[e[1]]), mul(p[f[0]], p[f[1]])))
                for e, f in combinations(edges_of(adj), 2) if not set(e) & set(f)}
    return p, adjacent, disjoint


def members(fam):
    return [f for part in fam for f in part.values()]


# --- checks: each returns a list of failures ----------------------------------------

def check_counts(fam):
    p, adjacent, disjoint = fam
    got = {'vertex': len(p), 'adjacent': len(adjacent),
           'different neighbour pairs': len({k[1:] for k in adjacent}), 'disjoint': len(disjoint),
           'degree sum': sum(len(f) - 1 for f in members(fam))}
    want = {'vertex': 14, 'adjacent': 42, 'different neighbour pairs': 42, 'disjoint': 168,
            'degree sum': DEGREE}
    return [f'{k}: {got[k]}, expected {want[k]}' for k in want if got[k] != want[k]]


def check_a(fam):
    bad = []
    for part, deg in zip(fam, (1, 1, 2)):
        for key, f in part.items():
            if not all(isinstance(c, int) for c in f) or len(f) != deg + 1:
                bad.append(f'{key}: not an integer polynomial of degree {deg}')
            elif gcd(*f) != 1:
                bad.append(f'{key}: content {gcd(*f)}')
            elif f[-1] <= 0:
                bad.append(f'{key}: leading coefficient not positive')
    return bad


def check_b(fam):
    bad = [f'{key}: not linear' for part in fam[:2] for key, f in part.items()
           if len(f) != 2 or f[1] == 0]
    for key, f in fam[2].items():
        c, b, a = f
        disc = b * b - 4 * a * c
        if disc >= 0 and isqrt(disc) ** 2 == disc:
            bad.append(f'{key}: discriminant is a square')
        _, factors = factor_list(Poly(f[::-1], T))
        if len(factors) != 1 or factors[0][1] != 1 or factors[0][0].degree() != 2:
            bad.append(f'{key}: factor_list finds a factorisation')
    return bad


def constant_mod(f, c, r):
    return (f[0] - c) % r == 0 and all(x % r == 0 for x in f[1:])


def check_c(fam):
    p, adjacent, disjoint = fam
    bad = [f'{key}: not 1 mod {r}' for part in fam for key, f in part.items() for r in SMALL
           if not constant_mod(f, 1, r)]
    bad += [f'{v}: not 1 mod 4' for v, f in p.items() if not constant_mod(f, 1, 4)]
    # the sums, rebuilt from the vertex polynomials
    for v, w, x in adjacent:
        if not constant_mod(add(p[w], p[x]), 2, 4):
            bad.append(f'{(v, w, x)}: sum not 2 mod 4')
    for e, f in disjoint:
        s = add(mul(p[e[0]], p[e[1]]), mul(p[f[0]], p[f[1]]))
        if not constant_mod(s, 2, 4):
            bad.append(f'{(e, f)}: sum not 2 mod 4')
    return bad


def check_d(fam):
    counts = Counter(members(fam))
    return [f'{c} equal polynomials' for c in counts.values() if c > 1]


def check_e(fam):
    bad = [f'{key}: a value <= 2 is not excluded' for part in fam for key, f in part.items()
           if min(f) < 0 or at(f, 1) <= 2]
    bad += [f'{v}: even values' for v, (b, a) in fam[0].items() if a % 2 or b % 2 == 0]
    for (v, (b, a)), (w, (d, c)) in combinations(fam[0].items(), 2):
        # a t + b = c t + d
        if a == c:
            if b == d:
                bad.append(f'{(v, w)}: equal vertex polynomials')
        elif (d - b) % (a - c) == 0 and (d - b) // (a - c) >= 1:
            bad.append(f'{(v, w)}: equal vertex values at t = {(d - b) // (a - c)}')
    return bad


CHECKS = {'counts': check_counts, 'a': check_a, 'b': check_b, 'c': check_c, 'd': check_d,
          'e': check_e}


def run_checks(fam):
    return {name: check(fam) for name, check in CHECKS.items()}


def certificate(i, adj):
    """Draws for graph i until checks (a) to (e) pass, at most MAX_DRAWS times.
    Returns (alpha-beta list or None, the failures of the last draw, the failed draws)."""
    rng = random.Random(f'{SEED}-{i}')
    failed = []
    for number in range(1, MAX_DRAWS + 1):
        ab = draw(rng, len(adj))
        failures = run_checks(family(adj, ab))
        if not any(failures.values()):
            return ab, failures, failed
        failed.append({'draw': number, 'failures': {k: v for k, v in failures.items() if v},
                       'alpha': [a for a, _ in ab], 'beta': [b for _, b in ab]})
    return None, failures, failed


# --- sanity check: D = E u (E + E) at a few t --------------------------------------

def predicted(adj, fam, t):
    """[(kind, element of D, predicted factors)], one entry per edge and per pair of edges."""
    p = {v: at(f, t) for v, f in fam[0].items()}
    edges = edges_of(adj)
    out = [('edge', p[u] * p[w], [p[u], p[w]]) for u, w in edges]
    out += [('double', 2 * p[u] * p[w], [2, p[u], p[w]]) for u, w in edges]
    for e, f in combinations(edges, 2):
        s = p[e[0]] * p[e[1]] + p[f[0]] * p[f[1]]
        common = set(e) & set(f)
        if common:
            (v,) = common
            w, x = sorted(set(e) ^ set(f))
            out.append(('adjacent', s, [2, p[v], at(fam[1][v, w, x], t)]))
        else:
            out.append(('disjoint', s, [2, at(fam[2][e, f], t)]))
    return out


def sanity(adj, ab):
    """Real M: exact products, and trial division up to 1000. Small M: full factorisation."""
    bad, elements = [], Counter()
    for t in TS:
        rows = predicted(adj, family(adj, ab), t)
        if len({d for _, d, _ in rows}) != 21 + 21 + 210:
            bad.append(f't = {t}: elements of D not distinct')
        for kind, d, factors in rows:
            elements['real M'] += 1
            F = factorint(d, limit=1000, use_rho=False, use_pm1=False, use_ecm=False)
            small = {r: e for r, e in F.items() if r <= DEGREE}
            if prod(factors) != d or prod(r ** e for r, e in F.items()) != d:
                bad.append(f't = {t}, {kind}: product differs')
            if small != ({} if kind == 'edge' else {2: 1}):
                bad.append(f't = {t}, {kind}: small primes {small}')
        for kind, d, factors in predicted(adj, family(adj, ab, M_SMALL), t):
            elements['small M'] += 1
            want = sum((Counter(factorint(x)) for x in factors), Counter())
            got = factorint(d)
            if got != dict(want) or got.get(2, 0) != (kind != 'edge'):
                bad.append(f't = {t}, {kind}, small M: {got}, expected {dict(want)}')
    return bad, dict(elements)


def digest(fam):
    """sha256 of the 224 polynomials, in the order of `members`."""
    return hashlib.sha256(json.dumps([list(f) for f in members(fam)]).encode()).hexdigest()


def graphs():
    with open(cubic.RESULTS) as fh:
        return [r['graph6'] for r in json.load(fh)['smallest']['asymmetric']]


def certify(i, s):
    adj = cubic.parse_graph6(s)
    structure = graph_checks(adj)
    ab, failures, failed = certificate(i, adj)
    row = {'graph6': s, 'graph checks': structure, 'failed draws': failed,
           'checks': {k: v or 'pass' for k, v in failures.items()}}
    if ab is None:
        return row | {'pass': False}
    bad, elements = sanity(adj, ab)
    return row | {'alpha': [a for a, _ in ab], 'beta': [b for _, b in ab],
                  'polynomials': len(members(family(adj, ab))),
                  'sha256 of the polynomials': digest(family(adj, ab)),
                  'sanity': bad or 'pass', 'sanity elements': elements,
                  'pass': all(structure.values()) and not bad}


if __name__ == '__main__':
    commit = cubic.git('rev-parse', 'HEAD')
    dirty = bool(cubic.git('status', '--porcelain', '--untracked-files=no'))
    rows = []
    for i, s in enumerate(graphs()):
        rows.append(certify(i, s))
        print(s, 'pass' if rows[-1]['pass'] else 'FAIL', 'failed draws:',
              [(d['draw'], d['failures']) for d in rows[-1]['failed draws']], flush=True)
    payload = {'commit': commit, 'dirty': dirty, 'script': 'scripts/hypH.py',
               'parameters': {'seed': SEED, 'draw max': DRAW_MAX, 'max draws': MAX_DRAWS,
                              'degree': DEGREE, 't': list(TS), 'small M': M_SMALL},
               'M': str(M), 'M digits': len(str(M)), 'graphs': rows}
    with open(RESULTS, 'w') as fh:
        json.dump(payload, fh, indent=1)
        fh.write('\n')
    sys.exit(not all(r['pass'] for r in rows))
