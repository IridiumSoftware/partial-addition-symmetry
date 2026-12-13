"""Even perfect numbers N_p = 2^(p-1)(2^p - 1), p a Mersenne exponent (claims C37-C39).

Usage, from scripts/:
    python perfect.py            # residues of N_p mod 5 and mod 13 over every prime p
    python perfect.py known      # the 52 known even perfect numbers, primes 3 <= q <= 20000
    python perfect.py free       # primes q < 2e6 with ord_q(2) <= 20000 that no set of even perfect numbers reaches
"""
import sys
from math import gcd

from sympy import n_order, primefactors, primerange

# The 52 known Mersenne exponents. The list is consulted only for p <= 20000, where every exponent
# has long been checked, so there it is complete.
KNOWN = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423,
         9689, 9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433,
         1257787, 1398269, 2976221, 3021377, 6972593, 13466917, 20996011, 24036583, 25964951, 30402457,
         32582657, 37156667, 42643801, 43112609, 57885161, 74207281, 77232917, 82589933, 136279841]
COMPLETE_BELOW = 20001  # the list is used as an oracle only for p below this


def is_mersenne_exponent(p):
    assert p < COMPLETE_BELOW, p
    return p in KNOWN


def N(p, mod):
    return pow(2, p - 1, mod) * (pow(2, p, mod) - 1) % mod


def residues_all_exponents(q):
    """A superset of {N_p mod q : p a Mersenne exponent}, using only that N_p mod q depends on p mod m,
    m = ord_q(2). Every prime p not dividing m lies in some class r mod m with gcd(r, m) = 1, and all
    such classes are included, which needs no knowledge of which primes are Mersenne exponents (R only
    has to be a superset; Dirichlet's theorem is not used). A prime p dividing m is included only if it
    is a Mersenne exponent."""
    m = n_order(2, q)
    R = {N(r, q) for r in range(1, m + 1) if gcd(r, m) == 1}
    R |= {N(p, q) for p in primefactors(m) if is_mersenne_exponent(p)}
    return m, R


def unreachable(R, q):
    """q divides no element and no sum of two elements of any E whose residues lie in R."""
    return 0 not in R and all((-x) % q not in R for x in R)


def known_part(B=20000, K=6):
    """E = the 52 known even perfect numbers, primes 3 <= q <= B.
    Returns (reached, never, not_yet, classes): q in P(E); q outside P(E) and provably outside
    P(E') for every set E' of even perfect numbers; the rest; and the profile classes of size > 1."""
    n = len(KNOWN)
    reached, never, notyet, profiles = 0, 0, 0, {}
    for q in primerange(3, B + 1):
        Q = q ** K
        res = [N(p, Q) for p in KNOWN]
        D = res + [(res[i] + res[j]) % Q for i in range(n) for j in range(i, n)]
        prof = []
        for d in D:
            v = 0
            while v < K and d % q ** (v + 1) == 0:
                v += 1
            assert v < K, (q, 'raise K')
            prof.append(v)
        if any(prof):
            reached += 1
            profiles.setdefault(tuple(prof), []).append(q)
        elif unreachable(residues_all_exponents(q)[1], q):
            never += 1
        else:
            notyet += 1
    classes = sorted(v for v in profiles.values() if len(v) > 1)
    return reached, never, notyet, classes


def free_forever(B=2_000_000, M=20000):
    """Primes 3 <= q < B with ord_q(2) <= M that no set of even perfect numbers reaches."""
    out = []
    for q in primerange(3, B):
        if n_order(2, q) <= M and unreachable(residues_all_exponents(q)[1], q):
            out.append(q)
    return out


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'known':
        r, nv, ny, cl = known_part()
        print('reached', r, 'provably unreachable', nv, 'not yet', ny, 'total', r + nv + ny)
        print('classes of size > 1:', len(cl), 'sizes', sorted(len(c) for c in cl))
        print(cl[:6])
    elif mode == 'free':
        f = free_forever()
        print('free forever (q < 2e6, ord <= 20000):', len(f), f[:10])
    else:
        for q in (5, 13):
            m, R = residues_all_exponents(q)
            print(q, 'ord', m, 'residues', sorted(R), 'unreachable', unreachable(R, q))
