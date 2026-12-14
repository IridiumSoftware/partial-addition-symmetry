"""Research question 2 / Lemma 5 for sets that are not pinned.

For a finite E, compare three partitions of P(E) (primes dividing an element of
D = E u (E+E)):
  - profile classes: primes with equal valuation profile (v_p(d))_{d in D}
    (Lemma 5's classes);
  - refinement classes: refine.refine's final colouring;
  - orbits of H_E (H_E exact, from refine.solve).
Also reports H_E's order, a small isomorphism-type label, its action on E, the
primes it moves that divide no element of E, and whether H_E is the Young
subgroup prod Sym(orbit).

Run from scripts/:  python nonpinned.py      (writes results/nonpinned.json)
"""
import json
import os
import random
import subprocess
import time
from collections import Counter, defaultdict
from itertools import combinations
from math import factorial, prod

from sympy import primerange

from refine import structure, refine, solve, fac

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 'nonpinned.json')
SEED = 20261214


# --- partitions --------------------------------------------------------------

def partition(P, key):
    cls = defaultdict(list)
    for p in P:
        cls[key(p)].append(p)
    return sorted(sorted(c) for c in cls.values())

def profile_classes(E):
    E, Es, triples, D, P = structure(E)
    return partition(P, lambda p: tuple(fac(d).get(p, 0) for d in D))

def refinement_classes(E):
    E, Es, triples, D, P = structure(E)
    col = refine(E, Es, triples, D, P)
    return partition(P, lambda p: col[p])

def orbits(P, G):
    parent = {p: p for p in P}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for g in G:
        for p in P:
            a, b = find(p), find(g[p])
            if a != b:
                parent[a] = b
    return partition(P, find)

def refines(A, B):
    """Every block of A lies inside a block of B."""
    where = {x: i for i, b in enumerate(B) for x in b}
    return all(len({where[x] for x in a}) == 1 for a in A)


# --- group helpers -----------------------------------------------------------

def compose(g, h, P):            # (g o h)(p) = g(h(p))
    return tuple(g[h[p]] for p in P)

def elt_order(g, P):
    idx = {p: i for i, p in enumerate(P)}
    t = tuple(g[p] for p in P); e = tuple(P); k = 1; cur = t
    while cur != e:
        cur = tuple(t[idx[x]] for x in cur); k += 1
    return k

def label(P, G):
    """Small isomorphism-type label from order, element orders and commutativity."""
    n = len(G)
    ords = Counter(elt_order(g, P) for g in G)
    tup = [tuple(g[p] for p in P) for g in G]
    idx = {p: i for i, p in enumerate(P)}
    def mul(a, b):
        return tuple(a[idx[x]] for x in b)
    abelian = all(mul(a, b) == mul(b, a) for a in tup for b in tup)
    if n == 1:
        return '1'
    if max(ords) == n:
        return f'Z/{n}'
    if abelian:
        # elementary decomposition from element-order counts (enough for small n)
        if set(ords) <= {1, 2}:
            k = n.bit_length() - 1
            return 'Z/2' if k == 1 else f'(Z/2)^{k}'
        if n == 8 and max(ords) == 4:
            return 'Z/2 x Z/4'
        if n == 12 and max(ords) == 6:
            return 'Z/2 x Z/6'
        return f'abelian order {n}, element orders {dict(sorted(ords.items()))}'
    if n == 6:
        return 'S3'
    if n == 8:
        return 'D4' if ords[2] == 5 else 'Q8'
    if n == 12 and ords[2] == 7:
        return 'D6 = S3 x Z/2'
    if n == 24 and ords[2] == 9 and ords[4] == 6 and ords[3] == 8:   # not SL(2,3)
        return 'S4'
    if n == 16 and ords[2] == 11:
        return 'D4 x Z/2'
    if n == 36 and ords[2] == 15:
        return 'S3 x S3'
    return f'nonabelian order {n}, element orders {dict(sorted(ords.items()))}'

def action_on(G, X):
    """Distinct restrictions of the elements of G to X (G permutes X)."""
    return {tuple(g[x] for x in X) for g in G}

def phi_on(n, g):
    return prod(g[p] ** e for p, e in fac(n).items()) if n > 1 else 1


# --- criteria (the CONJECTURE rows test these) -----------------------------

def features(E):
    """Everything the conjectures compare, for one finite E (exact H_E via refine.solve)."""
    E = sorted(set(E))
    _, Es, triples, D, P = structure(E)
    r = solve(E)
    if r['capped']:
        return None
    G = r['H']
    pinned = all(phi_on(a, g) == a for g in G for a in E)
    orb = orbits(P, G)
    prof = profile_classes(E)
    refc = refinement_classes(E)
    imgE = {tuple(phi_on(a, g) for a in E) for g in G}
    Eorb = partition(E, lambda a: min(t[E.index(a)] for t in imgE))
    moved = {p for g in G for p in P if g[p] != p}
    primes_of_E = {p for a in E for p in fac(a)}
    orbit_of = {p: tuple(o) for o in orb for p in o}
    prof_of = {p: tuple(c) for c in prof for p in c}
    movedE = [a for a in E if any(phi_on(a, g) != a for g in G)]
    young = len(G) == prod(factorial(len(o)) for o in orb)
    # Y(a): H_E acts on E as the Young subgroup prod Sym(orbit on E)
    ya = len(imgE) == prod(factorial(len(o)) for o in Eorb)
    # Y(b): each element of E that H_E moves has exactly one prime factor that H_E moves
    yb = all(sum(1 for p in fac(a) if p in moved) == 1 for a in movedE)
    # Y(c): a moved prime dividing no element of E lies in a profile class that is an orbit
    yc = all(prof_of[p] == orbit_of[p] for p in moved if p not in primes_of_E)
    return {
        'E': E, 'P': P, 'G': G, 'order': len(G), 'type': label(P, G), 'pinned': pinned,
        'orbits': orb, 'profile_classes': prof, 'refinement_classes': refc,
        'image_on_E_order': len(imgE), 'E_orbits': Eorb,
        'kernel_order': len(G) // len(imgE),
        'prod_profile_factorials': prod(factorial(len(c)) for c in prof),
        'profile_refines_orbits': refines(prof, orb),
        'profile_eq_orbits': prof == orb,
        'refinement_eq_orbits': refc == orb,
        'young': young, 'Ya': ya, 'Yb': yb, 'Yc': yc,
        'moved_outside_E': sorted(moved - primes_of_E),
    }


# --- search ------------------------------------------------------------------

NOTE_EXAMPLES = [(3, 5), (5, 6, 7), (21, 55), (3, 7, 19), (99, 147, 847)]

# the examples table of drafts/2026-12-14-non-pinned.md (C43)
TABLE = [
    (3, 5), (5, 6, 7), (21, 55), (3, 7, 19), (99, 147, 847),
    (147, 207, 2527, 10051), (101, 269, 953, 1021), (13, 31, 61, 103),
    (293, 1433, 1481, 2053, 2081),
    (1, 6, 10), (2, 3, 11), (13, 17), (26, 34), (33, 35), (29, 33, 41),
    (6, 14, 38), (3, 11, 23, 71), (17, 29, 48), (9, 15, 25),
]

GRAPHS = {   # 2-regular graphs; colour refinement cannot split their vertices
    'C3+C4': [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 6), (6, 3)],
    'C3+C3': [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)],
    'C6': [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)],
    'C3+C5': [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 6), (6, 7), (7, 3)],
}

def graph_sets(seed=SEED, tries=8):
    """E = {p_u p_v : uv an edge}, random odd primes below 60 on the vertices."""
    rng = random.Random(seed)
    pr = list(primerange(3, 60))
    out = []
    for name, ed in GRAPHS.items():
        nv = 1 + max(max(e) for e in ed)
        for _ in range(tries):
            ps = rng.sample(pr, nv)
            out.append((name, tuple(sorted(ps[u] * ps[v] for u, v in ed))))
    return out

def exhaustive_small():
    """All 2- and 3-subsets of [1, 60] and of the odd primes below 100."""
    pr = list(primerange(3, 100))
    sets = {c for k in (2, 3) for c in combinations(range(1, 61), k)}
    sets |= {c for k in (2, 3) for c in combinations(pr, k)}
    return sorted(sets)

def candidates(seed=SEED):
    rng = random.Random(seed)
    sets = set(exhaustive_small())
    sets |= set(rng.sample(list(combinations(range(1, 61), 4)), 20000))
    pr = list(primerange(3, 100))
    sets |= set(rng.sample(list(combinations(pr, 4)), 3000))
    sets |= {tuple(sorted(rng.sample(range(1, 101), 5))) for _ in range(5000)}
    pr2 = list(primerange(3, 200))
    sets |= {tuple(sorted(rng.sample(pr2, 5))) for _ in range(3000)}
    return sorted(sets)

def tally(sets):
    """Counts the conjectures rest on, over the sets that are not pinned."""
    stats = Counter()
    by_shape = defaultdict(list)
    exceptions = defaultdict(list)
    for E in sets:
        f = features(E)
        if f is None:
            stats['capped'] += 1; continue
        stats['total'] += 1
        if f['pinned']:
            stats['pinned'] += 1
            stats[f"pinned: profile = orbits {f['profile_eq_orbits']}"] += 1
            stats[f"pinned: refinement = orbits {f['refinement_eq_orbits']}"] += 1
            if not f['profile_eq_orbits'] or not f['refinement_eq_orbits']:
                exceptions['pinned'].append(list(E))
            continue
        stats['not pinned'] += 1
        for k in ('profile_refines_orbits', 'profile_eq_orbits', 'refinement_eq_orbits'):
            stats[f'{k} {f[k]}'] += 1
        stats[f"kernel = prod |C|! {f['kernel_order'] == f['prod_profile_factorials']}"] += 1
        pred = f['Ya'] and f['Yb'] and f['Yc']
        stats[f"young {f['young']} / Ya&Yb&Yc {pred}"] += 1
        if f['young']:
            stats[f"young: {f['type']}, |E| = {len(E)}"] += 1
        if len(E) >= 4:
            stats[f"|E| >= 4: young {f['young']}, Ya {f['Ya']}, Yb {f['Yb']}, Yc {f['Yc']}"] += 1
        if (not f['refinement_eq_orbits'] or not f['profile_refines_orbits'] or f['profile_eq_orbits']
                or f['kernel_order'] != f['prod_profile_factorials'] or pred != f['young']):
            exceptions['any'].append(list(E))
        allprime = all(sum(fac(a).values()) == 1 for a in E)
        by_shape[(f['type'], f['young'], 1 in E, allprime)].append(list(E))
    shapes = []
    for key, ss in sorted(by_shape.items(), key=lambda kv: str(kv[0])):
        ss.sort(key=lambda s: (max(s), len(s), s))
        shapes.append({'type': key[0], 'young': key[1], 'contains_1': key[2],
                       'all_prime': key[3], 'count': len(ss), 'first': ss[:5]})
    return stats, shapes, exceptions

def table_row(E, cross_check=True):
    f = features(E)
    row = {k: f[k] for k in ('E', 'order', 'type', 'image_on_E_order', 'kernel_order',
                             'young', 'profile_eq_orbits', 'refinement_eq_orbits',
                             'moved_outside_E', 'Ya', 'Yb', 'Yc')}
    nt = lambda part: [c for c in part if len(c) > 1]
    row.update({'E_orbits': nt(f['E_orbits']), 'orbits': nt(f['orbits']),
                'profile_classes': nt(f['profile_classes']),
                'refinement_classes': nt(f['refinement_classes'])})
    if cross_check:
        import brute
        Pb, B = brute.H(set(E))
        key = lambda g: tuple(g[p] for p in f['P'])
        row['brute_agrees'] = Pb == f['P'] and sorted(map(key, B)) == sorted(map(key, f['G']))
    return row

def main():
    t0 = time.time()
    table = [table_row(E) for E in TABLE]
    stats, shapes, exceptions = tally(candidates())
    gstats = []
    for name, E in graph_sets():
        f = features(E)
        gstats.append({'graph': name, 'E': list(E), 'order': f['order'],
                       'refinement_eq_orbits': f['refinement_eq_orbits']})
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True, cwd=HERE).stdout.strip()
    dirty = bool(subprocess.run(['git', 'status', '--porcelain', '--untracked-files=no'],
                                capture_output=True, text=True, cwd=HERE).stdout.strip())
    payload = {
        'commit': commit, 'dirty': dirty, 'script': 'scripts/nonpinned.py', 'seed': SEED,
        'parameters': {
            'all 2- and 3-subsets of [1, 60] and of the odd primes below 100': True,
            'random 4-subsets of [1, 60]': 20000,
            'random 4-subsets of the odd primes below 100': 3000,
            'random 5-subsets of [1, 100] (draws, before dedup)': 5000,
            'random 5-subsets of the odd primes below 200 (draws, before dedup)': 3000,
            'graph probe': 'E = {p_u p_v : uv edge}, 8 random prime labellings per graph, primes 3..59',
        },
        'table': table, 'stats': dict(stats), 'exceptions': dict(exceptions),
        'shapes': shapes, 'graph_probe': gstats, 'seconds': round(time.time() - t0),
    }
    with open(RESULTS, 'w') as fh:
        json.dump(payload, fh, indent=1)
    for row in table:
        print(row)
    print(json.dumps(stats, indent=1))
    print('exceptions:', {k: v[:10] for k, v in exceptions.items()})
    for s in shapes:
        print(s['type'], 'young' if s['young'] else 'not-young', '1in' if s['contains_1'] else '',
              'primes' if s['all_prime'] else '', s['count'], s['first'][:3])
    print('graph probe: refinement = orbits in', sum(g['refinement_eq_orbits'] for g in gstats), 'of', len(gstats))
    print(f'{time.time() - t0:.0f}s')

if __name__ == '__main__':
    main()
