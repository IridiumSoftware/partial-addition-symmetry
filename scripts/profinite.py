"""Finite stages of the construction for Question 2: G_E = prod_k Sym(C_k) exactly.

Draft proof: drafts/2026-12-13-Q2-profinite.md (claim C40).

E = {1} u {f_1, f_2, ...}. Stage n picks a set C_n of `size(n)` fresh odd primes
and an integer f_n by CRT:
  (A) f_n = 2^n - 1 mod 2^(n+1)            -> v_2(f_n + 1) = n, so E is pinned
  (B) f_n = prod C_n mod prod C_n^2        -> each prime of C_n divides f_n once
  (C) f_n = 1 mod every earlier designated prime
  (S) stages 2j, 2j+1 separate the j-th pair of odd primes {r, r'}
      (pairs listed by (max, min)), unless both are already designated.
Fresh means: not dividing any element of D({1, f_1, ..., f_(n-1)}), not in
pairs 1..n, not designated before.

Only finitely many stages can be built, so the checks here are about the
truncation E_N = {1, f_1, ..., f_N}: they test the case analysis, not the
infinite statement.
"""
from itertools import count
from math import gcd, prod

from sympy import isprime, nextprime
from sympy.ntheory.modular import crt


def odd_prime_pairs():
    """All unordered pairs of distinct odd primes, ordered by (max, min)."""
    primes = []
    p = 2
    while True:
        p = nextprime(p)
        for r in primes:
            yield (r, p)
        primes.append(p)


def D_of(E):
    E = list(E)
    return set(E) | {a + b for i, a in enumerate(E) for b in E[i:]}


def build(N, size=lambda n: 2):
    gen = odd_prime_pairs()
    pairs = [None] + [next(gen) for _ in range(N)]  # 1-indexed
    E = [1]
    classes = [None]          # classes[n] = C_n
    designated = set()
    sep = {}                  # stage -> list of (prime, residue)
    undesignated = {}         # j -> primes of pair j outside Delta_{<2j}
    for n in range(1, N + 1):
        if n % 2 == 0:
            r, r2 = pairs[n // 2]
            a, b = r in designated, r2 in designated
            undesignated[n // 2] = [x for x in (r, r2) if x not in designated]
            if a and b:
                pass
            elif a or b:
                s = r2 if a else r
                sep[n] = [(s, 1)]
                sep[n + 1] = [(s, -1)]
            else:
                sep[n] = [(r, 1), (r2, 1)]
                sep[n + 1] = [(r, -1), (r2, 1)]
        Dprev = D_of(E)
        avoid = designated | {x for pr in pairs[1:n + 1] for x in pr}
        C = []
        q = 2
        while len(C) < size(n):
            q = nextprime(q)
            if q in avoid or any(d % q == 0 for d in Dprev):
                continue
            C.append(q)
        mods = [2 ** (n + 1), prod(C) ** 2]
        res = [2 ** n - 1, prod(C)]
        for p in designated:
            mods.append(p); res.append(1)
        for p, c in sep.get(n, []):
            mods.append(p); res.append(c % p)
        # sympy's crt silently accepts non-coprime moduli with compatible residues
        assert all(gcd(a, b) == 1 for i, a in enumerate(mods) for b in mods[i + 1:]), (n, mods)
        f, M = crt(mods, res)
        f = int(f) or int(M)
        assert f > 1, n
        designated |= set(C)
        classes.append(C)
        E.append(f)
    # (F1): a prime of pair j outside Delta_{<2j} is never designated later
    for j, xs in undesignated.items():
        assert not designated & set(xs), (j, xs)
    return E, classes, pairs, designated


def v(p, x):
    k = 0
    while x % p == 0:
        x //= p; k += 1
    return k


def check(E, classes, pairs, designated):
    """Return a list of failures (empty means every truncation check passed)."""
    N = len(E) - 1
    f = E
    D = sorted(D_of(E))
    bad = []
    # pinning: v_2(f_n + 1) = n
    for n in range(1, N + 1):
        if v(2, f[n] + 1) != n:
            bad.append(('pin', n))
    # designated classes: valuation 1 at f_k and 2 f_k, 0 elsewhere in D(E_N)
    for k in range(1, N + 1):
        for p in classes[k]:
            prof = {d: v(p, d) for d in D if d % p == 0}
            if prof != {f[k]: 1, 2 * f[k]: 1}:
                bad.append(('class', k, p, prof))
    # separation of processed pairs
    for j in range(1, (N - 1) // 2 + 1):
        r, r2 = pairs[j]
        same = any(r in C and r2 in C for C in classes[1:])
        prof = [tuple(v(p, d) for d in D) for p in (r, r2)]
        if same == (prof[0] != prof[1]):
            bad.append(('sep', j, r, r2))
        # (S) itself: unless both are designated before stage 2j, exactly one of
        # r, r2 divides s_j = f_(2j) + f_(2j+1) (the other sees s_j = 2). Without
        # this, accidental divisibilities in the truncation can separate the pair.
        early = set().union(*classes[1:2 * j])
        if not (r in early and r2 in early):
            s = f[2 * j] + f[2 * j + 1]
            if (s % r == 0) == (s % r2 == 0):
                bad.append(('sep_s', j, r, r2))
    return bad


if __name__ == '__main__':
    import sys
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    E, classes, pairs, des = build(N)
    for n in range(1, N + 1):
        print(f"n={n}: C_n={classes[n]}, f_n has {len(str(E[n]))} digits")
    print("processed pairs:", pairs[1:(N - 1) // 2 + 1])
    print("failures:", check(E, classes, pairs, des))
