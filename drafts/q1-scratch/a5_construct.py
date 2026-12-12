"""Designed search for a set of 5 primes E with H_E = A5 (natural action on E).

Gadget: one auxiliary prime l per colored 4-cycle X on 4 of the 5 points:
l || p_a + p_b and l || p_c + p_d (exponent 1), l^2 || p_a + p_c and l^2 || p_b + p_d.
Aut of X in S5 is V4, which lies in A5, so the A5-orbit of X (15 gadgets) is half
of its S5-orbit: odd permutations do not preserve the family. A single prime's
divisibility graph on E is always bipartite, and every bipartite-union gadget
without exponent colors has an odd automorphism, which is why exponents are needed.
Every pairwise sum is then 2 * (3 aux primes) * (3 aux primes)^2 * c, and we
require each cofactor c to be prime (one private prime, so no extra swaps).

Search: residues mod M = 12 * prod l^2 by CRT; lists of primes p_i = R_i + k*M;
then a 5-partite clique search for tuples with all 10 cofactors prime.
Usage (from scripts/): python ../drafts/q1-scratch/a5_construct.py SEED M_PER_LIST
"""
import sys, random, itertools, time, json
from sympy import isprime
from sympy.ntheory.modular import crt

AUX = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

def sign(p):
    s = 1; p = list(p)
    for i in range(len(p)):
        while p[i] != i:
            j = p[i]; p[i], p[j] = p[j], p[i]; s = -s
    return s

A5 = [p for p in itertools.permutations(range(5)) if sign(p) == 1]
E1 = lambda u, v: frozenset((u, v))

def gadget(g):            # X0 on (a,b,c,d,e) = (0,1,2,3,4), image under g
    a, b, c, d = (g[i] for i in range(4))
    return (frozenset([E1(a, b), E1(c, d)]), frozenset([E1(a, c), E1(b, d)]))

GADGETS = sorted({gadget(g) for g in A5}, key=lambda X: sorted(map(sorted, X[0] | X[1])))
assert len(GADGETS) == 15

def combinatorial_group():
    fam = set(GADGETS)
    def img(g, X):
        return tuple(frozenset(E1(g[u], g[v]) for u, v in map(tuple, part)) for part in X)
    return [g for g in itertools.permutations(range(5)) if {img(g, X) for X in fam} == fam]

def D(i, j):
    """designed part of (p_i + p_j)/2"""
    r = 1
    for l, (one, two) in zip(AUX, GADGETS):
        if E1(i, j) in one: r *= l
        if E1(i, j) in two: r *= l * l
    return r

def residues(rng):
    mods, res = [4, 3], [[1] * 5, [1] * 5]     # all p = 1 mod 4 and mod 3
    for l, (one, two) in zip(AUX, GADGETS):
        (a, b), (c, d) = [tuple(sorted(e)) for e in one]
        # orient so that {a,c} and {b,d} are the exponent-2 pairs
        if E1(a, c) not in two:
            c, d = d, c
        assert E1(a, c) in two and E1(b, d) in two
        e = ({0, 1, 2, 3, 4} - {a, b, c, d}).pop()
        L = l * l
        r = rng.randrange(1, l)
        x = {}
        x[a] = r + l * rng.randrange(l)
        x[b] = (-r) % l + l * rng.randrange(l)
        if (x[a] + x[b]) % L == 0:
            x[b] = (x[b] + l) % L
        x[c] = (-x[a]) % L; x[d] = (-x[b]) % L
        x[e] = rng.choice([t for t in range(1, l) if t not in (r, l - r)]) + l * rng.randrange(l)
        mods.append(L); res.append([x[i] % L for i in range(5)])
    M = 1
    for m in mods: M *= m
    R = [int(crt(mods, [rr[i] for rr in res])[0]) for i in range(5)]
    return M, R

def search(seed, m):
    rng = random.Random(seed)
    M, R = residues(rng)
    Dm = {(i, j): D(i, j) for i in range(5) for j in range(i + 1, 5)}
    L = []
    for i in range(5):
        lst, k = [], 0
        while len(lst) < m:
            k += 1
            if isprime(R[i] + k * M): lst.append(R[i] + k * M)
        L.append(lst)
    adj = {}
    for (i, j), d in Dm.items():
        s = set()
        for x in L[i]:
            for y in L[j]:
                q, rem = divmod(x + y, 2 * d)
                assert rem == 0
                if isprime(q): s.add((x, y))
        adj[(i, j)] = s
    def ok(i, x, j, y):
        return (x, y) in adj[(i, j)]
    hits = []
    for x0 in L[0]:
        c1 = [x for x in L[1] if ok(0, x0, 1, x)]
        for x1 in c1:
            c2 = [x for x in L[2] if ok(0, x0, 2, x) and ok(1, x1, 2, x)]
            for x2 in c2:
                c3 = [x for x in L[3] if ok(0, x0, 3, x) and ok(1, x1, 3, x) and ok(2, x2, 3, x)]
                for x3 in c3:
                    for x4 in L[4]:
                        if all(ok(i, xi, 4, x4) for i, xi in enumerate((x0, x1, x2, x3))):
                            hits.append((x0, x1, x2, x3, x4))
    return M, hits, {k: len(v) for k, v in adj.items()}

if __name__ == '__main__':
    G = combinatorial_group()
    print('combinatorial group order', len(G), 'all even:', all(sign(g) == 1 for g in G), flush=True)
    seed, m = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    M, hits, deg = search(seed, m)
    print(json.dumps({'seed': seed, 'm': m, 'M_digits': len(str(M)), 'edges': list(deg.values()),
                      'hits': [list(h) for h in hits[:3]], 'n_hits': len(hits), 'secs': round(time.time() - t0, 1)}))
