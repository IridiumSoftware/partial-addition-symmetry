"""Residue classes and rigidity (claims C82-C90): the finite consequences of the counting argument.

Draft: drafts/2026-12-31-residue-classes.md. For m >= 1 and a in E let N_m(a) = {b in E : m | a + b},
and let nu_m(E) be the number of different sets N_m(a). The draft proves
  nu_m(E) <= phi(m)            for phi in S_E,
  nu_m(E) = nu_phi(m)(E)       for phi in G_E.
The checks here are sanity checks on finite sets (pre-registered as K1-K4), not evidence for the proof.
  K1  phi in H_E, from brute.H:              nu_m = nu_phi(m), m = p, p^2, p*r
  K2  phi in truncated S_E, from wide.search: sigma(p) >= p if E meets every class mod p; nu_m <= phi(m)
  K3  how often sigma(p) < p when a class is missed
Neither solver uses refinement or the counting argument.
K2 has almost no power for p >= 5 (review, finding 1): its sets are too small. K5, added after the review, does.

Run from scripts/:  python residue.py      (writes results/residue.json)
"""
import json
import os
import random
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from itertools import combinations
from math import prod

from sympy import nextprime

import brute
import wide
from pinning import commit_info

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 'residue.json')
SEED = 2026123101
BOUND = 60           # pre-registered; too small for some sets, whose D has a prime above 60
BOUND_2 = 100        # added after the first smoke run: at least max(D) on every K2 set, so S_E contains the identity


def nu(E, m):
    """Number of different sets N_m(a), from the definition."""
    return len({frozenset(b for b in E if (a + b) % m == 0) for a in E})


def meets_every_class(E, m):
    return len({a % m for a in E}) == m


def apply(s, n):
    """phi(n), for sigma given as a dict on the primes dividing n."""
    r = 1
    for p, e in brute.fac(n).items():
        r *= s[p] ** e
    return r


def k1_sets(seed=SEED):
    rng = random.Random(seed)
    sets = [c for k in (2, 3) for c in combinations(range(1, 25), k)]
    return sets + [tuple(sorted(rng.sample(range(1, 61), 4))) for _ in range(60)]


def k2_sets(seed=SEED):
    rng = random.Random(seed + 1)
    sets = [(11, 15, 49)] + list(combinations(range(1, 21), 3))
    return sets + [tuple(sorted(rng.sample(range(1, 41), 5))) for _ in range(60)]


def k1(E):
    """Counts for one E: nonidentity phi in H_E, pairs with sigma(p) != p, comparisons, failures."""
    P, G = brute.H(E)
    out = {'nonidentity': 0, 'moved': 0, 'comparisons': 0, 'failures': 0}
    cache = {}
    def v(m):
        if m not in cache:
            cache[m] = nu(E, m)
        return cache[m]
    for s in G:
        if all(p == q for p, q in s.items()):
            continue
        out['nonidentity'] += 1
        out['moved'] += sum(p != q for p, q in s.items())
        ms = list(P) + [p * p for p in P] + [p * r for p, r in combinations(P, 2)]
        for m in ms:
            out['comparisons'] += 1
            out['failures'] += v(m) != v(apply(s, m))
    return out


def k2(E, bound=BOUND):
    """Counts for one E over the truncated S_E: images of the primes in reach are <= bound."""
    P, S = wide.search(E, bound, invariant=False)
    out = {'solutions': len(S), 'full class pairs': 0, 'full class pairs, p >= 5': 0, 'full class, moved': 0, 'full class, sigma(p) < p': 0,
           'nu_m > phi(m)': 0, 'missed class, sigma(p) < p': 0}
    full = {p: meets_every_class(E, p) for p in P}
    cnt = {m: nu(E, m) for p in P for m in (p, p * p)}
    for s in S:
        for p in P:
            q = s[p]
            if full[p]:
                out['full class pairs'] += 1
                out['full class pairs, p >= 5'] += p >= 5
                out['full class, moved'] += q != p
                out['full class, sigma(p) < p'] += q < p
            else:
                out['missed class, sigma(p) < p'] += q < p
            out['nu_m > phi(m)'] += (cnt[p] > q) + (cnt[p * p] > q * q)
    return out


def run_k2(bound, sets=None, workers=4):
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(partial(k2, bound=bound), sets or k2_sets(), chunksize=5))


def summary_k1(rows):
    return {'sets': len(rows), 'sets with nonidentity phi': sum(r['nonidentity'] > 0 for r in rows), **total(rows)}


def summary_k2(rows):
    return {'sets': len(rows), 'sets without a solution': sum(r['solutions'] == 0 for r in rows), **total(rows)}


def additive_set(sigma, N, rng):
    """A random maximal E in [1, N] on which phi_sigma is additive (greedy, from the definition)."""
    order = list(range(1, N + 1))
    rng.shuffle(order)
    phi = {n: apply_ext(sigma, n) for n in range(1, 2 * N + 1)}
    E = []
    for n in order:
        if phi[2 * n] == 2 * phi[n] and all(phi[n + b] == phi[n] + phi[b] for b in E):
            E.append(n)
    return sorted(E)


def apply_ext(sigma, n):
    """phi_sigma(n), sigma the identity off the keys of the dict."""
    r = 1
    for p, e in brute.fac(n).items():
        r *= sigma.get(p, p) ** e
    return r


def k5(seed=SEED + 2, perms=60, tries=20, N=150):
    """Added after the review: a check with power for p >= 5. sigma permutes the primes 3..19 (seeded),
    E is a maximal set in [1, N] with phi_sigma in S_E. For every p with sigma(p) < p the count must
    give nu_p(E) <= sigma(p) and nu_(p^2)(E) <= sigma(p)^2. 'could fail' counts the cases with
    |E| > sigma(p), where the size of E alone does not give the bound. Control: a random subset of
    [1, N] of the same size, with no condition of additivity."""
    rng = random.Random(seed)
    ps = [3, 5, 7, 11, 13, 17, 19]
    sigmas = [{3: 5, 5: 3}, {3: 7, 7: 3}, {5: 7, 7: 5}, {3: 5, 5: 7, 7: 3}, {3: 7, 7: 5, 5: 3}, {11: 13, 13: 11}]
    while len(sigmas) < perms:
        im = ps[:]
        rng.shuffle(im)
        sigmas.append(dict(zip(ps, im)))
    out = {'permutations': len(sigmas), 'sets': 0, 'largest set': 0, 'cases sigma(p) < p': 0, 'could fail': 0,
           'nu_p > sigma(p)': 0, 'nu_(p^2) > sigma(p)^2': 0, 'nu_p = sigma(p), could fail': 0,
           'every class met': 0, 'control: nu_p > sigma(p)': 0}
    for sigma in sigmas:
        for _ in range(tries):
            E = additive_set(sigma, N, rng)
            F = rng.sample(range(1, N + 1), len(E))
            out['sets'] += 1
            out['largest set'] = max(out['largest set'], len(E))
            for p, q in sigma.items():
                if q >= p:
                    continue
                out['cases sigma(p) < p'] += 1
                v = nu(E, p)
                out['could fail'] += len(E) > q
                out['nu_p = sigma(p), could fail'] += len(E) > q and v == q
                out['nu_p > sigma(p)'] += v > q
                out['nu_(p^2) > sigma(p)^2'] += nu(E, p * p) > q * q
                out['every class met'] += meets_every_class(E, p)
                out['control: nu_p > sigma(p)'] += len(E) > q and nu(F, p) > q
    return out


def thin(N, floor):
    """Theorem 6 (C89), stages 1..N: g_n = c_n mod p_n over all classes modulo all primes p >= 5,
    g_n >= floor(n) (an integer x with h(x) >= n). Classes are listed prime by prime."""
    E, classes = [], []
    p = 5
    while len(E) < N:
        for c in range(p):
            if len(E) == N:
                break
            low = max(floor(len(E) + 1), E[-1] + 1 if E else 1)
            E.append(low + (c - low) % p)
            classes.append((p, c))
        p = nextprime(p)
    return E, classes


def prescribed(classes, N):
    """Theorem 9 (C90): [A_0, A_1, ..., A_K] cut off at N, for disjoint finite sets of odd primes."""
    ms = [prod(C) for C in classes]
    M = prod(ms)
    A = [[n for n in range(1, N + 1) if n % M == 1 % M]]
    for m in ms:
        A.append([n for n in range(m, N + 1, m) if n % (m * m) == m and n % (M // m) == 1 % (M // m)])
    return A


def total(rows):
    t = {}
    for r in rows:
        for k, x in r.items():
            t[k] = t.get(k, 0) + x
    return t


def main():
    commit, dirty = commit_info()
    t0 = time.time()
    a = [k1(E) for E in k1_sets()]
    print('K1', len(a), total(a), round(time.time() - t0, 1), 's', file=sys.stderr)
    t0 = time.time()
    b = {B: summary_k2(run_k2(B)) for B in (BOUND, BOUND_2)}
    print('K2/K3', b, round(time.time() - t0, 1), 's', file=sys.stderr)
    data = {
        'claims': 'C82-C90', 'draft': 'drafts/2026-12-31-residue-classes.md',
        'commit': commit, 'dirty': dirty,
        'note': 'sanity checks on finite sets, not evidence for the proof',
        'parameters': {'seed': SEED, 'K1 sets': '2- and 3-subsets of [1, 24]; 60 random 4-subsets of [1, 60]',
                       'K2 sets': '{11, 15, 49}; 3-subsets of [1, 20]; 60 random 5-subsets of [1, 40]',
                       'K2 bounds on images': [BOUND, BOUND_2],
                       'K5': '60 permutations of the primes 3..19 (6 fixed, 54 random), 20 greedy maximal sets in [1, 150] each, seed 2026123103'},
        'K1': summary_k1(a),
        **{f'K2 and K3, bound {B}': r for B, r in b.items()},
        'K4 {11, 15, 49}': k2((11, 15, 49)),
        'K5 (added after the review)': k5(),
    }
    with open(RESULTS, 'w') as fh:
        json.dump(data, fh, indent=1)
    print(json.dumps(data, indent=1))


if __name__ == '__main__':
    main()
