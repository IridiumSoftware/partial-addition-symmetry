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

`build_free` is the variant with free primes, for G_E = prod_k Sym(C_k) x Sym(R)
(draft proof: drafts/2026-12-29-Q2-free-primes.md, claim C69). After f_n it also
picks a prime r_n that divides no element of D({1, f_1, ..., f_n}), is not
designated, not free already and not in pairs 1..n. Changes to the stages:
  - C_n also avoids the free primes chosen so far;
  - (R) f_n = 1 mod every free prime chosen so far;
  - (S) imposes nothing on a pair that contains a free prime chosen so far.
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
    """Stages 1..N of C40: (E, classes, pairs, designated)."""
    return _build(N, size, None)[:4]


def least_free(E, avoid):
    """Least odd prime outside `avoid` that divides no element of D(E)."""
    D = D_of(E)
    q = 3
    while q in avoid or any(d % q == 0 for d in D):
        q = nextprime(q)
    return q


def large_free(E, avoid):
    """Least prime > 2 max E outside `avoid`; it exceeds every element of D(E)."""
    q = nextprime(2 * max(E))
    while q in avoid:
        q = nextprime(q)
    return q


def free_conditions(free):
    """(R): the residue imposed on f_n modulo each free prime chosen before stage n."""
    return [(r, 1) for r in free]


def build_free(N, size=lambda n: 2, pick=least_free, stages=None):
    """Stages 1..N of C69: (E, classes, pairs, designated, free).

    `pick(E, avoid)` chooses r_n; `stages` limits the stages n that choose one
    (default: all). With `large_free` the number of digits of f_n roughly doubles
    at every such stage, so use few of them."""
    return _build(N, size, lambda n, E, avoid:
                  pick(E, avoid) if stages is None or n in stages else None)


def _build(N, size, choose_free):
    gen = odd_prime_pairs()
    pairs = [None] + [next(gen) for _ in range(N)]  # 1-indexed
    E = [1]
    classes = [None]          # classes[n] = C_n
    designated = set()
    free = []                 # r_1, r_2, ... (stays empty for C40)
    sep = {}                  # stage -> list of (prime, residue)
    undesignated = {}         # j -> primes of pair j neither designated nor free at 2j
    for n in range(1, N + 1):
        if n % 2 == 0:
            r, r2 = pairs[n // 2]
            a, b = r in designated, r2 in designated
            undesignated[n // 2] = [x for x in (r, r2)
                                    if x not in designated and x not in free]
            if (a and b) or r in free or r2 in free:
                pass
            elif a or b:
                s = r2 if a else r
                sep[n] = [(s, 1)]
                sep[n + 1] = [(s, -1)]
            else:
                sep[n] = [(r, 1), (r2, 1)]
                sep[n + 1] = [(r, -1), (r2, 1)]
        Dprev = D_of(E)
        avoid = designated | set(free) | {x for pr in pairs[1:n + 1] for x in pr}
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
        for p, c in free_conditions(free) + sep.get(n, []):
            mods.append(p); res.append(c % p)
        # sympy's crt silently accepts non-coprime moduli with compatible residues
        assert all(gcd(a, b) == 1 for i, a in enumerate(mods) for b in mods[i + 1:]), (n, mods)
        f, M = crt(mods, res)
        f = int(f) or int(M)
        assert f > 1, n
        designated |= set(C)
        classes.append(C)
        E.append(f)
        if choose_free:
            q = choose_free(n, E, avoid | set(C))
            if q is not None:
                free.append(int(q))
    # (F1): a prime of pair j outside Delta_{<2j} is never designated later, and
    # one that is not free at stage 2j never becomes free
    for j, xs in undesignated.items():
        assert not (designated | set(free)) & set(xs), (j, xs)
    assert not designated & set(free) and len(free) == len(set(free))
    return E, classes, pairs, designated, free


def v(p, x):
    k = 0
    while x % p == 0:
        x //= p; k += 1
    return k


def check(E, classes, pairs, designated, free=()):
    """Return a list of failures (empty means every truncation check passed).

    With `free` (from build_free): no free prime divides an element of D(E_N);
    a processed pair has equal profiles if both primes are free, different ones
    if one is; (S) is checked on the pairs without a free prime."""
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
    # free primes: valuation 0 on all of D(E_N)
    for r in free:
        hit = [d for d in D if d % r == 0]
        if hit:
            bad.append(('free', r, len(hit)))
    # separation of processed pairs
    for j in range(1, (N - 1) // 2 + 1):
        r, r2 = pairs[j]
        same = any(r in C and r2 in C for C in [*classes[1:], free])
        prof = [tuple(v(p, d) for d in D) for p in (r, r2)]
        if same == (prof[0] != prof[1]):
            bad.append(('sep', j, r, r2))
        if r in free or r2 in free:
            continue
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
