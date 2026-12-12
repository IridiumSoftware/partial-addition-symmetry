"""Exact H_E for a finite set E of primes, from the definition, by images of E.

phi in H_E permutes P (primes dividing E u (E+E)) and fixes 2. For a, b in E,
phi(a) + phi(b) = phi(a + b) must be a product of primes of P with the same
exponent multiset as a + b. Enumerate injective maps E -> P meeting this for every
pair (image sums tested by trial division over P, never factored), then read off
phi on the remaining primes from the factorizations and keep the maps that give a
bijection of P preserving every sum. Independent of refine.py; scripts/gap/images.g
is the same method written separately in GAP.
"""
import itertools
from sympy import factorint

def smooth(n, P):
    f = {}
    for q in P:
        while n % q == 0:
            n //= q; f[q] = f.get(q, 0) + 1
    return f if n == 1 else None

def shape(f):
    return sorted(f.values())

def H(E):
    E = sorted(E)
    sums = {(a, b): factorint(a + b) for a, b in itertools.combinations(E, 2)}
    P = sorted({2} | set(E) | {q for f in sums.values() for q in f})
    pair_ok = {}
    def ok(a, x, b, y):
        key = (x, y) if x < y else (y, x)
        if key not in pair_ok:
            pair_ok[key] = smooth(x + y, P)
        g = pair_ok[key]
        return g is not None and shape(g) == shape(sums[(a, b)]) and g.get(2) == sums[(a, b)].get(2)
    cands = [q for q in P if q != 2]
    out = []
    def rec(i, img):
        if i == len(E):
            phi = extend(E, img, sums, P, pair_ok)
            if isinstance(phi, list): out.extend(phi)
            elif phi: out.append(phi)
            return
        for x in cands:
            if x in img.values(): continue
            if all(ok(E[j], img[E[j]], E[i], x) for j in range(i)):
                img[E[i]] = x; rec(i + 1, img); del img[E[i]]
    rec(0, {})
    return P, out

def extend(E, img, sums, P, pair_ok):
    cand = {q: set(P) - {2} for q in P}; cand[2] = {2}
    for a in E: cand[a] &= {img[a]}
    for (a, b), f in sums.items():
        x, y = img[a], img[b]
        g = pair_ok[(x, y) if x < y else (y, x)]
        for q, e in f.items():
            cand[q] &= {r for r, k in g.items() if k == e}
    changed = True               # phi is a bijection: a pinned value leaves the others
    while changed:
        if any(not c for c in cand.values()): return None
        changed = False
        for q in P:
            if len(cand[q]) == 1:
                v = next(iter(cand[q]))
                for r in P:
                    if r != q and v in cand[r]:
                        cand[r].discard(v); changed = True
    free = [q for q in P if len(cand[q]) > 1]
    if free:   # genuine ambiguity (equal-exponent private primes): enumerate, check each
        sols = []
        for choice in itertools.product(*[sorted(cand[q]) for q in free]):
            phi = {q: next(iter(cand[q])) for q in P if q not in free}
            phi.update(zip(free, choice))
            if len(set(phi.values())) == len(P) and check(phi, img, sums): sols.append(phi)
        return sols or None
    phi = {q: next(iter(cand[q])) for q in P}
    if len(set(phi.values())) != len(P): return None
    return phi if check(phi, img, sums) else None

def check(phi, img, sums):
    for (a, b), f in sums.items():   # full check: phi(a+b) == phi(a) + phi(b)
        v = 1
        for q, e in f.items(): v *= phi[q] ** e
        if v != img[a] + img[b]: return False
    return True
