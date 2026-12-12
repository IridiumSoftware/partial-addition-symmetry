"""Cayley-star construction (draft 2026-12-12-Q1-classical-construction.md).

For a group Gam on {0..n-1} (mult table T, identity 0) and a bijection i: Gam\\{1} -> {1..n-1}:
aux prime l_g divides p_u + p_v iff g in {u, v}, with exponent i(g^-1 * other).
  symbolic(T): brute-force the symmetry group of the labelled design (all n! permutations);
               the lemma says it is the left-regular representation of Gam.
  search(T, seed, m): real primes, p_g = R_g + k*M with all (p_u+p_v)/(2 D_uv) prime.
Usage (from scripts/): python ../drafts/q1-scratch/star_construct.py {symbolic|search NAME SEED M}
"""
import sys, itertools, random, json, time
from sympy import isprime
from sympy.ntheory.modular import crt

def cyclic(n): return [[(a + b) % n for b in range(n)] for a in range(n)]
def product(A, B):
    m, k = len(A), len(B)
    return [[A[a // k][b // k] * k + B[a % k][b % k] for b in range(m * k)] for a in range(m * k)]
def perm_group(gens):
    G = [tuple(range(len(gens[0])))]; seen = set(G); i = 0
    while i < len(G):
        for s in gens:
            h = tuple(G[i][s[x]] for x in range(len(s)))
            if h not in seen: seen.add(h); G.append(h)
        i += 1
    idx = {g: j for j, g in enumerate(G)}
    return [[idx[tuple(a[b[x]] for x in range(len(a)))] for b in G] for a in G]
def quaternion():
    # Q8 as signed units 1,i,j,k: element (s, u), s in {0,1}, u in {0..3}
    tab = {(0,0):(0,0),(0,1):(0,1),(0,2):(0,2),(0,3):(0,3),(1,0):(0,1),(1,1):(1,0),(1,2):(0,3),(1,3):(1,2),
           (2,0):(0,2),(2,1):(1,3),(2,2):(1,0),(2,3):(0,1),(3,0):(0,3),(3,1):(0,2),(3,2):(1,1),(3,3):(1,0)}
    els = [(s, u) for s in (0, 1) for u in range(4)]
    def mul(x, y):
        t, w = tab[(x[1], y[1])]; return ((x[0] + y[0] + t) % 2, w)
    return [[els.index(mul(a, b)) for b in els] for a in els]

GROUPS = {
    'Z3': cyclic(3), 'Z4': cyclic(4), 'V4': product(cyclic(2), cyclic(2)), 'Z5': cyclic(5), 'Z6': cyclic(6),
    'S3': perm_group([(1, 0, 2), (1, 2, 0)]), 'Z7': cyclic(7), 'Z8': cyclic(8),
    'Z4xZ2': product(cyclic(4), cyclic(2)), 'Z2^3': product(product(cyclic(2), cyclic(2)), cyclic(2)),
    'D4': perm_group([(1, 2, 3, 0), (0, 3, 2, 1)]), 'Q8': quaternion(),
}

def inv(T):
    n = len(T); return [next(b for b in range(n) if T[a][b] == 0) for a in range(n)]

def design(T):
    """{(g, frozenset{u,v}): exponent} with i(s) = s for s = 1..n-1."""
    n, I = len(T), inv(T)
    return {(g, frozenset((g, v))): T[I[g]][v] for g in range(n) for v in range(n) if v != g}

def symbolic(T):
    n, Dg = len(T), design(T)
    rows = {}
    for (g, e), x in Dg.items(): rows.setdefault(g, {})[e] = x
    key = {frozenset(r.items()): g for g, r in rows.items()}
    assert len(key) == n
    auts = []
    for p in itertools.permutations(range(n)):
        if all(frozenset((frozenset(p[w] for w in e), x) for e, x in rows[g].items()) in key for g in range(n)):
            auts.append(p)
    left = {tuple(T[h][v] for v in range(n)) for h in range(n)}
    return len(auts), set(auts) == left

def D(T, ls, u, v):
    I = inv(T); return ls[u] ** T[I[u]][v] * ls[v] ** T[I[v]][u]

def residues(T, ls, rng):
    n, I = len(T), inv(T)
    mods, res = [4], [[1] * n]
    for g, l in enumerate(ls):
        L = l ** n                     # exponents < n
        x = [(-2) % L] * n             # others: x_u + x_v = -4, prime to l (l >= 5)
        x[g] = 1
        for v in range(n):
            if v != g: x[v] = (-1 + l ** T[I[g]][v]) % L
        mods.append(L); res.append(x)
    M = 1
    for m in mods: M *= m
    return M, [int(crt(mods, [r[i] for r in res])[0]) for i in range(n)]

def search(T, seed, m):
    n = len(T); rng = random.Random(seed)
    ls = [5, 7, 11, 13, 17, 19, 23, 29][:n]
    M, R = residues(T, ls, rng)
    L = []
    for i in range(n):
        lst, k = [], rng.randrange(1, 10 ** 6)
        while len(lst) < m:
            k += 1
            if isprime(R[i] + k * M): lst.append(R[i] + k * M)
        L.append(lst)
    def ok(i, x, j, y):
        q, r = divmod(x + y, 2 * D(T, ls, i, j)); assert r == 0
        return isprime(q)
    def rec(chosen):
        i = len(chosen)
        if i == n: return list(chosen)
        for x in L[i]:
            if all(ok(j, y, i, x) for j, y in enumerate(chosen)):
                r = rec(chosen + [x])
                if r: return r
        return None
    return ls, M, rec([])

if __name__ == '__main__':
    if sys.argv[1] == 'symbolic':
        for name, T in GROUPS.items():
            print(name, len(T), *symbolic(T), flush=True)
    else:
        name, seed, m = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        t0 = time.time()
        ls, M, E = search(GROUPS[name], seed, m)
        print(json.dumps({'group': name, 'seed': seed, 'm': m, 'aux': ls, 'E': E, 'secs': round(time.time() - t0, 1)}))
