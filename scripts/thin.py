"""Finite stages of an arbitrarily thin set E with G_E trivial (claim C59).

This is the first construction for C59. Its proof is in
drafts/2026-12-22-thin-rigid-sets.md; the note now uses that of C89
(residue.thin).

E = {1} u {f_1 < f_2 < ...}; {p_n, q_n} is the n-th pair of distinct odd primes.
  (a) f_n = 2^n - 1 mod 2^(n+1)          -> v_2(f_n + 1) = n, so E is pinned
  (b) f_n = 0 mod p_n, f_n = 1 mod q_n   -> f_n separates p_n from q_n
  (c) h(f_n) >= n + 1                    -> |E n [1, N]| <= h(N)
Only finitely many stages can be built, so checks on them are about the
truncation {1, f_1, ..., f_N}, not the infinite statement.
"""
from sympy.ntheory.modular import crt

from profinite import odd_prime_pairs


def build(N, floor):
    """Stages 1..N. floor(n) is an integer x with h(x) >= n + 1, so that
    f_n >= floor(n) gives (c). Returns E and the pairs (p_n, q_n)."""
    gen = odd_prime_pairs()
    E, pairs = [1], []
    for n in range(1, N + 1):
        p, q = next(gen)
        r, M = map(int, crt([2 ** (n + 1), p, q], [2 ** n - 1, 0, 1]))
        low = max(floor(n), E[-1] + 1)
        E.append(low + (r - low) % M)       # least element of the class >= low
        pairs.append((p, q))
    return E, pairs
