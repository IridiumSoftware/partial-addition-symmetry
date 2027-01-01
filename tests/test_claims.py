"""Checks for the COMPUTED claims in claims.md. Claim IDs are in each test name.
Fast suite: python -m pytest -q -m "not slow"   Full: python -m pytest -q"""
import random
import sys
import threading
from collections import Counter, defaultdict
from itertools import chain, combinations, combinations_with_replacement, permutations
from math import factorial, isqrt, prod

import pytest
from sympy import factorint, isprime, n_order, primerange

from refine import solve
from pinned import pinned_primes
from fastH import H_elements, extend, fac, order
import brute
import images
import wide
import gap_cross_check


def orders(G):
    return Counter(order(g) for g in G)


# --- C8, C15, C16, C17: exact groups for specific finite sets ---------------

KNOWN = {
    (3,): 1,
    (3, 5): 2,
    (21, 55): 8,
    (5, 6, 7): 2,
    (3, 7, 19): 6,
    (99, 147, 847): 3,
    (147, 2527, 10051, 207): 4,
    (13467, 4920547, 36500719, 1850047, 639): 5,
}


@pytest.mark.parametrize('E,size', KNOWN.items())
def test_C8_C15_C16_C17_group_orders(E, size):
    assert solve(E)['size'] == size


def test_C15_diagonal_swap_567():
    G = solve((5, 6, 7))['H']
    moved = [{p: q for p, q in g.items() if p != q} for g in G]
    assert {5: 7, 7: 5, 11: 13, 13: 11} in moved


def test_C16_isomorphism_types():
    # order 8 with 5 involutions and 2 elements of order 4 -> dihedral D4
    assert orders(solve((21, 55))['H']) == Counter({1: 1, 2: 5, 4: 2})
    # order 6 with 3 involutions and 2 of order 3 -> S3
    assert orders(solve((3, 7, 19))['H']) == Counter({1: 1, 2: 3, 3: 2})


@pytest.mark.parametrize('E,n', [((99, 147, 847), 3),
                                 ((147, 2527, 10051, 207), 4),
                                 ((13467, 4920547, 36500719, 1850047, 639), 5)])
def test_C17_cyclic(E, n):
    G = solve(E)['H']
    assert len(G) == n and n in {order(g) for g in G}


@pytest.mark.slow
@pytest.mark.skipif(not gap_cross_check.gap_available(), reason='gap not on PATH')
def test_C16_C17_gap_cross_check():
    # Independent recomputation in GAP (scripts/gap/cross_check.g): same elements
    # as the Python solver, and the claimed isomorphism types via IdGroup.
    gap = gap_cross_check.run_gap()
    assert set(gap) == {tuple(sorted(E)) for E in KNOWN}
    for E, r in gap.items():
        py = [{p: q for p, q in g.items() if p != q} for g in solve(E)['H']]
        assert gap_cross_check.as_moved(r['elements']) == {frozenset(g.items()) for g in py}, E
    # C16: {21, 55} is dihedral of order 8 on {3, 5, 7, 11}
    assert gap[(21, 55)]['id'] == [8, 3] and gap[(21, 55)]['orbits'] == [[3, 5, 7, 11]]
    # C16: {3, 7, 19} is S3, acting faithfully on both triples
    r = gap[(3, 7, 19)]
    assert r['id'] == [6, 1] and r['orbits'] == [[3, 7, 19], [5, 11, 13]]
    assert r['orbit_actions'] == ['S3', 'S3']
    # C17: exactly Z/3, Z/4, Z/5
    assert gap[(99, 147, 847)]['id'] == [3, 1]
    assert gap[(147, 207, 2527, 10051)]['id'] == [4, 1]
    assert gap[(639, 13467, 1850047, 4920547, 36500719)]['id'] == [5, 1]


# --- Independent implementations agree (V&V of the solver itself) -----------

def test_solvers_agree_on_random_small_sets():
    rng = random.Random(2026)
    for _ in range(60):
        E = tuple(sorted(rng.sample(range(1, 45), rng.randint(1, 3))))
        n_brute = len(brute.H(set(E))[1])
        n_fast = len(H_elements(set(E))[1])
        n_refine = solve(E)['size']
        assert n_brute == n_fast == n_refine, E


def test_pinned_finder_matches_enumeration():
    rng = random.Random(7)
    for _ in range(60):
        E = rng.sample(range(1, 80), rng.randint(1, 4))
        r = solve(E)
        if r['capped']:
            continue
        assert pinned_primes(E)[0] == set(r['pinned']), E


# --- C4: Lemma 3, 2 is fixed by every element for nonempty E -----------------

def test_C4_two_always_fixed():
    # Sanity check on G_E, a subset of S_E: every element fixes 2.
    rng = random.Random(11)
    for _ in range(80):
        E = rng.sample(range(1, 120), rng.randint(1, 4))
        r = solve(E)
        assert not r['capped'], E
        for g in r['H']:
            assert g.get(2, 2) == 2


def test_C4_two_fixed_in_S_E_truncated():
    # The claim is about S_E (no phi(E) = E condition). Search S_E with every
    # prime of D free to map to any prime up to 2 * max(D): all fix 2.
    rng = random.Random(41)
    for _ in range(30):
        E = tuple(sorted(rng.sample(range(1, 20), rng.randint(1, 3))))
        D = set(E) | {a + b for a in E for b in E}
        P, sols = wide.search(E, 2 * max(D), invariant=False)
        assert sols, E
        assert all(g[2] == 2 for g in sols), E


# --- C5, C7: Lemmas 4 and 5 checked without assuming Lemma 4 -----------------

def _wide_G(E):
    D = set(E) | {a + b for a in E for b in E}
    return D, *wide.search(E, max(D))          # exhaustive for G_E (see wide.py)


def test_C5_free_primes_split_off_exhaustive():
    # Images range over all primes <= max(D), not just P(E). Lemma 4 says the
    # images stay in P(E); the solvers, which assume it, must find the same set.
    rng = random.Random(5)
    for _ in range(60):
        E = tuple(sorted(rng.sample(range(1, 45), rng.randint(1, 3))))
        D, P, sols = _wide_G(E)
        assert all(set(g.values()) == set(P) for g in sols), E
        Pb, ref = brute.H(set(E))
        assert {frozenset(g.items()) for g in sols} == {frozenset(g.items()) for g in ref}, E


def test_C7_pinned_sets_give_young_subgroups():
    # For E pinned (every element of G_E fixes E pointwise), G_E on P(E) is
    # the product of Sym(C) over classes of primes with equal valuation profiles.
    rng = random.Random(17)
    checked = 0
    for _ in range(80):
        E = tuple(sorted(rng.sample(range(1, 45), rng.randint(1, 3))))
        D, P, sols = _wide_G(E)
        def phi(g, n):
            r = 1
            for p, e in factorint(n).items():
                r *= g[p] ** e
            return r
        if not all(phi(g, a) == a for g in sols for a in E):
            continue
        checked += 1
        Ds = sorted(D)
        prof = {p: tuple(factorint(d).get(p, 0) for d in Ds) for p in P}
        classes = Counter(prof.values())
        assert len(sols) == prod(factorial(k) for k in classes.values()), E
        assert all(prof[g[p]] == prof[p] for g in sols for p in P), E
    assert checked >= 20


# --- C6: G_{1..N} fixes every prime <= 2N (constrained part trivial) ---------

@pytest.mark.parametrize('N', [1, 2, 5, 10, 20])
def test_C6_initial_segments(N):
    r = solve(tuple(range(1, N + 1)))
    assert r['size'] == 1
    assert set(r['P']) == set(primerange(2, 2 * N + 1))


# --- C19: bases theorem prediction vs brute-force coverage -------------------

def covered_brute(p, B):
    if any(b % p == 0 for b in B):
        return True
    R, frontier = {1}, [1]
    while frontier:
        x = frontier.pop()
        for b in B:
            y = x * b % p
            if y not in R:
                R.add(y); frontier.append(y)
    return any((-r) % p in R for r in R)


def free_pred(p, B):
    if p == 2 or any(b % p == 0 for b in B):
        return False
    return all(n_order(b, p) % 2 == 1 for b in B)


# Same primes and base sets as the note's computer check (scripts/exp_bases.py).
@pytest.mark.parametrize('B', [(2,), (3,), (5,), (6,), (10,), (2, 3), (2, 3, 5), (2, 3, 5, 7)])
def test_C19_bases_prediction(B):
    for p in primerange(2, 3000):
        assert free_pred(p, B) != covered_brute(p, B), (B, p)


# --- C10, C11: number-theory facts behind the powers-of-2 and Fibonacci proofs

def fib_mod(n, m):
    def fd(k):
        if k == 0:
            return (0, 1)
        a, b = fd(k >> 1)
        c = (a * ((2 * b - a) % m)) % m
        d = (a * a + b * b) % m
        return (d, (c + d) % m) if k & 1 else (c, d)
    return fd(n)[0]


def vp_fib(p, n, k=6):
    x, j = fib_mod(n, p ** k), 0
    while x % p == 0 and j < k:
        x //= p; j += 1
    return j


def fib_rank(p):
    a, b, n = 0, 1, 0          # (F_n, F_(n+1)) mod p
    while True:
        a, b, n = b, (a + b) % p, n + 1
        if a == 0:
            return n


def test_C11_rank_separation():
    # Facts the Fibonacci proof uses, for primes below 3000: every prime has a
    # rank z (divides some F_n); 2 and 5 are alone in their rank classes; and
    # for odd p != 5, k = p raises v_p(F_(zk)) by 1 but leaves v_r unchanged
    # for every other prime r of the same rank.
    by_z = defaultdict(list)
    for p in primerange(2, 3000):
        by_z[fib_rank(p)].append(p)
    assert by_z[3] == [2] and by_z[5] == [5]
    pairs = 0
    for z, ps in by_z.items():
        for p in ps:
            if p in (2, 5):
                continue
            assert vp_fib(p, z * p) == vp_fib(p, z) + 1, p
            for r in ps:
                if r != p:
                    pairs += 1
                    assert vp_fib(r, z * p) == vp_fib(r, z), (p, r)
    assert pairs > 0


def test_C11_F31_example():
    assert factorint(fib_mod(31, 10 ** 12)) == {557: 1, 2417: 1}
    assert vp_fib(557, 31 * 557) == 2 and vp_fib(2417, 31 * 557) == 1


def v_2m_plus_1(r, m, k=8):
    x, j = (pow(2, m, r ** k) + 1) % r ** k, 0
    while x % r == 0 and j < k:
        x //= r; j += 1
    return j


def test_C10_free_iff_odd_order_and_profile_support():
    # An odd prime p divides some 2^m + 1 exactly when ord_p(2) is even, and
    # then (ord = 2c) exactly for m an odd multiple of c.
    for p in primerange(3, 3000):
        o = n_order(2, p)
        hits = [m for m in range(1, 2 * o + 1) if pow(2, m, p) == p - 1]
        if o % 2:
            assert not hits, p
        else:
            c = o // 2
            assert hits == [c, 3 * c], p


def test_C10_lte_separates_primes_of_equal_order():
    # Lifting the exponent with k = p: v_p(2^(cp) + 1) rises by 1, while
    # v_r(2^(cp) + 1) is unchanged for every other prime r with ord_r(2) = 2c.
    by_c = defaultdict(list)
    for p in primerange(3, 5000):
        o = n_order(2, p)
        if o % 2 == 0:
            by_c[o // 2].append(p)
    pairs = 0
    for c, ps in by_c.items():
        for p in ps:
            assert v_2m_plus_1(p, c * p) == v_2m_plus_1(p, c) + 1, p
            for r in ps:
                if r != p:
                    pairs += 1
                    assert v_2m_plus_1(r, c * p) == v_2m_plus_1(r, c), (p, r)
    assert pairs > 0


def test_C10_primes_7_mod_8_never_divide_2c_plus_1():
    for p in primerange(3, 20000):
        if p % 8 == 7:
            assert n_order(2, p) % 2 == 1


# --- C22: Fibonacci and Lucas numbers reach every prime (Q1) ----------------

def lucas_residues(p, a0, a1):
    seen, R = set(), set()
    a, b = a0 % p, a1 % p
    while (a, b) not in seen:
        seen.add((a, b)); R.add(a); a, b = b, (a + b) % p
    return R


def reaches(p, a0, a1):
    # p divides some element of D = E u (E + E) for E = {a0, a1, a0 + a1, ...}
    R = lucas_residues(p, a0, a1)
    return 0 in R or any((-r) % p in R for r in R)


SEQS = {'Fibonacci': (1, 2), 'Lucas': (2, 1)}


def test_C22_fibonacci_lucas_reach_small():
    for a0, a1 in SEQS.values():
        assert all(reaches(p, a0, a1) for p in primerange(2, 2000))


@pytest.mark.slow
def test_C22_fibonacci_lucas_reach_every_prime_below_20000():
    for name, (a0, a1) in SEQS.items():
        miss = [p for p in primerange(2, 20000) if not reaches(p, a0, a1)]
        assert miss == [], name


# --- C30: Lucas numbers ------------------------------------------------------

def test_C30_lucas_identity_and_pinning():
    F, L = [0, 1], [2, 1]
    for _ in range(80):
        F.append(F[-1] + F[-2]); L.append(L[-1] + L[-2])
    # L_(n+1) + L_(n-1) = 5 F_n puts 5 F_n in D (the covering step).
    assert all(L[n + 1] + L[n - 1] == 5 * F[n] for n in range(1, 80))
    # Truncations pin every prime in reach.
    for N in (100, 1000, 10 ** 4):
        E = sorted({x for x in L if x <= N})
        pin, P = pinned_primes(E)
        assert set(pin) == set(P), N


# --- C23: collapse within reach is immediate (Section 3.3), regression at small N ----

@pytest.mark.parametrize('N', [2, 3, 4, 10, 30, 100, 300, 1000])
def test_C23_primes_every_prime_in_reach_is_pinned(N):
    E = list(primerange(2, N + 1))
    pin, P = pinned_primes(E)
    assert set(pin) == set(P), N
    # Primes in reach above N are p + 2 for a prime p <= N (a sum q = p + 2).
    assert all(q - 2 in E for q in P if q > N), N


@pytest.mark.parametrize('N', [5, 7, 11, 13])
def test_C29_primes_collapse_in_S_E(N):
    # Truncated S_E (no phi(E) = E condition, images up to 2 max D): only the
    # identity survives on the primes in reach, as the proof predicts for N >= 5.
    E = list(primerange(2, N + 1))
    D = set(E) | {a + b for a in E for b in E}
    P, sols = wide.search(E, 2 * max(D), invariant=False)
    assert len(sols) == 1 and all(sols[0][p] == p for p in P), N


def test_C29_bound_N_ge_5_needed_for_S_E():
    # For E = {2, 3}, sigma(3) = 5, sigma(5) = 7 is additive on every pair.
    P, sols = wide.search([2, 3], 20, invariant=False)
    assert {3: 5, 5: 7} in [{p: s[p] for p in (3, 5)} for s in sols]


@pytest.mark.parametrize('N', [100, 1000, 10 ** 4])
def test_C23_squares_every_prime_in_reach_is_pinned(N):
    E = [k * k for k in range(1, isqrt(N) + 1)]
    pin, P = pinned_primes(E)
    assert set(pin) == set(P), N


# --- C18: every finite group occurs (E in an arithmetic progression of primes)

AP_A, AP_D = 43142746595714191, 23681770 * 223092870    # 26 primes in progression


def sum_automorphisms(S):
    """A(S): permutations of S preserving every coincidence s + t = u + v, both
    ways. Brute force, independent of the solvers."""
    S = sorted(S)
    sums = defaultdict(list)
    for s, t in combinations_with_replacement(S, 2):
        sums[s + t].append((s, t))
    out = []
    for image in permutations(S):
        m = dict(zip(S, image))
        images = [{m[s] + m[t] for s, t in pairs} for pairs in sums.values()]
        if all(len(i) == 1 for i in images) and len(set.union(*images)) == len(sums):
            out.append(m)
    return out


def test_C18_step1_H_E_is_sum_automorphisms():
    assert all(isprime(AP_A + AP_D * m) for m in range(26))
    rng = random.Random(2026)
    sizes = set()
    for _ in range(100):
        S = sorted(rng.sample(range(0, 26, 2), rng.randint(2, 6)))
        q = {s: AP_A + AP_D * s for s in S}
        r = solve(list(q.values()))
        assert not r['capped']
        expected = {tuple(q[m[s]] for s in S) for m in sum_automorphisms(S)}
        assert {tuple(h.get(q[s], q[s]) for s in S) for h in r['H']} == expected, S
        assert len(r['H']) == len(expected), S
        sizes.add(len(expected))
    assert len(sizes) >= 4


def test_C18_step2_graph_encoding():
    # Every labelled graph on n <= 4 vertices with at most 7 vertices + edges.
    for n in range(1, 5):
        pairs = list(combinations(range(n), 2))
        for k in range(min(len(pairs), 7 - n) + 1):
            for edges in combinations(pairs, k):
                # Base 5: vertex 2*5^v, edge 5^u + 5^v (all even, no carries in sums).
                S = [2 * 5 ** v for v in range(n)] + [5 ** u + 5 ** v for u, v in edges]
                assert all(s % 2 == 0 for s in S)
                es = {frozenset(e) for e in edges}
                aut = {p for p in permutations(range(n))
                       if all(frozenset((p[u], p[v])) in es for u, v in edges)}
                got = [tuple(m[2 * 5 ** v] for v in range(n)) for m in sum_automorphisms(S)]
                assert sorted(got) == sorted(tuple(2 * 5 ** p[v] for v in range(n)) for p in aut)



# --- C33: explicit prime certificates for small groups -----------------------

@pytest.mark.parametrize('E,expected', [
    # Z/2: 3 + 5 = 8, swap 3 <-> 5
    ((3, 5), Counter({1: 1, 2: 1})),
    # D4: 4-cycle of sums 4*prime (v2 = 2), diagonals 2*prime
    ((13, 31, 61, 103), Counter({1: 1, 2: 5, 4: 2})),
    # Z/3: 1021 fixed, 101 -> 953 -> 269 -> 101
    ((101, 269, 953, 1021), Counter({1: 1, 3: 2})),
    # Z/4: 73 -> 113 -> 677 -> 157 -> 73
    ((73, 113, 157, 677), Counter({1: 1, 2: 1, 4: 2})),
    # Z/6 (brute-force cross-check takes ~4 min)
    pytest.param((293, 1433, 1481, 2053, 2081), Counter({1: 1, 2: 1, 3: 2, 6: 2}),
                 marks=pytest.mark.slow),
])
def test_C33_prime_certificates(E, expected):
    assert all(isprime(p) for p in E)
    G = solve(E)['H']
    assert Counter(order(g) for g in G) == expected
    # independent brute-force reference gives the same elements
    _, B = brute.H(E)
    norm = lambda gs: {frozenset((p, q) for p, q in g.items() if p != q) for g in gs}
    assert norm(B) == norm(G)

# --- C34: Z/5 prime certificate by construction ------------------------------

@pytest.mark.slow  # brute-force cross-check takes ~4.5 min
def test_C34_z5_prime_certificate():
    # 5-cycle 283 -> 1051 -> 619 -> 1663 -> 751 -> 283
    C = (283, 1051, 619, 1663, 751)
    assert all(isprime(p) for p in C) and len({p % 4 for p in C}) == 1
    # designed shape (search order 283, 619, 751, 1051, 1663): p_i + p_{i+1} = 2*l_i*x_i, p_i + p_{i+2} = 2*l_i*y_i;
    # all sums 2*(two distinct primes); 15 odd primes in all, 5 of them each shared by one side and one chord
    sums = [C[i] + C[(i + d) % 5] for d in (1, 2) for i in range(5)]
    odd = []
    for s in sums:
        f = factorint(s)
        assert f[2] == 1 and len(f) == 3 and all(e == 1 for e in f.values())
        odd += [q for q in f if q != 2]
    assert len(set(odd)) == 15 and not set(odd) & set(C)
    G = solve(C)['H']
    assert Counter(order(g) for g in G) == Counter({1: 1, 5: 4})
    assert any(all(g[C[i]] == C[(i + 1) % 5] for i in range(5)) for g in G)
    _, B = brute.H(C)
    norm = lambda gs: {frozenset((p, q) for p, q in g.items() if p != q) for g in gs}
    assert norm(B) == norm(G)

# --- C35: A5 prime certificate by construction ------------------------------

A5_CERT = (290759666074276174283792341737892724288909653,
           808236296552674905360578854128396602196729997,
           1081149025818908335002220333587526417255928617,
           1542130429328513025881786787847585599877479733,
           1896826763190068095379402200483474939025867029)

@pytest.mark.parametrize('E', [(3, 5), (3, 7, 19), (13, 31, 61, 103), (101, 269, 953, 1021),
                               (73, 113, 157, 677), (283, 619, 751, 1051, 1663)])
def test_C35_images_agrees_with_refine(E):
    # the image method (scripts/images.py) reproduces refine.solve on the small certificates
    _, G = images.H(E)
    norm = lambda gs: {frozenset((p, q) for p, q in g.items() if p != q) for g in gs}
    assert norm(G) == norm(solve(E)['H'])

def test_C35_a5_prime_certificate():
    E = A5_CERT
    assert all(isprime(p) for p in E) and len({p % 12 for p in E}) == 1
    # designed shape: each sum = 2 * (3 aux primes) * (3 aux primes)^2 * (one private prime),
    # aux primes 5..59, each dividing exactly 4 sums (twice to exponent 1, twice to exponent 2)
    aux_count = Counter()
    privates = []
    for a, b in combinations(E, 2):
        f = factorint(a + b)
        assert f[2] == 1 and len(f) == 8
        small = {q: e for q, e in f.items() if 2 < q < 60}
        assert sorted(small.values()) == [1, 1, 1, 2, 2, 2]
        aux_count.update((q, e) for q, e in small.items())
        (c, e), = [(q, e) for q, e in f.items() if q > 60]
        assert e == 1
        privates.append(c)
    assert len(set(privates)) == 10
    assert set(aux_count.values()) == {2} and len({q for q, _ in aux_count}) == 15
    P, G = images.H(E)
    assert Counter(order(g) for g in G) == Counter({1: 1, 2: 15, 3: 20, 5: 24})
    idx = {p: i for i, p in enumerate(sorted(E))}
    acts = {tuple(idx[g[p]] for p in sorted(E)) for g in G}
    even = {p for p in permutations(range(5))
            if sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0}
    assert acts == even

# --- C31: squares up to N collapse immediately -------------------------------

@pytest.mark.parametrize('K', range(1, 8))
def test_C31_squares_collapse_in_S_E(K):
    # Truncated S_E: no phi(E) = E condition, images up to 2 max D = 4 K^2.
    P, sols = wide.search([k * k for k in range(1, K + 1)], 4 * K * K, invariant=False)
    assert len(sols) == 1 and all(sols[0][p] == p for p in P)


def test_C31_induction_identity():
    for p in primerange(3, 10 ** 4):
        x, y = (p + 1) // 2, (p - 1) // 2
        assert 1 <= y < x < p and p * p + 1 == 2 * (x * x + y * y)


def test_C31_primes_in_reach_above_K_lie_in_D():
    for K in range(1, 41):
        sq = [k * k for k in range(1, K + 1)]
        sums = {a + b for a in sq for b in sq}
        reach = {p for d in sums | set(sq) for p in wide.fac(d)}
        assert all(q in sums for q in reach if q > K), K


# --- C21: densities ----------------------------------------------------------

def pappalardi_rho(m, ps):
    """Density of primes p with m | ord_p(<ps>), for <ps> generated by distinct
    primes. Port of the PARI function rho(m, q) in Pappalardi, Math. Comp. 84
    (2015), section 8, with q = prod(ps)."""
    from fractions import Fraction as F
    from math import gcd
    from sympy import divisors, isprime
    r, q = len(ps), prod(ps)
    rh = F(gcd(2, m), m)
    for l in divisors(m):
        if isprime(l) and l > 2:
            rh *= F(l ** 2 * (l ** r - 1), (l - 1) * (l ** (r + 1) - 1))
    u1 = u2 = u3 = 0
    for l in divisors(gcd(m, q)):
        u1 += l % 4 == 1; u3 += l % 4 == 3; u2 += l % 4 == 2
    if m % 2:
        psi = 0
    elif m % 4 == 2:
        psi = u1 + (F(1, 2 ** r) - 1) * (u3 + F(u2, 2 ** (r + 1)))
    elif m % 8 == 4:
        psi = u1 + u3 + (F(1, 2 ** r) - 1) * u2
    else:
        psi = u1 + u3 + u2
    return rh * (1 - F(psi) / (2 ** (r + 1) - 1))


def free_share_field_degree(k, with2):
    """The note's field-degree count of the odd-order density for k
    multiplicatively independent positive generators."""
    from fractions import Fraction as F
    if not with2:
        return F(1, 2 ** (k + 1) - 1)
    x = F(1, 2 ** (k + 1))
    return x + 2 * x ** 3 / (1 - x)


def test_C21_field_degree_count_matches_pappalardi():
    from fractions import Fraction as F
    from sympy import prime
    for r in range(1, 8):
        with2 = [prime(i) for i in range(1, r + 1)]       # 2, 3, ..., p_r
        no2 = [prime(i) for i in range(2, r + 2)]         # 3, ..., p_(r+1)
        assert 1 - pappalardi_rho(2, with2) == free_share_field_degree(r, True)
        assert 1 - pappalardi_rho(2, no2) == free_share_field_degree(r, False)
    # Pappalardi's introduction: <2> 17/24, <3> 2/3, <2,3> 195/224, <3,5> 6/7.
    assert pappalardi_rho(2, [2]) == F(17, 24)
    assert pappalardi_rho(2, [3]) == F(2, 3)
    assert pappalardi_rho(2, [2, 3]) == F(195, 224)
    assert pappalardi_rho(2, [3, 5]) == F(6, 7)
    # His section 8 table, m = 2, row "Theorem 1" (truncated to 7 digits).
    table = [0.7083333, 0.8705357, 0.9369791, 0.9686869, 0.9843672, 0.9921865, 0.9960936]
    for r, t in enumerate(table, 1):
        assert abs(float(pappalardi_rho(2, [prime(i) for i in range(1, r + 1)])) - t) < 1e-7


@pytest.mark.slow
def test_C21_density_base2_near_hasse():
    ps = list(primerange(3, 10 ** 6))
    share = sum(1 for p in ps if free_pred(p, (2,))) / len(ps)
    assert abs(share - 7 / 24) < 0.003


# --- C32: finite stages of the construction for a whole G_E ------------------

def _extends(E, image):
    """Does the map E -> image extend to a prime permutation additive on E?
    Exact search, with no assumption about which primes are marked."""
    m = dict(zip(E, image))
    cons = [(a, m[a]) for a in E]
    cons += [(a + b, m[a] + m[b]) for a, b in combinations_with_replacement(E, 2)]
    P = {p for x, _ in cons for p in fac(x)}
    if {p for _, y in cons for p in fac(y)} != P:
        return False

    class Found(Exception):
        pass

    class Stop(list):
        def append(self, _):
            raise Found

    cons.sort(key=lambda c: len(fac(c[0])))
    try:
        extend({}, cons, set(), sorted(P), Stop())
    except Found:
        return True
    return False


@pytest.mark.parametrize('edges, e, F', [
    ([], [3160300067, 10954508867], [7836178753122733, 8853000840892333]),
    ([], [1206353311, 4047250111, 15410837311], [22978334379089, 2691266032673489]),
    ([(0, 1)], [1206353311, 4047250111, 15410837311],
     [2975971875644291529898289, 978880448746289]),
    ([(0, 1), (1, 2)], [1206353311, 4047250111, 15410837311],
     [119680427806953398255432536726647089, 1843812312749489]),
])
def test_C32_finite_stages(edges, e, F):
    # Two f's, held fixed (the tags that pin them are too large to compute with).
    n = len(e)
    es = {frozenset(x) for x in edges}
    aut = {p for p in permutations(range(n))
           if {frozenset((p[u], p[v])) for u, v in edges} == es}
    got = {p for p in permutations(range(n)) if _extends(e + F, [e[i] for i in p] + F)}
    assert got == aut


# C36: Cayley-star construction (drafts/2026-12-12-Q1-classical-construction.md)

def _star():
    import importlib, os, sys
    d = os.path.join(os.path.dirname(__file__), '..', 'drafts', 'q1-scratch')
    if d not in sys.path:
        sys.path.insert(0, d)
    return importlib.import_module('star_construct')


def test_C36_star_design_symbolic():
    """Combinatorial lemma: the labelled Cayley-star design's symmetry group, found by brute force
    over all n! permutations, is exactly the left-regular representation (all groups of order 3..8)."""
    sc = _star()
    for name, T in sc.GROUPS.items():
        size, is_left = sc.symbolic(T)
        assert size == len(T) and is_left, name


STAR_CERTS = {
    'Z3': (32164377478001, 136252719920129, 202848083553149),
    'Z4': (353652843141022927501, 1500724777794483943129, 2233329190849877543149, 2112711409706069075749),
    'V4': (353754687914948822501, 1499025497632712250629, 2232358880882490783149, 2116584362866502933249),
}


@pytest.mark.parametrize('name', sorted(STAR_CERTS))
def test_C36_star_prime_certificates(name):
    """Star certificates: designed shape (p_u + p_v = 2 D_uv c, c prime), then H_E exactly the
    left-regular group by the exact image method."""
    sc = _star()
    T, E = sc.GROUPS[name], list(STAR_CERTS[name])
    n = len(T)
    ls = [5, 7, 11, 13, 17, 19, 23, 29][:n]
    assert all(isprime(p) for p in E)
    for u in range(n):
        for v in range(u + 1, n):
            q, r = divmod(E[u] + E[v], 2 * sc.D(T, ls, u, v))
            assert r == 0 and isprime(q) and q > max(ls)
    P, phis = images.H(E)
    assert len(phis) == n          # no extra elements hidden by projecting to E
    perms = {tuple(E.index(f[p]) for p in E) for f in phis}
    assert perms == {tuple(T[h][v] for v in range(n)) for h in range(n)}


# --- C37-C39: even perfect numbers ---------------------------------------------

def test_C37_five_and_thirteen_never_reached():
    import perfect
    for q, want in ((5, {1, 3}), (13, {1, 2, 3, 6, 8})):
        m, R = perfect.residues_all_exponents(q)
        assert R == want and perfect.unreachable(R, q)
        # direct: N_p mod q over all primes p < 2000 stays inside R
        assert {perfect.N(p, q) for p in primerange(2, 2000)} <= R
    # all 52 known even perfect numbers, modular
    for q in (5, 13):
        res = [perfect.N(p, q) for p in perfect.KNOWN]
        assert all(r != 0 for r in res)
        assert all((a + b) % q for a in res for b in res)
    # the first 12 exactly, as an independent check of perfect.N
    for p in perfect.KNOWN[:12]:
        n = 2 ** (p - 1) * (2 ** p - 1)
        assert n % 5 and n % 13
        for p2 in perfect.KNOWN[:12]:
            s = n + 2 ** (p2 - 1) * (2 ** p2 - 1)
            assert s % 5 and s % 13


def test_C38_known_perfect_numbers_small_primes():
    import perfect
    assert len(perfect.KNOWN) == 52
    reached, never, notyet, classes = perfect.known_part(B=20000, K=6)
    assert (reached, never, notyet) == (471, 77, 1713)
    assert sorted(len(c) for c in classes) == [2] * 25 + [3]
    assert [1511, 2711, 6691] in classes


@pytest.mark.slow
def test_C39_never_reached_primes_below_2e6():
    import perfect
    f = perfect.free_forever(B=2_000_000, M=20000)
    assert len(f) == 632
    assert f[:10] == [5, 13, 43, 73, 151, 233, 241, 257, 281, 331]
    # Exactly one passing prime has ord_q(2) > 10^4, so the cutoff M = 10^4 gives 631
    # (the count a separate session reported; see the C39 row).
    from sympy import n_order
    assert [(q, n_order(2, q)) for q in f if n_order(2, q) > 10_000] == [(1761601, 11010)]


# --- C40: G_E = prod Sym(C_k) exactly, e.g. (Z/2)^N (drafts/2026-12-13-Q2-profinite.md) ---

@pytest.mark.parametrize('N, sizes', [
    (41, lambda n: 2),          # (Z/2)^N case
    (31, lambda n: n % 3 + 1),  # classes of size 1, 2, 3
])
def test_C40_finite_stages(N, sizes):
    # Truncation E_N only: pinning tags, each C_k private to f_k and 2 f_k,
    # and every processed pair separated unless it lies in one C_k.
    import profinite
    E, classes, pairs, des = profinite.build(N, sizes)
    assert profinite.check(E, classes, pairs, des) == []
    # all three cases of the separation step occur
    kinds = {sum(x in des for x in pairs[j]) for j in range(1, (N - 1) // 2 + 1)}
    assert kinds == {0, 1, 2}


def test_C40_check_catches_broken_rule_C(monkeypatch):
    # Control: if f_n is made divisible by earlier designated primes, the check fails.
    import profinite
    des = profinite.build(15)[3]
    orig = profinite.crt

    def bad_crt(mods, res):
        return orig(mods, [0 if (r == 1 and m in des) else r for m, r in zip(mods, res)])

    monkeypatch.setattr(profinite, 'crt', bad_crt)
    failures = profinite.check(*profinite.build(15))
    assert any(b[0] == 'class' for b in failures)


def test_C40_check_catches_dropped_rule_S(monkeypatch):
    # Control: drop the -1 residue of (S). The profile comparison ('sep') still
    # passes through accidental divisibilities in the truncation; the direct test
    # of the separating sums ('sep_s') must fail.
    import profinite
    orig = profinite.crt

    def no_minus_one(mods, res):
        return orig(mods, [1 if (m % 2 and r == m - 1) else r for m, r in zip(mods, res)])

    monkeypatch.setattr(profinite, 'crt', no_minus_one)
    failures = profinite.check(*profinite.build(31))
    assert failures and {b[0] for b in failures} == {'sep_s'}


# --- C41: finite products S_{c_1} x ... x S_{c_K} (corollary of C40, c_k = 1 for k > K) ---

def test_C41_finite_products():
    # Truncation E_N only. K = 3 with sizes 2, 3, 2, then singletons.
    import profinite
    N, sizes = 31, [2, 3, 2]
    K = len(sizes)
    E, classes, pairs, des = profinite.build(N, lambda n: sizes[n - 1] if n <= K else 1)
    assert profinite.check(E, classes, pairs, des) == []
    assert [len(C) for C in classes[1:]] == sizes + [1] * (N - K)
    # Consistency restatement, not extra evidence: check() already forces every
    # p in C_k to have profile {f_k: 1, 2f_k: 1}, so grouping designated primes by
    # profile must recover C_1, ..., C_K as the groups of size >= 2. Restricted to
    # designated primes because in E_N undesignated prime factors of f_k share
    # C_k's truncated profile (they are separated only at stages beyond N).
    D = sorted(profinite.D_of(E))
    groups = defaultdict(set)
    for p in des:
        groups[tuple(profinite.v(p, d) for d in D)].add(p)
    big = sorted(sorted(g) for g in groups.values() if len(g) >= 2)
    assert big == sorted(sorted(C) for C in classes[1:K + 1])

    # K = 1, sizes [2]: the singleton C_2 = {17} meets the processed pairs, both
    # against designated primes of another class ((7, 17), (11, 17)) and against
    # undesignated primes ((3, 17), (5, 17), (13, 17)).
    N, sizes = 31, [2]
    K = len(sizes)
    E, classes, pairs, des = profinite.build(N, lambda n: sizes[n - 1] if n <= K else 1)
    assert classes[2] == [17]
    processed = set(pairs[1:(N - 1) // 2 + 1])
    assert {(3, 17), (5, 17), (7, 17), (11, 17), (13, 17)} <= processed
    assert profinite.check(E, classes, pairs, des) == []


# --- C42: the C40 set is pinned and covering, yet G_E is nontrivial (Section 4.3) ---

def _C42_mechanism_failures(N, E, classes, pairs, des):
    """Odd primes of processed pairs not covered by the proof's own mechanism:
    p in C_k must divide f_k; an undesignated p must divide f_(2j) + f_(2j+1)
    for some processed pair j = {p, q} with q designated before stage 2j."""
    bad = []
    processed = range(1, (N - 1) // 2 + 1)
    for p in sorted({x for j in processed for x in pairs[j]}):
        if p in des:
            k = next(k for k in range(1, N + 1) if p in classes[k])
            if E[k] % p:
                bad.append(p)
            continue
        ok = False
        for j in processed:
            if p not in pairs[j]:
                continue
            q = pairs[j][1] if pairs[j][0] == p else pairs[j][0]
            if any(q in classes[k] for k in range(1, 2 * j)) and (E[2 * j] + E[2 * j + 1]) % p == 0:
                ok = True
                break
        if not ok:
            bad.append(p)
    return bad


def test_C42_covering():
    # Tests the truncation E_N, not the infinite statement: covering of the odd
    # primes in processed pairs, and a non-singleton class, in E_31 with c = 2.
    import profinite
    N = 31
    E, classes, pairs, des = profinite.build(N, lambda n: 2)
    assert profinite.check(E, classes, pairs, des) == []
    D = profinite.D_of(E)
    assert 2 in D
    odd = {x for pr in pairs[1:(N - 1) // 2 + 1] for x in pr}
    uncovered = sorted(p for p in odd if not any(d % p == 0 for d in D))
    assert uncovered == []
    assert any(len(C) >= 2 for C in classes[1:])
    # The proof's mechanism (designated-partner route), not just some divisor in D.
    assert sorted(odd - des) == [3, 5, 13]
    assert _C42_mechanism_failures(N, E, classes, pairs, des) == []


def test_C42_covering_reversed_labels(monkeypatch):
    # Labeling-free route: with the pair labels reversed, so the "neither" case of
    # (S) lands on the larger prime, the mechanism still covers every prime.
    import profinite
    orig = profinite.odd_prime_pairs
    monkeypatch.setattr(profinite, 'odd_prime_pairs', lambda: ((b, a) for a, b in orig()))
    N = 31
    E, classes, pairs, des = profinite.build(N, lambda n: 2)
    assert pairs[1] == (5, 3)
    assert profinite.check(E, classes, pairs, des) == []
    assert _C42_mechanism_failures(N, E, classes, pairs, des) == []


def test_C42_control_without_minus_one(monkeypatch):
    # Control: drop the -1 residue of (S). Plain covering still holds in the
    # truncation (accidental divisors), but the mechanism check catches 13.
    import profinite
    orig = profinite.crt

    def no_minus_one(mods, res):
        return orig(mods, [1 if (m % 2 and r == m - 1) else r for m, r in zip(mods, res)])

    monkeypatch.setattr(profinite, 'crt', no_minus_one)
    N = 31
    E, classes, pairs, des = profinite.build(N, lambda n: 2)
    D = profinite.D_of(E)
    odd = {x for pr in pairs[1:(N - 1) // 2 + 1] for x in pr}
    assert all(any(d % p == 0 for d in D) for p in odd)
    assert 13 in _C42_mechanism_failures(N, E, classes, pairs, des)


# --- C69: G_E = prod Sym(C_k) x Sym(R), R infinite (drafts/2026-12-29-Q2-free-primes.md) ---

def _C69_build(N, sizes, pick, stages=None):
    import profinite
    return profinite.build_free(N, sizes, getattr(profinite, pick), stages)


@pytest.mark.parametrize('N, sizes, pick, stages', [
    (41, lambda n: 2, 'least_free', None),
    (31, lambda n: n % 3 + 1, 'least_free', None),
    (31, lambda n: 1, 'least_free', None),
    (6, lambda n: 2, 'large_free', None),          # r_n > 2 max E_n at every stage
    (31, lambda n: 2, 'large_free', range(1, 5)),  # the same at stages 1 to 4 only
])
def test_C69_free_primes_truncation(N, sizes, pick, stages):
    # Truncation E_N only, not the infinite statement.
    import profinite
    E, classes, pairs, des, free = _C69_build(N, sizes, pick, stages)
    assert len(E) == N + 1 and len(set(free)) == len(stages or range(N))
    assert not des & set(free)
    # every free prime divides no element of D(E_N) (computed here, not by check)
    D = {a + b for a in E for b in [0] + E}
    assert D == profinite.D_of(E)
    assert all(d % r for r in free for d in D)
    # pinning tags, each C_k private to f_k and 2 f_k, processed pairs separated
    assert profinite.check(E, classes, pairs, des, free) == []
    processed = pairs[1:(N - 1) // 2 + 1]
    skipped = [pr for pr in processed if set(pr) & set(free)]
    if pick == 'large_free':
        assert all(r > 2 * E[n] for n, r in enumerate(free, start=1))
        assert skipped == []  # so C40's own check, without `free`, applies as it is
        assert profinite.check(E, classes, pairs, des) == []
    else:
        assert skipped        # (S) really skips a pair with a free prime
    if N >= 31:
        # the primes of processed pairs that the mechanism of C42 does not reach
        # are exactly the free ones
        odd = {x for pr in processed for x in pr}
        assert _C42_mechanism_failures(N, E, classes, pairs, des) == sorted(odd & set(free))


def test_C69_residue_one_not_the_count():
    # |E so far| + 1 bounds the number of forbidden residues. r_1 = 17 does not
    # exceed this bound from stage m = 16 on, so counting does not show that a
    # residue is left; residue 1 is allowed at every stage all the same.
    N = 41
    E, classes, pairs, des, free = _C69_build(N, lambda n: 2, 'least_free')
    assert free[0] == 17
    for m in range(2, N + 1):
        before = E[:m]  # {1, f_1, ..., f_(m-1)}
        assert (17 <= len(before) + 1) == (m >= 16)
        for r in free[:m - 1]:
            assert 1 not in {0} | {-a % r for a in before}
            assert E[m] % r == 1


def test_C69_C_n_must_avoid_free_primes():
    # C40's step 1 does not keep C_2 away from r_1: with the same C_1 and f_1 it
    # takes 17 = r_1 into C_2. So the exclusion has to be added.
    import profinite
    E, classes, _, _, free = _C69_build(3, lambda n: 2, 'least_free')
    E0, classes0, _, _ = profinite.build(3)
    assert (E0[1], classes0[1]) == (E[1], classes[1])
    assert free[0] == 17 and 17 in classes0[2] and 17 not in classes[2]


def test_C69_r_n_must_avoid_processed_pairs(monkeypatch):
    # Dividing no element of D(E_n) is not enough for r_n. With pair 1 = {101, 3},
    # 101 divides nothing in D(E_2), but r_2 = 101 clashes with (S) at stage 3.
    import profinite
    orig = profinite.odd_prime_pairs
    monkeypatch.setattr(profinite, 'odd_prime_pairs', lambda: chain([(101, 3)], orig()))
    E, classes, pairs, des, free = _C69_build(3, lambda n: 2, 'least_free')
    assert classes[1] == [5, 7] and E[1] == 2485 and 101 not in des | set(free)
    assert all(d % 101 for d in profinite.D_of(E[:3]))
    assert E[3] % 101 == 100
    with pytest.raises(AssertionError, match=r'^\(3, '):  # moduli not coprime at stage 3
        profinite.build_free(3, pick=lambda E, avoid:
                             101 if len(E) == 3 else profinite.least_free(E, avoid))


@pytest.mark.parametrize('pick, stages', [('least_free', None), ('large_free', range(1, 5))])
def test_C69_control_dropped_free_congruences(monkeypatch, pick, stages):
    # Control: without f_m = 1 mod r_i, some r_i divides an element of D(E_31).
    import profinite
    monkeypatch.setattr(profinite, 'free_conditions', lambda free: [])
    E, classes, pairs, des, free = _C69_build(31, lambda n: 2, pick, stages)
    D = profinite.D_of(E)
    hit = [r for r in free if any(d % r == 0 for d in D)]
    assert hit
    failures = profinite.check(E, classes, pairs, des, free)
    assert [b[1] for b in failures if b[0] == 'free'] == hit
    if pick == 'large_free':
        assert hit == [157]  # only r_1 is small enough for an accidental divisor


def test_C69_control_residue_minus_one(monkeypatch):
    # Control: residue -1 in place of 1 puts r_i into f_(i+1) + 1.
    import profinite
    monkeypatch.setattr(profinite, 'free_conditions', lambda free: [(r, -1) for r in free])
    E, classes, pairs, des, free = _C69_build(15, lambda n: 2, 'least_free')
    assert all((E[i + 1] + 1) % r == 0 for i, r in enumerate(free[:-1], start=1))
    failures = profinite.check(E, classes, pairs, des, free)
    assert {b[1] for b in failures if b[0] == 'free'} >= set(free[:-1])


# --- C70: eventual reach of the powers of 2; C72, C73: how fast reach grows (Appendix D) ---

def test_C70_even_order_share_and_classes_mod_8():
    # Sanity check for the density 17/24 (LITERATURE; Hasse via Moree and Pappalardi), not a proof.
    # p = 3, 5 mod 8: 2 is a non-residue, so ord_p(2) is even; p = 7 mod 8: odd. The class p = 5 mod 8
    # (2^2 || p - 1) alone has density 1/4, where Lagarias 1985, Lemma 2.1(2), gives 3/16 and so 2/3 in all.
    from collections import Counter
    ps = list(primerange(3, 10 ** 5))
    cnt = Counter((p % 8, n_order(2, p) % 2) for p in ps)
    assert cnt[(3, 1)] == cnt[(5, 1)] == cnt[(7, 0)] == 0
    assert cnt == {(3, 0): 2409, (5, 0): 2399, (7, 1): 2399, (1, 0): 1986, (1, 1): 398}
    reach_share = (1 + sum(n for (r, o), n in cnt.items() if o == 0)) / (1 + len(ps))   # 2 is in reach
    assert abs(reach_share - 17 / 24) < 0.001 and abs(reach_share - 2 / 3) > 0.04


# --- C72, C73: how fast reach grows for the powers of 2 and the Fibonacci numbers (Appendix D) ---

def _reach_run():
    import json
    import reach
    with open(reach.RESULTS) as fh:
        stored = json.load(fh)
    fresh = reach.run()
    for k in fresh:
        assert fresh[k] == stored[k], k   # the stored results are reproduced exactly
    assert stored['parameters']['KMAX'] == 60 and stored['parameters']['NMAX'] == 60
    assert stored['parameters']['PIN_K'] == 60 and stored['parameters']['PIN_N'] == 60
    # written from a committed script on a clean tree
    assert stored['dirty'] is False and len(stored['commit']) == 40 and int(stored['commit'], 16) >= 0
    return fresh


def test_C72_reach_bounds_on_truncations():
    # Sanity checks for the C72 bounds on E_K = {1, 2, ..., 2^K}, K <= 60, and E_n = {F_2, ..., F_n},
    # n <= 60 (drafts/2026-12-29-Q5-reach.md). Not evidence for the proofs, which are in the note (Appendix D).
    d = _reach_run()
    p, f = d['powers of 2'], d['Fibonacci']
    assert [r['K'] for r in p] == list(range(1, 61)) and [r['n'] for r in f] == list(range(2, 61))
    assert all(d['powers of 2 checks'].values()), d['powers of 2 checks']
    assert all(d['Fibonacci checks'].values()), d['Fibonacci checks']
    # (1) P(E_K) = {2} u {p : ord_p(2) = 2c, c <= K}; (2) K <= r2(K) <= 1 + sum log(2^m+1)/log(2m+1)
    for r in p:
        assert r['reach = {2} u {ord_p(2) = 2c, c <= K}']
        assert r['lower'] <= r['r2'] <= r['upper'], r['K']
        assert r['lower'] == (r['K'] if r['K'] >= 3 else r['K'] + 1)
        assert (r['c_K'] == 0) == (r['K'] == 3)                      # Bang-Zsigmondy on the range
        assert (2 * r['K'] + 1) ** r['c_K'] <= 2 ** r['K'] + 1        # primes of order 2K are >= 2K + 1
    # (3) n - 4 <= r_F(n), and 2n - 5 - floor(n/2) with the Lucas factors (n >= 12); (4) the size bound
    for r in f:
        if r['n'] >= 12:
            assert r['lower'] == r['n'] - 4 <= r['lower with Lucas factors'] <= r['structured'] <= r['r_F']
            assert r['from E alone'] >= r['n'] - 4                    # the n - 4 come from E_n itself
        assert r['r_F'] <= r['upper |D| W(2F_n)'], r['n']
    # the bounds are where the draft says they are at K = n = 60
    assert (p[-1]['lower'], p[-1]['r2'], round(p[-1]['upper'])) == (60, 99, 301)
    assert (f[-1]['lower'], f[-1]['lower with Lucas factors'], f[-1]['r_F'], f[-1]['upper |D| W(2F_n)']) == \
        (56, 85, 906, 18854)


def test_C73_reach_rate_evidence():
    # The computed values behind C73 (EVIDENCE for the rate; truncations only).
    d = _reach_run()
    p = {r['K']: r for r in d['powers of 2']}
    f = {r['n']: r for r in d['Fibonacci']}
    # (reach, rho) from Lemma 5 agrees with pinned.pinned_primes, which does not use Lemma 5, on every
    # truncation, the non-singleton cases (K >= 14, n = 20, n >= 23) included
    assert d['pinned_primes agrees with (reach, rho) from Lemma 5']
    assert len(d['pinned_primes cross-check [|P|, pinned]']) == 60 + 58
    # powers of 2: r2(K) = K for 3 <= K <= 13; r2/(K log K) between 0.359 and 0.408 for 20 <= K <= 60
    assert all(p[K]['r2'] == K for K in range(3, 14)) and p[14]['r2'] == 15
    assert all(0.359 < p[K]['r2 / (K log K)'] < 0.408 for K in range(20, 61))
    assert [p[K]['r2'] for K in (20, 30, 40, 50, 60)] == [22, 39, 58, 78, 99]
    # rho2 < r2 from K = 14 on; the frontier pair {29, 113} at K = 14
    assert all(p[K]['rho2'] == p[K]['r2'] for K in range(1, 14))
    assert all(p[K]['rho2'] < p[K]['r2'] for K in range(14, 61))
    assert p[14]['non-singleton classes'] == [[29, 113]]
    assert [p[K]['rho2'] for K in (20, 30, 40, 50, 60)] == [18, 22, 25, 28, 29]
    assert all(r['classes = LTE prediction'] for r in p.values())
    # Fibonacci: most of reach comes only from sums F_i + F_j with |i - j| odd >= 5, both indices >= 3
    assert [f[n]['r_F'] for n in (20, 30, 40, 50, 60)] == [58, 155, 317, 574, 906]
    assert (f[60]['from E alone'], f[60]['structured'], f[60]['only from generic sums']) == (71, 122, 784)
    assert all(f[n]['only from generic sums'] > f[n]['structured'] for n in range(25, 61))
    # r_F/(n^2 log n) between 0.0475 (n = 22) and 0.0615 (n = 60) on 22 <= n <= 60, not monotone
    ratio = [f[n]['r_F / (n^2 log n)'] for n in range(22, 61)]
    assert min(ratio) == f[22]['r_F / (n^2 log n)'] == 0.0475 and max(ratio) == f[60]['r_F / (n^2 log n)'] == 0.0615
    assert f[24]['r_F / (n^2 log n)'] > f[25]['r_F / (n^2 log n)']
    # rho = r exactly for K <= 13 and for n <= 19, n = 21, 22 (the computed range)
    assert [K for K in p if p[K]['rho2'] == p[K]['r2']] == list(range(1, 14))
    assert [n for n in f if f[n]['rho_F'] == f[n]['r_F']] == list(range(2, 20)) + [21, 22]
    # Appendix D.3, four such primes for the Fibonacci numbers up to 10^5: F_25 = 75025 <= 10^5 < F_26
    assert f[25]['F_n'] <= 10 ** 5 < f[26]['F_n'] and f[25]['primes in non-singleton classes'] == 4
    assert [f[n]['rho_F'] for n in (20, 30, 40, 50, 60)] == [56, 145, 269, 419, 609]
    # same N: F_60 ~ 1.5e12 lies between 2^40 and 2^41
    assert 2 ** 40 <= f[60]['F_n'] < 2 ** 41
    assert (p[40]['r2'], p[40]['rho2'], f[60]['r_F'], f[60]['rho_F']) == (58, 25, 906, 609)


def test_C74_reach_values_quoted_in_note():
    # The exact values on the truncations E_K = {1, 2, ..., 2^K} and E_n = {F_2, ..., F_n}, K, n <= 60, that the
    # note states as facts (Appendix D.3). COMPUTED: finite statements, split from C73 at integration.
    from math import log
    d = _reach_run()
    p = {r['K']: r for r in d['powers of 2']}
    f = {r['n']: r for r in d['Fibonacci']}
    assert sorted(p) == list(range(1, 61)) and sorted(f) == list(range(2, 61))
    # Appendix D.3: 29 of the 99 primes in reach fixed at N = 2^60
    assert (p[60]['r2'], p[60]['rho2']) == (99, 29)
    # 784 of the 906 primes in reach at n = 60 divide only generic sums; 609 fixed at N = F_60
    assert (f[60]['r_F'], f[60]['only from generic sums'], f[60]['rho_F']) == (906, 784, 609)
    # the same N ~ 1.5 * 10^12: F_60 lies between 2^40 and 2^41, where the powers of 2 reach 58 primes and fix 25
    assert 1.5e12 < f[60]['F_n'] < 1.56e12 and 2 ** 40 <= f[60]['F_n'] < 2 ** 41
    assert (p[40]['r2'], p[40]['rho2']) == (58, 25)
    # r2(K)/(K log K) between 0.359 and 0.408 for 20 <= K <= 60, computed here from r2, not from the rounded ratios
    ratio = {K: p[K]['r2'] / (K * log(K)) for K in range(20, 61)}
    assert 0.359 < min(ratio.values()) and max(ratio.values()) < 0.408
    # Appendix D.3: within the range, rho < r exactly for K >= 14, and for n = 20 and n >= 23
    assert [K for K in p if p[K]['rho2'] < p[K]['r2']] == list(range(14, 61))
    assert [n for n in f if f[n]['rho_F'] < f[n]['r_F']] == [20] + list(range(23, 61))
    # the frontier in Appendix D.3: {29, 113} from 2^14 + 1 = 5 * 29 * 113 at K = 14; four primes at 10^5 (F_25 <= 10^5 < F_26)
    assert 2 ** 14 + 1 == 5 * 29 * 113 and p[14]['non-singleton classes'] == [[29, 113]]
    assert f[25]['F_n'] <= 10 ** 5 < f[26]['F_n'] and f[25]['primes in non-singleton classes'] == 4
    # the upper bound of C72(2) at K = 60, quoted in Appendix D.3 as "about 301"
    assert round(p[60]['upper']) == 301 and p[60]['lower'] == 60
    # Appendix D.3: pinned.pinned_primes, which does not use Lemma 5, gives the same (reach, fixed primes) on all
    # 118 truncations with K >= 1 and n >= 3
    pc = d['pinned_primes cross-check [|P|, pinned]']
    assert sorted(pc) == sorted([f'2^{K}' for K in range(1, 61)] + [f'F_{n}' for n in range(3, 61)])
    assert all(pc[f'2^{K}'] == [p[K]['r2'], p[K]['rho2']] for K in range(1, 61))
    assert all(pc[f'F_{n}'] == [f[n]['r_F'], f[n]['rho_F']] for n in range(3, 61))


# --- C43, C44: sets that are not pinned (Research question 2 / Lemma 5) -------

# E: (|H_E|, type, |image of H_E in Sym(E)|, nontrivial orbits on P(E),
#     nontrivial profile classes, H_E Young)
C43_TABLE = {
    (3, 5): (2, 'Z/2', 2, [[3, 5]], [], True),
    (5, 6, 7): (2, 'Z/2', 2, [[5, 7], [11, 13]], [], False),
    (21, 55): (8, 'D4', 2, [[3, 5, 7, 11]], [[3, 7], [5, 11]], False),
    (3, 7, 19): (6, 'S3', 6, [[3, 7, 19], [5, 11, 13]], [], False),
    (99, 147, 847): (3, 'Z/3', 3, [[3, 7, 11], [41, 43, 71]], [], False),
    (147, 207, 2527, 10051): (4, 'Z/4', 4, [[3, 7, 19, 23], [59, 191, 223, 331], [1367, 5099]], [], False),
    (101, 269, 953, 1021): (3, 'Z/3', 3, [[5, 17, 47], [7, 11, 43], [13, 31, 37], [101, 269, 953]], [], False),
    (13, 31, 61, 103): (8, 'D4', 8, [[11, 23, 29, 41], [13, 31, 61, 103], [37, 67]], [], False),
    (293, 1433, 1481, 2053, 2081): (6, 'Z/6', 3, [[7, 13, 31], [17, 23], [19, 53, 83], [47, 137, 251],
                                                  [863, 887, 1187], [1433, 1481, 2081]], [[17, 23]], False),
    (1, 6, 10): (2, 'Z/2', 2, [[3, 5], [7, 11]], [], False),
    (2, 3, 11): (2, 'Z/2', 2, [[3, 11], [5, 13]], [], False),
    (13, 17): (4, '(Z/2)^2', 2, [[3, 5], [13, 17]], [[3, 5]], True),
    (26, 34): (4, '(Z/2)^2', 2, [[3, 5], [13, 17]], [[3, 5]], True),
    (33, 35): (8, 'D4', 2, [[3, 5, 7, 11]], [[3, 11], [5, 7]], False),
    (29, 33, 41): (8, '(Z/2)^3', 2, [[3, 11], [5, 7], [29, 41], [31, 37]], [[3, 11], [5, 7]], False),
    (6, 14, 38): (6, 'S3', 6, [[3, 7, 19], [5, 11, 13]], [], False),
    (3, 11, 23, 71): (24, 'S4', 24, [[3, 11, 23, 71], [7, 13, 17, 37, 41, 47]], [], False),
    (17, 29, 48): (8, 'D4', 2, [[5, 7, 11, 13], [17, 29]], [[5, 13], [7, 11]], False),
    (9, 15, 25): (2, 'Z/2', 2, [[3, 5]], [], True),
}
# E: (nontrivial orbits of H_E on E, moved primes dividing no element of E), as in the
# draft's columns "image in Sym(E)" and "moved outside E"
C43_ON_E = {
    (3, 5): ([[3, 5]], []),
    (5, 6, 7): ([[5, 7]], [11, 13]),
    (21, 55): ([[21, 55]], []),
    (3, 7, 19): ([[3, 7, 19]], [5, 11, 13]),
    (99, 147, 847): ([[99, 147, 847]], [41, 43, 71]),
    (147, 207, 2527, 10051): ([[147, 207, 2527, 10051]], [59, 191, 223, 331, 1367, 5099]),
    (101, 269, 953, 1021): ([[101, 269, 953]], [5, 7, 11, 13, 17, 31, 37, 43, 47]),
    (13, 31, 61, 103): ([[13, 31, 61, 103]], [11, 23, 29, 37, 41, 67]),
    (293, 1433, 1481, 2053, 2081): ([[1433, 1481, 2081]],
                                    [7, 13, 17, 19, 23, 31, 47, 53, 83, 137, 251, 863, 887, 1187]),
    (1, 6, 10): ([[6, 10]], [7, 11]),
    (2, 3, 11): ([[3, 11]], [5, 13]),
    (13, 17): ([[13, 17]], [3, 5]),
    (26, 34): ([[26, 34]], [3, 5]),
    (33, 35): ([[33, 35]], []),
    (29, 33, 41): ([[29, 41]], [5, 7, 31, 37]),
    (6, 14, 38): ([[6, 14, 38]], [5, 11, 13]),
    (3, 11, 23, 71): ([[3, 11, 23, 71]], [7, 13, 17, 37, 41, 47]),
    (17, 29, 48): ([[17, 29]], [5, 7, 11, 13]),
    (9, 15, 25): ([[9, 25]], []),
}
C43_SLOW_BRUTE = {(293, 1433, 1481, 2053, 2081)}   # brute.py takes ~4 min here (as in C33)


def _C43_check(E, with_brute):
    import nonpinned
    f = nonpinned.features(E)
    n, typ, img, orb, prof, young = C43_TABLE[E]
    nt = lambda part: [c for c in part if len(c) > 1]
    assert not f['pinned'], E
    assert (f['order'], f['type'], f['image_on_E_order']) == (n, typ, img), E
    assert nt(f['orbits']) == orb and nt(f['profile_classes']) == prof, E
    assert f['young'] == young, E
    assert (nt(f['E_orbits']), f['moved_outside_E']) == C43_ON_E[E], E
    # class comparison: profile classes strictly refine the orbits; refinement classes equal them
    assert f['profile_refines_orbits'] and not f['profile_eq_orbits'], E
    assert f['refinement_eq_orbits'], E
    # kernel of the action on E is prod Sym(profile class), as a set: the elements of H_E
    # fixing E are exactly the profile-preserving ones, and there are prod |C|! of them
    cls_of = {p: i for i, c in enumerate(f['profile_classes']) for p in c}
    fixes_E = [g for g in f['G'] if all(nonpinned.phi_on(a, g) == a for a in E)]
    keeps_profiles = [g for g in f['G'] if all(cls_of[g[p]] == cls_of[p] for p in f['P'])]
    assert fixes_E == keeps_profiles, E
    assert len(fixes_E) == f['kernel_order'] == f['prod_profile_factorials'], E
    if with_brute:
        Pb, B = brute.H(set(E))
        key = lambda g: tuple(g[p] for p in f['P'])
        assert Pb == f['P'] and sorted(map(key, B)) == sorted(map(key, f['G'])), E


@pytest.mark.parametrize('E', [E for E in C43_TABLE if E not in C43_SLOW_BRUTE])
def test_C43_non_pinned_examples(E):
    _C43_check(E, with_brute=True)


@pytest.mark.parametrize('E', sorted(C43_SLOW_BRUTE))
def test_C43_non_pinned_examples_without_brute(E):
    _C43_check(E, with_brute=False)


@pytest.mark.slow  # brute-force cross-check takes ~4 min
@pytest.mark.parametrize('E', sorted(C43_SLOW_BRUTE))
def test_C43_non_pinned_examples_brute_slow(E):
    _C43_check(E, with_brute=True)


def test_C44_exhaustive_small_sets():
    # every 2- and 3-subset of [1, 60] and of the odd primes below 100 (~8 s)
    import nonpinned
    stats, _, exceptions = nonpinned.tally(nonpinned.exhaustive_small())
    assert dict(exceptions) == {}
    assert stats['total'] == 37610 and stats['pinned'] == 35020 and stats['not pinned'] == 2590
    assert stats['pinned: profile = orbits True'] == stats['pinned: refinement = orbits True'] == 35020
    for k in ('profile_refines_orbits True', 'profile_eq_orbits False',
              'refinement_eq_orbits True', 'kernel = prod |C|! True'):
        assert stats[k] == 2590, k
    assert stats['young True / Ya&Yb&Yc True'] == 354
    assert stats['young False / Ya&Yb&Yc False'] == 2236
    # Young sets by type and size: 260 Z/2 and 90 (Z/2)^2 with |E| = 2, 4 Z/2 with |E| = 3
    young = {k: v for k, v in stats.items() if k.startswith('young: ')}
    assert young == {'young: Z/2, |E| = 2': 260, 'young: (Z/2)^2, |E| = 2': 90,
                     'young: Z/2, |E| = 3': 4}


@pytest.mark.slow  # ~4.5 min: the full seeded sample of results/nonpinned.json
def test_C44_seeded_sample_and_graph_probe():
    import nonpinned
    stats, _, exceptions = nonpinned.tally(nonpinned.candidates())
    assert dict(exceptions) == {}
    assert stats['total'] == 68579 and stats['not pinned'] == 2920
    assert stats['pinned: refinement = orbits True'] == stats['pinned'] == 65659
    for k in ('profile_refines_orbits True', 'profile_eq_orbits False',
              'refinement_eq_orbits True', 'kernel = prod |C|! True'):
        assert stats[k] == 2920, k
    assert stats['young True / Ya&Yb&Yc True'] == 354
    assert stats['young False / Ya&Yb&Yc False'] == 2566
    # every Young set here has |E| <= 3: the 330 sets with |E| in {4, 5} that are not pinned
    # fail both sides of C47 (which C78 refutes, on pairs outside this sample)
    assert sum(v for k, v in stats.items() if k.startswith('young: ')) == 354
    assert not any(k.startswith('young: ') and int(k[-1]) >= 4 for k in stats)
    big = {k: v for k, v in stats.items() if k.startswith('|E| >= 4')}
    assert sum(big.values()) == 330 and not any('young True' in k for k in big)
    probe = [nonpinned.features(E) for _, E in nonpinned.graph_sets()]
    assert len(probe) == 32 and all(f['refinement_eq_orbits'] for f in probe)


# --- C48-C55, C75-C77: when is E pinned? (drafts/2026-12-14-pinning.md) ----------------

def _note_example_truncations():
    import profinite
    def fib(N):
        a, b, s = 1, 2, {1}
        while b <= N:
            s.add(b); a, b = b, a + b
        return sorted(s)
    def luc(N):
        a, b, s = 2, 1, {2, 1}
        while a + b <= N:
            a, b = b, a + b; s.add(b)
        return sorted(s)
    return {
        'powers of 2': ([2 ** k for k in range(14)], 'S1'),
        'Fibonacci': (fib(10 ** 4), 'S4'),
        'Lucas': (luc(10 ** 4), 'S4'),
        'even perfect': ([2 ** (p - 1) * (2 ** p - 1) for p in (2, 3, 5, 7, 13, 17, 19)], 'S1'),
        'C40 f_n': (profinite.build(5)[0], 'S3'),
        'primes': (list(primerange(2, 1001)), None),
        'odd primes': (list(primerange(3, 1001)), None),
        'squares': ([k * k for k in range(1, 101)], None),
    }


@pytest.mark.parametrize('name', sorted(_note_example_truncations()))
def test_C48_note_pinning_steps_and_S6(name):
    # the note's pinning step for each example is an instance of S1, S3 or S4;
    # S6 (which contains them) and C46d certify every truncation; all are pinned
    import pinning
    E, step = _note_example_truncations()[name]
    c = pinning.Ctx(E)
    assert pinning.is_pinned(c)
    if step:
        assert pinning.CONDITIONS[step](c)
    assert pinning.S6(c) and pinning.C46d(c) and pinning.K3(c)


def _C49_one_colour(E):
    # the context of E with every element of D given the same colour, so that
    # find_moving gets no help from refinement
    import pinning
    c = pinning.Ctx(E)
    c._col = {('n', d): 0 for d in c.D}
    assert set(c.col.values()) == {0}         # the replacement is what find_moving will read
    return c


def test_C49_is_pinned_agrees_with_brute():
    # the exact decision (search over permutations of E) against brute.py, which uses no
    # refinement. is_pinned returns before searching on each of the 77 pinned sets, because
    # refinement separates them; so the search is also run with one colour for all of D
    import pinning
    rng = random.Random(2026121404)
    seen = Counter()
    for _ in range(80):
        E = tuple(sorted(rng.sample(range(1, 70), rng.randint(1, 4))))
        P, G = brute.H(set(E))
        want = all(prod(g[p] ** e for p, e in factorint(a).items()) == a for g in G for a in E)
        assert pinning.is_pinned(E) == want, E
        assert (pinning.find_moving(_C49_one_colour(E)) is None) == want, E
        seen[want] += 1
    assert seen == {True: 77, False: 3}


# The pinned sets that fail S8 (rows C77 and C50): all 32 of the fitting set, and all 25 of the
# seeded sample of C44 beyond the fitting set. On every other pinned set of the samples in row
# C50, S6 or S8 holds, which proves that refinement separates it (C56)
C77_FITTING = [
    (2, 37, 53), (8, 43, 47), (11, 31, 59), (11, 59, 67), (11, 59, 79), (13, 53, 97), (17, 53, 97),
    (17, 67, 73), (19, 29, 61), (19, 59, 71), (22, 43, 47), (23, 43, 47), (23, 43, 67), (23, 47, 67),
    (23, 47, 79), (26, 31, 59), (29, 34, 41), (29, 41, 61), (29, 41, 97), (31, 56, 59), (31, 59, 71),
    (31, 59, 79), (31, 71, 79), (32, 37, 53), (41, 61, 89), (43, 47, 67), (43, 71, 83), (47, 67, 83),
    (59, 67, 73), (59, 71, 79), (61, 71, 79), (67, 73, 83)]
C77_SAMPLE = [
    (3, 7, 37, 71, 101), (5, 12, 47, 54), (5, 17, 41, 53), (5, 41, 73, 181, 193), (6, 28, 30, 52),
    (7, 53, 83, 97), (8, 11, 50, 53), (9, 10, 33, 34), (10, 13, 34, 37), (10, 13, 40, 43),
    (11, 18, 23, 30), (11, 23, 71, 83), (13, 17, 53, 97), (13, 29, 67, 83), (14, 17, 50, 53),
    (14, 44, 60, 71, 79), (21, 22, 39, 40), (22, 39, 40, 57), (23, 37, 61, 97), (30, 32, 42, 44),
    (31, 53, 79, 89), (31, 59, 67, 71), (33, 46, 51, 56), (43, 53, 103, 107, 167), (61, 67, 73, 79)]


def test_C49_fitting_set_coverage():
    # all 2- and 3-subsets of [1, 60] and of the odd primes below 100 (~10 s);
    # pinning.evaluate asserts is_pinned == refine.solve unless solve was capped or ran
    # out of stack, and pinning.fit asserts that neither happened on any set
    import pinning
    f = pinning.fit()
    cov = f['coverage']
    assert (cov['sets'], cov['pinned'], cov['not pinned']) == (37610, 35020, 2590)
    want = {'S1': 11215, 'S2': 25496, 'S3': 13722, 'S4': 60, 'S5': 28678, 'S6': 33104,
            'S6_first': 33104, 'S7': 34561, 'S8': 34988, 'C46d': 35020}
    for k, n in want.items():
        assert cov[k] == {'certified': n, 'false_positives': 0}, k
    assert cov['gap: pinned, no S1-S6'] == 1916
    assert cov['gap: pinned, not S8'] == 32 and len(f['pinned, not S8']) == 32
    assert [2, 37, 53] in f['pinned, not S8']     # the example in the row and in Appendix B
    assert f['pinned, not S8'] == [list(E) for E in C77_FITTING]
    assert cov['gap: pinned, not C46d (K1 misses)'] == 0
    assert f['K3 holds'] == [37610, 37610]
    # every set that is not pinned: the witness swaps two elements of E, and at most one
    # unordered pair {a, b} from E, a = b allowed, has a + b in E (a 'sum edge')
    shapes = f['not pinned, shapes']
    assert sum(s['count'] for s in shapes) == 2590
    assert all(s['moved'] == 2 and s['sum edges inside E'] <= 1 for s in shapes)
    assert f['K2 on two-element sets (agree / total)'] == [1926, 1926]
    # C52: 'pinned iff S2' also holds on every fitting pair, so on every pair in [1, 60]
    assert f['S2 on two-element sets (agree / total)'] == [1926, 1926]


def test_C49_search_without_refinement():
    # refinement separates every pinned set of the fitting set (C46d), so is_pinned returned
    # before searching on each of them. Here every element of D gets the same colour, so the
    # search has to rule out every permutation of E itself; the signature (v_2, pat) and
    # membership in E still prune. This also carries 'no set that is not pinned satisfies
    # C46d': in test_C49_fitting_set_coverage that holds by construction, since is_pinned is
    # true at once when refinement separates E
    import pinning
    counts, mismatches = Counter(), []
    for E in pinning.exhaustive_small():
        got = pinning.find_moving(_C49_one_colour(E)) is None
        want = pinning.pinned_by_solve(E)
        assert want in (True, False), E       # solve neither capped nor out of stack
        assert pinning.C46d(pinning.Ctx(E)) == got, E
        counts[got] += 1
        if got != want:
            mismatches.append(E)
    assert mismatches == []
    assert counts == {True: 35020, False: 2590}


def test_C77_seeded_sample_of_C44():
    # the seeded sample of C44 beyond the fitting set (~8 s): every set is settled by the search of
    # is_pinned with one colour for all of D, and C46d agrees with it. S8 certifies no set that is
    # not pinned, and all but 25 of the pinned ones
    import nonpinned
    import pinning
    fitting = set(pinning.exhaustive_small())
    counts, fail = Counter(), []
    for E in nonpinned.candidates():
        if E in fitting:
            continue
        c = pinning.Ctx(E)
        pinned = pinning.find_moving(_C49_one_colour(E)) is None
        assert pinning.C46d(c) == pinned, E       # a K1 miss is named here
        s8 = pinning.S8(c)
        assert pinned or not s8, E
        if pinned and not s8:
            fail.append(E)
        counts[len(E), pinned] += 1
    assert counts == {(4, True): 22664, (4, False): 308, (5, True): 7975, (5, False): 22}
    assert counts[4, True] + counts[5, True] == 30639
    assert fail == C77_SAMPLE


def test_C77_pinned_sets_that_fail_S8():
    # the 57 sets of the two samples on which C50 is not already proved by C56 (that there are no
    # others: the test above, and test_C49_fitting_set_coverage), as rows C77 and C50, Section 5.5
    # and Appendix B describe them. brute.py, which uses no refinement, finds each of them pinned
    import nonpinned
    import pinning
    assert Counter(len(E) for E in C77_FITTING) == {3: 32} and max(map(max, C77_FITTING)) == 97
    assert Counter(len(E) for E in C77_SAMPLE) == {4: 21, 5: 4} and max(map(max, C77_SAMPLE)) == 193
    assert (10, 13, 34, 37) in C77_SAMPLE
    assert len(set(C77_FITTING + C77_SAMPLE)) == 57
    for E in C77_FITTING + C77_SAMPLE:
        c = pinning.Ctx(E)
        _, G = brute.H(set(E))
        assert all(prod(g[p] ** e for p, e in factorint(a).items()) == a for g in G for a in E), E
        assert pinning.C46d(c) and not any(pinning.CONDITIONS[f'S{i}'](c) for i in range(1, 9)), E
    # the graph sets of C44, built from graphs that refinement cannot split, are no test either
    probe = [E for _, E in nonpinned.graph_sets()]
    assert len(set(probe)) == 32
    for E in probe:
        c = pinning.Ctx(E)
        assert pinning.find_moving(_C49_one_colour(E)) is None and pinning.S8(c) and pinning.C46d(c), E


def test_C53_heldout_B():
    # held-out set B (seed 2026121402): random 4- and 5-subsets of [1, 1000]. That no set that
    # is not pinned satisfies C46d holds by construction here (is_pinned is true at once when
    # refinement separates E); test_C53_exact_answer_without_refinement carries it
    import pinning
    b = pinning.heldout_B()
    cov = b['coverage']
    assert (cov['sets'], cov['pinned'], cov['not pinned']) == (4000, 3975, 25)
    want = {'S1': 179, 'S2': 1851, 'S3': 194, 'S4': 0, 'S5': 2746, 'S6': 3936,
            'S7': 3961, 'S8': 3975, 'C46d': 3975}
    for k, n in want.items():
        assert cov[k] == {'certified': n, 'false_positives': 0}, k
    assert cov['gap: pinned, not C46d (K1 misses)'] == 0 and b['pinned, not C46d'] == []
    assert cov['gap: pinned, no S1-S6'] == 39 and cov['gap: pinned, not S8'] == 0
    assert b['solve capped'] == 0 and b['K3 holds'] == [4000, 4000]


def test_C53_sample():
    # set B is the sample that the row and Appendix B describe: 2,000 draws of 4-subsets of
    # [1, 1000], then 2,000 of 5-subsets, from one generator, and no draw repeats
    import pinning
    rng = random.Random(2026121402)
    draws = [tuple(sorted(rng.sample(range(1, 1001), k))) for k in (4, 5) for _ in range(2000)]
    B = pinning.sample_B()
    assert len(B) == len(set(draws)) == 4000 and set(B) == set(draws)


def _C53_some_symmetry_moves(E):
    # whether a symmetry of E moves an element of E: tries every permutation pi of E except
    # the identity. pi extends to a symmetry iff psi (pi on E, psi(a + b) = pi(a) + pi(b)) is
    # a well-defined injective map D -> D that carries the multiset of prime profiles to itself
    # (drafts/2026-12-14-pinning.md, Method). Uses only factorisations: no colours, no
    # exponent signature, and nothing from pinning.py or refine.py
    D = set(E) | {a + b for a in E for b in E}
    prof = {}
    for d in D:
        for p, e in brute.fac(d).items():
            prof.setdefault(p, []).append((d, e))
    base = Counter(frozenset(v) for v in prof.values())
    for image in permutations(E):
        if image == tuple(E):
            continue
        pi = dict(zip(E, image))
        psi = dict(pi)
        if any(psi.setdefault(a + b, pi[a] + pi[b]) != pi[a] + pi[b] for a in E for b in E):
            continue
        if set(psi.values()) == D and \
                Counter(frozenset((psi[d], e) for d, e in v) for v in prof.values()) == base:
            return True
    return False


def test_C53_exact_answer_without_refinement():
    # is_pinned and refine.solve both prune by refinement colours, and is_pinned also by S2's
    # key (v_2, pat). On each of the 3,975 pinned sets refinement separates E, so is_pinned
    # returned before searching. Here every set of B is settled by trying all permutations of
    # E, with neither (~10 s in all). The search of is_pinned is also run with one colour for
    # all of D, and brute.py, which does not use the criterion for permutations of E either,
    # settles the 25 sets that are not pinned and a seeded subsample of 100 pinned ones
    # (all of B would take it too long)
    import pinning
    sets = {True: [], False: []}
    for E in pinning.sample_B():
        want = not _C53_some_symmetry_moves(E)
        c = pinning.Ctx(E)
        assert pinning.is_pinned(c) == want, E
        assert (pinning.find_moving(_C49_one_colour(E)) is None) == want, E
        assert pinning.pinned_by_solve(E) is want, E    # solve neither capped nor out of stack
        assert pinning.C46d(c) == want, E
        if not want:               # no false positive (cited in rows C48 and C57)
            assert not any(cond(c) for cond in pinning.CONDITIONS.values()), E
        sets[want].append(E)
    assert Counter(len(E) for E in sets[True]) == {4: 1982, 5: 1993}
    assert Counter(len(E) for E in sets[False]) == {4: 18, 5: 7}
    for want, sample in ((False, sets[False]),
                         (True, random.Random(2026123001).sample(sets[True], 100))):
        for E in sample:
            _, G = brute.H(set(E))
            assert all(prod(g[p] ** e for p, e in factorint(a).items()) == a
                       for g in G for a in E) == want, E


def test_C52_two_element_checks():
    # K2 on held-out set C (seed 2026121403) and the structured family; S2 is not necessary
    import pinning
    c = pinning.heldout_C()
    r, s = c['random pairs'], c['structured family']
    assert r['sets'] == 4999 and r['K2 misses'] == []
    assert r['counts'] == {'pinned True, K2 True, S2 True': 4588,
                           'pinned False, K2 False, S2 False': 408,
                           'pinned True, K2 True, S2 False': 3}
    assert s['sets'] == 1008 and s['K2 misses'] == []
    assert s['counts'] == {'pinned True, K2 True, S2 False': 1008}
    assert r['K3 holds'] == 4999 and s['K3 holds'] == 1008
    assert r['solve capped or recursion'] == s['solve capped or recursion'] == 0
    assert pinning.is_pinned((45, 147)) and not pinning.S2(pinning.Ctx((45, 147)))
    # a symmetric multiset with unequal exponents at a shared prime: not pinned
    assert not pinning.K2((45, 75)) and not pinning.is_pinned((45, 75))


def test_C52_samples():
    # the pairs of held-out set C are the ones the row and Appendix B describe, and no pair
    # is counted twice, there or in the fitting set
    import pinning
    rand, fam = pinning.sample_C()
    rng = random.Random(2026121403)
    draws = [tuple(sorted(rng.sample(range(1, 10 ** 4 + 1), 2))) for _ in range(5000)]
    assert len(rand) == 4999 and set(rand) == set(draws)
    # the whole family: the bound max <= 10^5 in sample_C excludes nothing
    assert len(fam) == 1008 and set(fam) == {
        tuple(sorted((2 ** k * p * p * q, 2 ** k * p * r * r)))
        for k in (0, 1) for p, q, r in permutations(primerange(3, 30), 3)}
    assert (45, 147) in fam
    fit = [E for E in pinning.exhaustive_small() if len(E) == 2]
    assert len(fit) == 1926 and set(combinations(range(1, 61), 2)) <= set(fit)
    assert len(set(rand) | set(fam) | set(fit)) == 4999 + 1008 + 1926


def test_C52_exact_answer_without_refinement():
    # is_pinned and refine.solve both prune by refinement colours, and is_pinned also by S2's
    # key (v_2, pat). brute.py uses neither, nor K2: it settles all 7,933 pairs here (~4 s).
    # The search of is_pinned is also run with one colour for all of D
    import pinning
    rand, fam = pinning.sample_C()
    fit = [E for E in pinning.exhaustive_small() if len(E) == 2]
    counts = {}
    for name, sample in (('random', rand), ('family', fam), ('fitting', fit)):
        seen = Counter()
        for E in sample:
            _, G = brute.H(set(E))
            want = all(prod(g[p] ** e for p, e in factorint(a).items()) == a for g in G for a in E)
            c = pinning.Ctx(E)
            assert pinning.K2(E) == pinning.is_pinned(c) == want, E
            assert (pinning.find_moving(_C49_one_colour(E)) is None) == want, E
            if not want:           # no false positive (cited in row C48)
                assert not any(pinning.CONDITIONS[k](c) for k in ('S1', 'S2', 'S3', 'S4', 'S5')), E
            seen[want, pinning.S2(c)] += 1
        counts[name] = seen
    # keys: (pinned, S2)
    assert counts == {'random': {(True, True): 4588, (True, False): 3, (False, False): 408},
                      'family': {(True, False): 1008},
                      'fitting': {(True, True): 1568, (False, False): 358}}


def test_C76_refinement_separates_pinned_sets_of_size_1_and_2():
    # A sanity check, not evidence for the proof. Which pairs are pinned comes from K2 (C51,
    # proved), which uses only the two factorisations; C52 checks K2 against brute.py on the
    # second sample (~2 s in all). S5 holds on every pinned pair of both samples, so there C56
    # proves the separation too
    import pinning
    for a in range(1, 301):
        c = pinning.Ctx((a,))
        assert Counter(c.col.values())[c.col['n', a]] == 1, a
    rand, fam = pinning.sample_C()
    fit = [E for E in pinning.exhaustive_small() if len(E) == 2]
    for sample, want in ((list(combinations(range(1, 301), 2)), {True: 40336, False: 4514}),
                         (rand + fam + fit, {True: 7167, False: 766})):
        seen = Counter()
        for E in sample:
            c, pinned = pinning.Ctx(E), pinning.K2(E)
            assert pinning.C46d(c) == pinned, E
            assert pinning.S5(c) or not pinned, E
            seen[pinned] += 1
        assert seen == want
    # {3^3 * 5 * 7^2, 3^2 * 5^3 * 7} is pinned and fails all of S1-S8: here only C76 applies
    E = (6615, 7875)
    c = pinning.Ctx(E)
    _, G = brute.H(set(E))
    assert all(prod(g[p] ** e for p, e in factorint(a).items()) == a for g in G for a in E)
    assert pinning.K2(E) and pinning.C46d(c)
    assert not any(pinning.CONDITIONS[f'S{i}'](c) for i in range(1, 9))


def test_C78_young_criterion_on_pairs():
    import pinning
    # C47's criterion on the pairs that are not pinned in [1, 300] and among the random pairs of
    # C52 (~2 s). H_E from brute.py, no refinement; Young, Ya, Yb, Yc from young_pairs.py, written
    # from C47's statement; nonpinned.features, the code behind C44 and C47, must agree on each.
    # The exceptions refute C47
    import young_pairs
    want = {'all pairs in [1, 300]': (
                4514, {'young True, criterion True': 3422, 'young False, criterion False': 1080,
                       'young True, criterion False': 12},
                [[45, 75], [63, 147], [90, 150], [105, 231], [105, 285], [126, 294], [165, 255],
                 [165, 285], [175, 245], [180, 300], [195, 255], [195, 285]]),
            'random pairs of C52 (seed 2026121403)': (
                408, {'young True, criterion True': 152, 'young False, criterion False': 255,
                      'young True, criterion False': 1},
                [[4830, 9870]])}
    samples = young_pairs.samples()
    assert sorted(samples) == sorted(want)
    # no pair is counted twice, and 358 of the 4,514 lie in C44's exhaustive part, C47's fitting range
    first, second = ([E for E in samples[name] if not pinning.K2(E)] for name in want)
    assert len(set(first) | {tuple(sorted(E)) for E in second}) == 4514 + 408
    fitting = set(combinations(range(1, 61), 2)) | set(combinations(primerange(3, 100), 2))
    assert len(fitting & set(first)) == 358 and not fitting & {tuple(sorted(E)) for E in second}
    for name, (n, table, exceptions) in want.items():
        r = young_pairs.run(samples[name])
        assert (r['not pinned'], r['table']) == (n, table), name
        assert [x['E'] for x in r['exceptions']] == exceptions, name
        assert all((x['young'], x['Ya'], x['Yb'], x['Yc']) == (True, True, False, True)
                   for x in r['exceptions']), name
        assert r['nonpinned.features disagrees'] == [], name
        # on pairs Ya always holds (every subgroup of Sym(E) is Young when |E| = 2), and Yc holds
        # on every pair here, also on those with a moved prime outside E: the criterion is Yb alone
        seen = Counter()
        for E in samples[name]:
            if not pinning.K2(E):
                x = young_pairs.criterion(E)
                assert x['Ya'] and x['Yc'], E
                seen[bool(set(chain(*x['orbits'])) - {p for a in E for p in brute.fac(a)})] += 1
        assert seen[True] == {'all pairs in [1, 300]': 1332, 'random pairs of C52 (seed 2026121403)': 219}[name]
    # {45, 75} = {3^2 * 5, 3 * 5^2}: H_E = Sym({3, 5}), and both elements have two moved primes
    P, G = brute.H({45, 75})
    assert P == [2, 3, 5] and sorted(tuple(g[p] for p in P) for g in G) == [(2, 3, 5), (2, 5, 3)]
    x = young_pairs.criterion((45, 75))
    assert x['orbits'] == [[3, 5]] and x['moved primes of each moved element'] == {45: [3, 5], 75: [3, 5]}
    y = young_pairs.criterion((4830, 9870))
    assert (y['order'], y['orbits'], y['profile classes']) == (4, [[5, 7], [23, 47]], [(5, 7)])
    assert y['moved primes of each moved element'] == {4830: [5, 7, 23], 9870: [5, 7, 47]}


def test_C79_S_E_not_closed_under_composition():
    # E = {3, 11}: phi_s is additive on every pair of E, phi_s^2 is not. Only the definition of S_E
    E, s = (3, 11), {7: 5, 5: 11, 11: 7}
    s2 = {p: s[s[p]] for p in s}
    phi = lambda n, g: prod(g.get(p, p) ** e for p, e in factorint(n).items())
    failing = lambda g: [(a, b) for a, b in combinations_with_replacement(E, 2)
                         if phi(a + b, g) != phi(a, g) + phi(b, g)]
    assert set(s) == set(s.values()) and s2 == {7: 11, 11: 5, 5: 7}
    assert failing(s) == [] and (3, 11) in failing(s2)
    assert (phi(14, s2), phi(3, s2) + phi(11, s2)) == (22, 8)


def _directed_cycle(r):
    return tuple(r[i] * r[(i + 1) % len(r)] ** 2 for i in range(len(r)))


def test_C80_directed_cycles():
    # Appendix A.3 beyond C17. H_E from refine.solve and, for the sets named, from brute.py
    # (which uses no refinement) as well
    moved = lambda G: {frozenset((p, q) for p, q in g.items() if p != q) for g in G}
    named = {(3, 7, 19): ((147, 2527, 171), {1: 1, 3: 2}),
             (3, 11, 19): ((363, 3971, 171), {1: 1, 3: 2}),
             (3, 7, 11, 23): ((147, 847, 5819, 207), {1: 1, 2: 3}),
             (3, 5, 17, 31, 29, 13): ((75, 1445, 16337, 26071, 4901, 117), {1: 1, 2: 3, 3: 2})}
    for r, (E, want) in named.items():
        assert _directed_cycle(r) == E
        G = solve(E)['H']
        assert orders(G) == Counter(want), E
        assert moved(G) == moved(brute.H(set(E))[1]), E
    # the two larger kernels: E is fixed pointwise, and only these primes move
    for r, primes in (((3, 7, 11, 23), [{17, 31}, {19, 157}]),
                      ((3, 5, 17, 31, 29, 13), [{7, 37, 41}])):
        P, G = brute.H(set(_directed_cycle(r)))
        assert [set(o) for o in brute.orbits(P, G)] == primes
        assert not set(chain(*primes)) & {p for a in _directed_cycle(r) for p in factorint(a)}
    assert (847 + 207, 147 + 5819, 16337 + 4901) == (2 * 17 * 31, 2 * 19 * 157, 2 * 7 * 37 * 41)


def test_C80_five_cycles_with_the_shape():
    # every directed 5-cycle (up to rotation) on odd primes < 400 with the shape of A.3:
    # a_i + a_(i+1) = 2^e * r_(i+1) * new prime, a_i + a_(i+2) = 2^f * new prime, e and f
    # constant, the ten new primes different and none on the cycle (~1 s)
    def split(x):
        e = (x & -x).bit_length() - 1
        return (e, x >> e) if isprime(x >> e) else None
    memo = {}
    def near(a, b, c):         # (a b^2 + b c^2) / b
        if (a, b, c) not in memo:
            memo[a, b, c] = split(a * b + c * c)
        return memo[a, b, c]
    def far(a, b, c, d):       # a b^2 + c d^2
        if (a, b, c, d) not in memo:
            memo[a, b, c, d] = split(a * b * b + c * d * d)
        return memo[a, b, c, d]
    found, ps = [], list(primerange(3, 400))
    def extend_path(c):
        # prune on the sums that the partial path determines
        if len(c) >= 3 and (near(*c[-3:]) is None or near(*c[-3:])[0] != near(*c[:3])[0]):
            return
        if len(c) >= 4 and (far(*c[-4:]) is None or far(*c[-4:])[0] != far(*c[:4])[0]):
            return
        if len(c) < 5:
            for p in ps:
                if p > c[0] and p not in c:
                    extend_path(c + (p,))
            return
        w = c + c
        sums = [[near(*w[i:i + 3]) for i in range(5)], [far(*w[i:i + 4]) for i in range(5)]]
        if any(None in s or len({e for e, _ in s}) != 1 for s in sums):
            return
        new = {q for s in sums for _, q in s}
        if len(new) == 10 and not new & set(c):
            found.append(c)
    for p in ps:
        extend_path((p,))
    assert found == [(3, 67, 271, 367, 71), (5, 101, 269, 17, 89), (19, 163, 127, 151, 271)]
    for c in found:
        assert orders(solve(_directed_cycle(c))['H']) == Counter({1: 1, 5: 4}), c


def test_C81_young_criterion_does_not_imply_product():
    # the other direction of C47: Ya, Yb and Yc hold, and H_E is not a product. H_E from brute.py
    # in young_pairs.criterion, from refine.solve in nonpinned.features
    import nonpinned
    import young_pairs
    E = (143, 1867, 2555, 2671)
    x = young_pairs.criterion(E)
    assert (x['young'], x['Ya'], x['Yb'], x['Yc']) == (False, True, True, True)
    assert x['order'] == 8 and x['profile classes'] == [(3, 67), (19, 71)]
    assert x['orbits'] == [[3, 67], [5, 7], [11, 13], [19, 71], [1867, 2671]]
    assert x['moved primes of each moved element'] == {1867: [1867], 2671: [2671]}
    f = nonpinned.features(E)
    assert [f[k] for k in ('young', 'Ya', 'Yb', 'Yc')] == [False, True, True, True]


# Set A, for each rate and N: the number of the 30 truncations with H_E = 1, then the sums over
# the 30 truncations of the number of primes < 100 that are fixed, and that are in reach
# (divided by 25 * 30 = 750, these are the mean shares in row C75 and in Appendix B)
C55_WANT = {
    ('1/n^2', 10 ** 2): (29, 65, 67), ('1/n^2', 10 ** 3): (29, 65, 67),
    ('1/n^2', 10 ** 4): (29, 65, 67), ('1/n^2', 10 ** 5): (29, 65, 67),
    ('1/n', 10 ** 2): (28, 255, 259), ('1/n', 10 ** 3): (24, 402, 414),
    ('1/n', 10 ** 4): (19, 478, 498), ('1/n', 10 ** 5): (11, 563, 596),
    ('n^-0.75', 10 ** 2): (30, 456, 456), ('n^-0.75', 10 ** 3): (30, 689, 689),
    ('n^-0.75', 10 ** 4): (30, 750, 750), ('n^-0.75', 10 ** 5): (30, 750, 750),
}


def _C55_check(a, Ns):
    # the output of pinning.heldout_A for these N against row C75. heldout_A itself asserts
    # is_pinned == refine.solve, unless solve was capped or ran out of stack (both excluded
    # here), and that the primes fixed (pinned.pinned_primes) are those alone in their profile
    # class (Lemma 5)
    assert {(v['rate'], v['N']) for v in a.values()} == {k for k in C55_WANT if k[1] in Ns}
    assert len(a) == 3 * len(Ns)
    for k, v in a.items():
        cov = v['coverage']
        separated, fixed, reach = C55_WANT[v['rate'], v['N']]
        assert v['samples'] == cov['pinned'] == 30 and v['pinned share'] == 1.0, k
        assert cov['S6']['certified'] == cov['C46d']['certified'] == 30, k
        assert cov['gap: pinned, not C46d (K1 misses)'] == 0 and v['K3 holds'] == 30, k
        assert v['solve capped'] == v['solve recursion limit'] == 0, k
        assert round(v['separated share among pinned'] * 30, 6) == separated, k
        assert v['C24 measure: mean share of the 25 primes < 100 fixed'] == pytest.approx(fixed / 750), k
        assert v['mean share of the 25 primes < 100 in reach (in P(E))'] == pytest.approx(reach / 750), k


def _in_large_stack(f):
    # f() in a thread with a large stack and a raised recursion limit, as in the main block of
    # pinning.py. An assertion that fails inside a thread does not fail the test, so the result
    # or the exception is handed back to the caller
    box = {}
    def run():
        try:
            box['result'] = f()
        except BaseException as e:
            box['error'] = e
    limit, size = sys.getrecursionlimit(), threading.stack_size(1 << 29)
    try:
        sys.setrecursionlimit(200000)
        th = threading.Thread(target=run)
        th.start(); th.join()
    finally:
        sys.setrecursionlimit(limit); threading.stack_size(size)
    if 'error' in box:
        raise box['error']
    return box['result']


def test_C55_heldout_A_up_to_1e4():
    # set A (seed 2026121401), N = 10^2, 10^3, 10^4: 270 of the 360 truncations
    import pinning
    Ns = [10 ** 2, 10 ** 3, 10 ** 4]
    _C55_check(pinning.heldout_A(Ns=Ns), Ns)


def test_C55_heldout_A_at_1e5():
    # the other 90 truncations. refine.solve recurses once per prime of P(E), up to 1,193 here,
    # so at Python's default recursion limit its comparison would be skipped on some sets
    import pinning
    _C55_check(_in_large_stack(lambda: pinning.heldout_A(Ns=[10 ** 5])), [10 ** 5])


def _C55_truncations():
    # (rate, N) -> the 30 truncations of set A, as tuples
    import pinning
    return {(rate, N): [tuple(n for n in E if n <= N) for E in sample]
            for rate, sample in pinning.sample_A().items() for N in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5)}


def test_C75_sample():
    # set A is the sample that the row and Appendix B describe: one generator, the rates in
    # order, 30 sets for each, n = 1, ..., 10^5 put in with probability p_n; and how many of
    # the 360 truncations are different sets
    import pinning
    rng = random.Random(2026121401)
    rates = {'1/n^2': lambda n: 1 / n ** 2, '1/n': lambda n: 1 / n, 'n^-0.75': lambda n: n ** -0.75}
    draws = {k: [[n for n in range(1, 10 ** 5 + 1) if rng.random() < p(n)] for _ in range(30)]
             for k, p in rates.items()}
    assert pinning.sample_A() == draws and list(draws) == list(pinning.RATES)
    T = _C55_truncations()
    assert set(T) == set(C55_WANT) and all(len(v) == 30 for v in T.values())
    assert all(E[0] == 1 for v in T.values() for E in v)       # p_1 = 1 at every rate
    assert len({E for v in T.values() for E in v}) == 247
    # for 1/n^2 no set has an element above 100, so the four values of N give the same 30 sets
    assert T['1/n^2', 10 ** 2] == T['1/n^2', 10 ** 5]
    assert len(set(T['1/n^2', 10 ** 2])) == 13 and T['1/n^2', 10 ** 2].count((1,)) == 11


def test_C75_exact_answer_without_refinement():
    # Refinement separates E on every truncation, so is_pinned returned before searching, and
    # refine.solve tries images only inside the refinement classes. Here nothing uses
    # refinement (~4 s in all). Each of the 247 different truncations is pinned: S6 certifies it
    # (claim C57), and the search of is_pinned finds no symmetry that moves an element of E with
    # one colour for all of D. H_E, the primes fixed and the primes in reach are read from the
    # profiles, computed here from factorisations alone (Lemmas 4 and 5). brute.py, which uses
    # none of this, gives the same answers on the 189 different truncations with N <= 10^4
    # (at N = 10^5 it is too slow on some sets)
    import pinning
    small = set(primerange(2, 100))
    assert len(small) == 25
    T = _C55_truncations()
    upto_1e4 = {E for (_, N), v in T.items() if N <= 10 ** 4 for E in v}
    assert len(upto_1e4) == 189
    result = {}
    for E in {E for v in T.values() for E in v}:
        c = _C49_one_colour(E)
        assert pinning.S6(c) and pinning.find_moving(c) is None, E
        prof = defaultdict(set)
        for d in set(E) | {a + b for a in E for b in E}:
            for p, e in brute.fac(d).items():
                prof[p].add((d, e))
        size = Counter(map(frozenset, prof.values()))
        fixed = {p for p, v in prof.items() if size[frozenset(v)] == 1}
        if E in upto_1e4:
            P, G = brute.H(set(E))
            assert all(prod(g[p] ** e for p, e in factorint(a).items()) == a for g in G for a in E), E
            assert set(P) == set(prof) and {p for p in P if all(g[p] == p for g in G)} == fixed, E
            assert (len(G) == 1) == (len(fixed) == len(prof)), E
        result[E] = (len(fixed) == len(prof), len(small & fixed), len(small & set(prof)))
    got = {k: tuple(sum(column) for column in zip(*(result[E] for E in v))) for k, v in T.items()}
    assert got == C55_WANT
    # what the row says about the 25 primes: for 1/n, most of those not fixed are out of reach,
    # the others are in reach and not separated, and the share of the others grows with N;
    # for n^(-0.75), every prime in reach is fixed
    split = [(750 - reach, reach - fixed) for (rate, _), (_, fixed, reach) in got.items() if rate == '1/n']
    assert split == [(491, 4), (336, 12), (252, 20), (154, 33)]
    assert all(out > unseparated for out, unseparated in split)
    shares = [unseparated / (out + unseparated) for out, unseparated in split]
    assert shares == sorted(set(shares))


# --- C59, first construction: arbitrarily thin E with G_E trivial (drafts/2026-12-22-thin-rigid-sets.md).
# The note now proves C59 by the construction of C89, see test_C89_thin_set. ---

@pytest.mark.parametrize('floor, h', [
    (lambda n: 2 ** (3 * n), lambda x: 1 + (x.bit_length() - 1) // 3),
    # h(x) = 1 + floor(log2(log2 x)) for x >= 2, h(1) = 1
    (lambda n: 2 ** 2 ** n, lambda x: 1 + max(0, (x.bit_length() - 1).bit_length() - 1)),
])
def test_C59_finite_stages(floor, h):
    # Truncation only: thinness, the pinning tag (a) and the separation (b).
    import thin
    E, pairs = thin.build(10, floor)
    assert E == sorted(set(E))
    # the count jumps only at elements of E and h is nondecreasing
    assert all(i + 1 <= h(x) for i, x in enumerate(E))
    for n, (p, q) in enumerate(pairs, 1):
        assert (E[n] + 1) % 2 ** (n + 1) == 2 ** n
        assert E[n] % p == 0 and E[n] % q == 1


def test_C59_truncation_separates_processed_primes():
    # The first 10 pairs are all pairs among 3, 5, 7, 11, 13. No symmetry of the
    # truncation maps one of these primes to another: at most one of them is outside
    # P(E), and the others have distinct stable colours (refinement does not use the
    # proof). They need not be fixed: 13 is free in this truncation.
    import thin
    from refine import refine, structure
    E, pairs = thin.build(10, lambda n: 2 ** (3 * n))
    primes = {3, 5, 7, 11, 13}
    assert {frozenset(x) for x in pairs} == {frozenset(x) for x in combinations(primes, 2)}
    col = refine(*structure(E))
    reached = primes & set(col)
    assert primes - reached == {13}
    assert len({col[p] for p in reached | {2}}) == len(reached) + 1


# --- C60-C62: C46 against graph sets with controlled sums (drafts/2026-12-22-C46-controlled-sums.md) ---

C60_LABELS = {0: 811, 1: 1231, 2: 1663, 3: 277, 4: 373, 5: 601, 6: 1201, 7: 853}   # C3 on 0-2, C5 on 3-7
C60_E = [103321, 224173, 236281, 721801, 998341, 1024453, 1348693, 2047153]


def _classes(E):
    from refine import structure, refine
    from nonpinned import partition
    s = structure(E)
    col = refine(*s)
    return s, col, partition(s[4], lambda p: col[p])


def test_C60_controlled_C3_C5_refutes_C46():
    import controlled
    from nonpinned import orbits
    X = controlled.graph(5)
    assert controlled.E_of(X, C60_LABELS) == C60_E
    ok, rep = controlled.verify_shape(X, C60_LABELS)          # sympy factorisations of D
    assert ok and rep['e'] == rep['f'] == [1] and rep['new primes'] == 28, rep
    (_, _, _, D, P), col, ref = _classes(C60_E)
    tri, pent = [811, 1231, 1663], [277, 373, 601, 853, 1201]
    assert len({col[p] for p in tri + pent}) == 1              # refinement merges them
    # H_E without refinement: fastH (all permutations of the primes of E, then forced
    # extension) and brute (every prime may go to every prime of P(E))
    Pf, G = H_elements(set(C60_E))
    Pb, B = brute.H(set(C60_E))
    key = lambda g: tuple(g[p] for p in P)
    assert Pf == Pb == P and sorted(map(key, G)) == sorted(map(key, B))
    assert len(G) == 60
    orb = orbits(P, G)
    assert sorted(tri) in orb and sorted(pent) in orb
    assert ref != orb                                         # C46 fails for this finite E
    phi = lambda n, g: prod(g[q] ** e for q, e in factorint(n).items())
    assert any(phi(a, g) != a for g in G for a in C60_E)      # E is not pinned (not a C50 case)


def test_C60_search_reproduces_C3_C5_set():
    # Exhaustive within the bounds: odd vertex primes below 2000, e = f = 1, no cap hit.
    import controlled
    r = controlled.search(5, 2000)
    assert not r['cycle cap hit'] and not r['time cap hit']
    assert r['found'] == [C60_LABELS] and r['cycles'] == 7295
    assert controlled.search(5, 1000)['found'] == []


def test_C61_C3_C4_forced_coincidence_and_separation():
    import controlled
    X = controlled.graph(4)
    r = controlled.search(4, 500)
    assert len(r['found']) == 3 and r['relaxed']
    for lab in r['found']:
        ok_strict, rep = controlled.verify_shape(X, lab, relaxed=False)
        ok_relaxed, rep2 = controlled.verify_shape(X, lab, relaxed=True)
        assert ok_relaxed and not ok_strict
        # the forced coincidence: q of the opposite pairs of the square
        s = [lab[v] for v in (3, 4, 5, 6)]
        forced = {factorint((s[0] + s[2]) // 2).popitem()[0], factorint((s[1] + s[3]) // 2).popitem()[0]}
        assert set(rep2['shared new primes']) == forced
        E = controlled.E_of(X, lab)
        _, col, ref = _classes(E)
        Pf, G = H_elements(set(E))
        from nonpinned import orbits
        assert len(G) == 48 and ref == orbits(Pf, G)
        assert col[lab[0]] != col[lab[3]]                     # triangle and square separated


def test_C62_stable_colouring_of_controlled_sets():
    # Instances only: the stable colouring has the 8 classes of the uniform partition,
    # and |H_E| = |Aut(X)| (C3+C5: 60, C3+C3: 72).
    import controlled
    from collections import defaultdict
    from refine import structure, refine
    cases = [(5, C60_LABELS, 60)] + [(3, lab, 72) for lab in controlled.search(3, 500)['found']]
    assert len(cases) == 4
    for k, lab, aut in cases:
        X = controlled.graph(k)
        E = controlled.E_of(X, lab)
        _, Es, _, D, _ = structure(E)
        col = refine(*structure(E), full=True)
        V = set(lab.values())
        adj_sums = [d for d in D if d not in Es and d // 2 not in Es and len(factorint(d)) == 3]
        Q = {q for d in adj_sums for q in factorint(d) if q != 2 and q not in V}
        cls = defaultdict(set)
        for x, c in col.items():
            kind = ('p', x[1] == 2, x[1] in V, x[1] in Q) if x[0] == 'p' else ('n', x[1] in E, x[1] // 2 in E, x[1] % 2, len(factorint(x[1])))
            cls[c].add(kind)
        assert all(len(v) == 1 for v in cls.values())                 # classes refine the kinds
        kinds = [next(iter(v)) for v in cls.values()]
        assert len(kinds) == len(set(kinds)) == 8                     # one class per kind
        assert len(H_elements(set(E))[1]) == aut


# --- C54: refinement isolates the prime 2 (drafts/2026-12-25-C54-two-isolated.md) ---

def _C54_sets():
    """Edge cases, small exhaustive sets, fixed-seed random sets (also scaled and with
    planted multiples, so that m > 0 and s > 0 occur), and the C60 set last."""
    yield from [(1,), (2,), (3,), (6,), (1, 5), (2, 10), (6, 30), (6, 12, 18), (30, 42, 66), (1, 2, 3)]
    for r in range(1, 11):
        yield from combinations(range(1, 11), r)
    for r in (1, 2):
        yield from combinations(range(1, 61), r)
    rng = random.Random(20261225)
    for _ in range(300):
        E = rng.sample(range(1, 10 ** rng.randint(2, 4)), rng.randint(3, 12))
        q, m = rng.choice([3, 5, 7]), rng.randint(0, 2)
        planted = [2 * q * rng.randint(1, 50) for _ in range(rng.randint(0, 3))]
        yield tuple(sorted({(2 * q) ** m * a for a in E + planted}))
    yield tuple(C60_E)


def test_C54_two_isolated():
    from refine import structure, refine
    def val(p, x):
        v = 0
        while x % p == 0:
            x //= p; v += 1
        return v
    seen = Counter()
    for E in _C54_sets():
        # A_p(k), U_p(k) for k >= 1, from E alone
        pairs = [a + b for a, b in combinations_with_replacement(E, 2)]
        K = range(1, (2 * max(E)).bit_length() + 1)
        P = sorted({p for d in {*E, *pairs} for p in factorint(d)})
        assert P[0] == 2
        A, U = {}, {}
        for p in P:
            va, vu = [val(p, a) for a in E], [val(p, c) for c in pairs]
            A[p] = tuple(sum(v >= k for v in va) for k in K)
            U[p] = tuple(sum(v >= k for v in vu) for k in K)
        for q in P[1:]:
            assert (A[2], U[2]) != (A[q], U[q]), (E, q)
            if A[2] != A[q]:
                continue
            # steps 2-4 at k = m + 1
            m, n = min(val(2, a) for a in E), len(E)
            assert m == min(val(q, a) for a in E)
            s = A[2][m]                                   # index m is k = m + 1
            t = n - s
            assert t >= 1 and s == A[q][m]
            assert 2 * U[2][m] == s * s + t * t + n, (E, q)
            assert 4 * U[q][m] <= 2 * s * s + t * t + 2 * s, (E, q)
            seen['m > 0' if m else 'm = 0', 's > 0' if s else 's = 0'] += 1
            seen['bound attained'] += 4 * U[q][m] == 2 * s * s + t * t + 2 * s
        # the code: 2 is alone, and (step 1) primes of one colour have equal A and U
        st = structure(E)
        assert st[4] == P
        col = refine(*st, full=True)
        assert [x for x, c in col.items() if c == col['p', 2]] == [('p', 2)], E
        classes = defaultdict(set)
        for p in P:
            classes[col['p', p]].add((A[p], U[p]))
        assert all(len(v) == 1 for v in classes.values()), E
        seen['sets'] += 1
        seen['sets with a merged class'] += len(classes) < len(P)
    print(dict(seen))
    # the case A_2 = A_q, where the proof does its work, is reached in all four regimes
    assert all(seen[m, s] for m in ('m = 0', 'm > 0') for s in ('s = 0', 's > 0'))
    assert seen['bound attained'] and seen['sets with a merged class']
    # C60 (the last set): two orbits in one class, so step 1 must give them equal A and U
    assert E == tuple(C60_E) and len({(A[p], U[p]) for p in C60_LABELS.values()}) == 1


# --- C57: marked elements and primes are fixed (drafts/2026-12-25-C57-local-closure.md) ---

def _C57_sets():
    """Small hand-picked sets, then fixed-seed random ones, small enough for brute.H."""
    yield from [(1,), (2,), (3,), (6,), (3, 5), (21, 55), (45, 75), (45, 147), (5, 6, 7),
                (3, 7, 19), (9, 15, 25), (1, 5, 13), (2, 37, 53)]
    # rule R3 marks more here than R1 and R2 do; the random sets below never need it
    yield from [(1, 32, 33, 145), (1, 32, 33, 145, 334, 2734),     # (i)  33 = 1 + 32
                (1, 29, 30, 41), (1, 29, 30, 41, 73, 613)]         # (ii) 29 + 1 = 30
    # 21 = 8 + 13 and 831 = 8 + 823 with only 8 fixed: R3 must not mark 21 or 831
    yield (8, 13, 21, 823, 831)
    rng = random.Random(2026122557)
    primes = list(primerange(3, 100))
    for _ in range(1500):
        yield tuple(sorted(rng.sample(range(1, 61), rng.choice([2, 3]))))
        yield tuple(sorted(rng.sample(primes, rng.choice([2, 3]))))
    for _ in range(300):
        yield tuple(sorted(rng.sample(range(1, 121), rng.choice([4, 5]))))


def test_C57_marked_are_fixed():
    # The invariant of the proof, whether or not E passes: every marked prime and every
    # marked element is fixed by all of H_E. H_E is from brute.py, which uses neither
    # refinement nor pinning.py. H_E is enough: G_E = H_E x Sym(P - P(E)) (Lemma 4), and
    # the second factor fixes P(E), so D, pointwise.
    import pinning
    seen = Counter()
    for E in sorted(set(_C57_sets())):
        P, G = brute.H(E)
        fixed_p = {p for p in P if all(g[p] == p for g in G)}
        fixed_e = {a for a in E if all(prod(g[p] ** e for p, e in factorint(a).items()) == a for g in G)}
        pinned = fixed_e == set(E)
        c = pinning.Ctx(E)
        start = {a for a in E if a & (a - 1) == 0}
        passes = {}
        for name, kw in [('S6', {}), ('S7', {'all_sums': True}), ('S8', {'all_sums': True, 'rich': True})]:
            passes[name], Fe, Fp = pinning.S6(c, trace=True, **kw)
            assert Fp <= fixed_p, (E, name, Fp - fixed_p)
            assert Fe <= fixed_e, (E, name, Fe - fixed_e)
            assert passes[name] == (Fe == set(E)) == pinning.CONDITIONS[name](c), (E, name)
            without_R3 = pinning.S6(c, trace=True, chain=False, **kw)[1:]
            seen['R3 matters', 'pinned' if pinned else 'not pinned', name] += without_R3 != (Fe, Fp)
            seen['not pinned, marks beyond the start', name] += not pinned and (Fp != {2} or Fe != start)
        assert pinned or not any(passes.values()), E
        assert pinning.is_pinned(c) == pinned, E      # C49: the exact decision against brute.py
        seen['sets'] += 1
        seen['not pinned'] += not pinned
        seen['S6'] += passes['S6']
        seen['S7, not S6'] += passes['S7'] and not passes['S6']
        seen['S8, not S7'] += passes['S8'] and not passes['S7']
        seen['pinned, not S8'] += pinned and not passes['S8']
    print(dict(seen))
    assert seen['sets'] == 2528                   # quoted in rows C50 and C57
    for kind in ('not pinned', 'S6', 'S7, not S6', 'S8, not S7', 'pinned, not S8'):
        assert seen[kind], kind
    assert all(seen['not pinned, marks beyond the start', k] for k in ('S6', 'S7', 'S8'))
    assert all(seen['R3 matters', v, k] for v in ('pinned', 'not pinned') for k in ('S6', 'S7', 'S8'))


# --- C56: marked elements and primes are alone in their stable class
# (drafts/2026-12-26-C56-refinement-separates.md) ---

def _C56_doubles():
    """(B + 2B, the same set with one double 2a, a in B, left out, a). If 2a were in B, nothing
    would be left out; this does not occur for this seed. When refinement
    merges a with another a' of B in B + 2B, the second set has 2a' in E and 2a not."""
    rng = random.Random(2026122656)
    primes = list(primerange(3, 100))
    for _ in range(500):
        B = rng.sample(rng.choice([primes, range(1, 101)]), rng.choice([2, 2, 3]))
        full = {*B, *(2 * a for a in B)}
        a = rng.choice(B)
        yield tuple(sorted(full)), tuple(sorted({*B, *(full - {2 * a})})), a


def _C56_sets():
    yield from _C57_sets()
    for full, less, _ in _C56_doubles():
        yield from (full, less)
    rng = random.Random(2026122657)
    for _ in range(200):
        yield tuple(sorted(rng.sample(range(1, 1001), rng.randint(5, 9))))


def test_C56_marked_are_singletons():
    # The invariant of the proof, whether or not E passes: every prime and every element
    # marked at the end of the run is alone in its class of the stable colouring.
    # A sanity check on finite sets, not evidence for the tier.
    import pinning
    seen = Counter()
    for E in sorted(set(_C56_sets())):
        c = pinning.Ctx(E)
        size = Counter(c.col.values())
        alone = lambda kind, x: size[c.col[kind, x]] == 1
        start = {a for a in E if a & (a - 1) == 0}
        pinned = pinning.is_pinned(c)
        passes = {}
        for name, kw in [('S6', {}), ('S7', {'all_sums': True}), ('S8', {'all_sums': True, 'rich': True})]:
            passes[name], Fe, Fp = pinning.S6(c, trace=True, **kw)
            assert all(alone('p', p) for p in Fp), (E, name)
            assert all(alone('n', a) for a in Fe), (E, name)
            seen['not pinned, marks beyond the start', name] += not pinned and (Fp != {2} or Fe != start)
            seen['R3 matters', name] += pinning.S6(c, trace=True, chain=False, **kw)[1:] != (Fe, Fp)
        # C56 itself, for each of S1-S8
        assert pinning.C46d(c) or not any(pinning.CONDITIONS[f'S{i}'](c) for i in range(1, 9)), E
        # the doubles: two elements of E of one colour have doubles of one colour
        for a, b in combinations(E, 2):
            if c.col['n', a] == c.col['n', b]:
                assert c.col['n', 2 * a] == c.col['n', 2 * b], (E, a, b)
                seen['pairs a, b of one colour'] += 1
                seen['pairs of one colour, 2a and 2b in E'] += 2 * a in c.Es and 2 * b in c.Es
                seen['pairs of one colour, only one double in E'] += (2 * a in c.Es) != (2 * b in c.Es)
        seen['sets'] += 1
        seen['not pinned'] += not pinned
        seen['a and 2a in E'] += any(2 * a in c.Es for a in E)
        seen['S6'] += passes['S6']
        seen['S7, not S6'] += passes['S7'] and not passes['S6']
        seen['S8, not S7'] += passes['S8'] and not passes['S7']
        seen['fails S8, separated'] += not passes['S8'] and pinning.C46d(c)
    # aimed at the doubles: a and some b share a colour in B + 2B; leaving out 2a must split them
    for full, less, a in set(_C56_doubles()):
        c, d = pinning.Ctx(full), pinning.Ctx(less)
        for b in less:
            if b != a and 2 * b in d.Es and 2 * a not in d.Es and c.col['n', a] == c.col['n', b]:
                assert d.col['n', a] != d.col['n', b], (less, a, b)
                seen['pairs split by leaving out one double'] += 1
    print(dict(seen))
    assert seen['pairs of one colour, only one double in E'] == 0
    for kind in ('not pinned', 'a and 2a in E', 'S6', 'S7, not S6', 'S8, not S7', 'fails S8, separated',
                 'pairs of one colour, 2a and 2b in E', 'pairs split by leaving out one double'):
        assert seen[kind], kind
    assert all(seen[kind, k] for kind in ('not pinned, marks beyond the start', 'R3 matters') for k in ('S6', 'S7', 'S8'))


# --- C65: the smallest asymmetric cubic graph without 4-cycles (drafts/2026-12-24-asymmetric-cubic.md) ---

C65_GRAPHS = ['M?AA@ASqAcF?BOGo?', 'M?AAD?ooQWDOD_EG?', 'M?AAD?WoR_AoJ?Ag?',
              'M?AAD?WKHWI_Aoo_?', 'M?AA@_gwCQAcE_P_?']


def test_C65_asymmetric_cubic_graph():
    # Plain Python, no nauty. Existence at n = 14 only; minimality is the slow test.
    import json
    import os
    import cubic
    assert len(cubic.automorphisms(cubic.petersen())) == 120          # control
    graphs = [cubic.parse_graph6(s) for s in C65_GRAPHS]
    for adj in graphs:
        assert len(adj) == 14 and sum(map(len, adj)) == 2 * 21
        assert cubic.is_cubic(adj) and cubic.is_connected(adj) and not cubic.has_4_cycle(adj)
        assert cubic.automorphisms(adj) == [tuple(range(14))]
        assert cubic.triangles(adj) > 0
    # Pairwise not isomorphic: an isomorphism would give the disjoint union a swap.
    union = lambda a, b: [set(x) for x in a] + [{w + len(a) for w in x} for x in b]
    assert len(cubic.automorphisms(union(graphs[0], graphs[0]))) == 2  # control
    assert all(len(cubic.automorphisms(union(a, b))) == 1 for a, b in combinations(graphs, 2))
    with open(cubic.RESULTS) as fh:
        smallest = json.load(fh)['smallest']
    assert (smallest['n'], smallest['m'], smallest['C(m, 2)']) == (14, 21, 210)
    assert [r['graph6'] for r in smallest['asymmetric']] == C65_GRAPHS


@pytest.mark.slow  # needs nauty; under a second
def test_C65_minimality_nauty():
    import cubic
    if not all(map(cubic.tool, ('geng', 'countg', 'pickg'))):
        pytest.skip('nauty not installed')
    cubic.sanity()                                                    # raises on a mismatch
    hists = {}
    for n in range(4, 15, 2):
        graphs = cubic.geng(n, *cubic.FILTERED)
        hists[n] = cubic.group_sizes(graphs)
        assert hists[n] == Counter(len(cubic.automorphisms(cubic.parse_graph6(s))) for s in graphs)
    assert hists == {4: {}, 6: {}, 8: {}, 10: {6: 1, 12: 1, 120: 1},
                     12: {2: 1, 4: 1, 12: 2, 16: 1, 18: 1, 24: 1, 36: 1},
                     14: {1: 5, 2: 10, 4: 10, 6: 2, 8: 4, 12: 3, 14: 1, 336: 1}}
    # geng's output order and labelling may differ between versions: compare up to isomorphism
    found = [cubic.parse_graph6(s) for s in cubic.asymmetric(cubic.geng(14, *cubic.FILTERED))]
    union = lambda a, b: [set(x) for x in a] + [{w + len(a) for w in x} for x in b]
    assert len(found) == 5
    for s in C65_GRAPHS:
        adj = cubic.parse_graph6(s)
        assert sum(len(cubic.automorphisms(union(adj, g))) == 2 for g in found) == 1


# --- C66: K1 is false under Hypothesis H (drafts/2026-12-24-hypothesis-H.md) ---

def test_C66_hypothesis_H_certificate():
    # Exact checks behind the hypotheses of Hypothesis H, and the graph hypotheses of C62.
    # Fixed prime divisors: r <= 392 here; r > 392, and the step from H to "C50 is false",
    # are the argument in the draft, not a computation.
    import json
    import cubic
    import hypH
    with open(hypH.RESULTS) as fh:
        stored = json.load(fh)
    assert stored['M'] == str(hypH.M) and hypH.M % 4 == 0 and hypH.M % 8 == 4
    assert all(hypH.M % r == 0 for r in primerange(3, 393))
    assert hypH.graphs() == C65_GRAPHS == [r['graph6'] for r in stored['graphs']]
    for i, s in enumerate(C65_GRAPHS):
        adj = cubic.parse_graph6(s)
        assert all(hypH.graph_checks(adj).values())
        ab, failures, failed = hypH.certificate(i, adj)
        assert ab is not None and failed == [] and not any(failures.values())
        row, fam = stored['graphs'][i], hypH.family(adj, ab)
        assert ab == list(zip(row['alpha'], row['beta'])) and row['pass']
        assert len(hypH.members(fam)) == 224
        assert hypH.digest(fam) == row['sha256 of the polynomials']
    assert hypH.sanity(adj, ab) == ([], {'real M': 3 * 252, 'small M': 3 * 252})
    # Negative controls: each condition can fail.
    p, adjacent, disjoint = fam
    key = next(iter(disjoint))
    spoil = lambda f: (p, adjacent, disjoint | {key: f})
    assert hypH.check_a(spoil(tuple(397 * c for c in disjoint[key])))         # content 397
    a, b, c = disjoint[key]
    assert any('leading' in m for m in hypH.check_a(spoil((a, b, -c))))
    reducible = hypH.check_b(spoil(hypH.mul(p[0], p[1])))
    assert any('discriminant' in m for m in reducible) and any('factor_list' in m for m in reducible)
    assert hypH.check_c(spoil(hypH.add(disjoint[key], (1,))))                 # 2 mod r
    odd_part = hypH.family(adj, ab, hypH.M // 2)                              # M not 0 mod 4
    assert any('not 1 mod 4' in m for m in hypH.check_c(odd_part))
    assert any('sum not 2 mod 4' in m for m in hypH.check_c(odd_part))
    assert hypH.check_d(({**p, 0: p[1]}, adjacent, disjoint))                 # repeated
    assert any('<= 2' in m for m in hypH.check_e(spoil((1, 0, 1))))           # 2 at t = 1
    assert any('even' in m for m in hypH.check_e(({**p, 0: (4, 2)}, adjacent, disjoint)))
    crossing = hypH.check_e(({**p, 0: (9, 2), 1: (3, 4)}, adjacent, disjoint))
    assert any('at t = 3' in m for m in crossing)
    assert hypH.check_counts(hypH.family(cubic.petersen(), ab[:10]))          # wrong graph
    square = [{1, 3}, {0, 2}, {1, 3}, {0, 2}]                                 # a 4-cycle
    assert hypH.check_d(hypH.family(square, ab[:4]))                          # q's coincide
    bad = hypH.graph_checks(square)
    assert bad['simple'] and not any(v for k, v in bad.items() if k not in ('simple', 'two disjoint edges'))


def test_C67_T1_weak_sanity():
    # Sanity checks for C67, not evidence for its asymptotic statement (drafts/2026-12-28-T1-weak.md).
    # (a) seeded random k-subsets (seed 2026122801) and edge cases: S5's multiset has omega_odd(a)
    #     entries, S5 fails only with an omega_odd collision, S5 sets are pinned and satisfy C46d.
    # (b) exact sieve, N = 10^3 .. 10^6: Durkan's explicit Hardy-Ramanujan inequality holds there.
    import json
    import t1_weak
    with open(t1_weak.RESULTS) as fh:
        stored = json.load(fh)
    summary, rows = t1_weak.part_a()
    assert summary == stored['part a'] and rows == stored['part a rows']
    assert summary['sets'] == 513
    for k in ('sizes = omega_odd fails', 'S5 disagrees with its key',
              'S5 fails, no omega_odd collision', 'S5 holds, not pinned', 'S5 holds, not C46d'):
        assert summary[k] == 0, k
    assert summary['S5 holds'] == 398 and summary['no omega_odd collision'] == 106
    assert summary['omega_odd collision, S5 holds'] == 292   # the reduction is lossy
    # 1 and the powers of 2 have omega_odd = 0; all-even sets are handled like any other
    assert [t1_weak.omega_odd(n) for n in (1, 2, 8, 6, 30)] == [0, 0, 0, 1, 2]
    b = t1_weak.part_b()
    assert b == stored['part b']
    for r in b:
        assert r['Durkan holds for all m'] and r['max_m count/Durkan bound'] < 1
        assert r['max_m P(omega = m)'] <= r['derived bound on max_m P(omega = m)']
        assert r['P(omega_odd(a) = omega_odd(b)), uniform 2-subset'] <= r['max_m P(omega_odd = m)']
        assert r['max_m P(omega_odd = m)'] <= 2 * r['max_m P(omega = m)']
        assert sum(r['counts omega']) == sum(r['counts omega_odd']) == r['N']


def _C68_check_rows(rows):
    for r in rows:
        t = r['trials']
        # L2 against the code, and as a colour invariant, on every sampled set
        assert r['L2 formula'] == t and r['L2 colour invariant'] == t, r
        # the residue read from colour data is right wherever it is available
        assert r['per-modulus readouts correct'] == r['per-modulus readouts'], r
        assert r['readout all correct'] == r['readout attempted'], r
        # where the full L4 readout runs it gives separation (vacuous on the stored rows: L3 never holds)
        assert r['readout attempted'] <= r['separated'], r
        # the order the L1 proof gives implies the separation it needs
        assert r['A order (A_r > A_p for p > r)'] <= r['A separates'], r


def test_C68_T1_strong_sanity():
    # Sanity checks for C68, not evidence for its asymptotic statement (drafts/2026-12-28-T1-strong.md).
    # Seed 2026122802; the fast rows (N = 10^3) are recomputed, the rest are read from results/t1_strong.json.
    import json
    import t1_strong
    with open(t1_strong.RESULTS) as fh:
        stored = json.load(fh)
    assert stored['parameters']['seed'] == t1_strong.SEED
    fast = t1_strong.run(t1_strong.FAST)
    assert fast == stored['fast rows']
    _C68_check_rows(fast)
    _C68_check_rows(stored['rows'])
    assert all(t1_strong.inequality_checks().values())
    # the counts quoted in the C68 row and the draft
    rows = stored['rows']
    assert sum(r['trials'] for r in rows) == 680 and sum(r['separated'] for r in rows) == 673
    assert all(r['separated'] == r['trials'] for r in rows if r['k'] > 3)
    assert sum(r['L3 injective'] for r in rows) == 0 and sum(r['readout attempted'] for r in rows) == 0
    assert sum(r['per-modulus readouts'] for r in rows) == 138630
    assert all(r['all r <= y isolated'] == r['trials'] for r in rows if r['k'] >= 20)
    # E = [1, N] (k = N, outside the claim): L3 fails, as the draft says
    full = [e for e in stored['edge cases'] if e['E'].startswith('[1, ')]
    assert full and all(not e['L3 injective'] for e in full)
    # the explicit bound is above 1 at N = 10^4, 10^5 and below 1 from N = 10^10 (k = N/2)
    tab = {(r['N'], r['k']): r['total'] for r in t1_strong.bound_table()}
    assert tab[('10^4', 'N/2')] > 1 and tab[('10^5', 'N/2')] > 1 and tab[('10^10', 'N/2')] < 1
    assert t1_strong.y_of(10 ** 4) == 11 and t1_strong.y_of(10 ** 5) == 13


@pytest.mark.slow
def test_C68_T1_strong_sanity_full():
    import json
    import t1_strong
    with open(t1_strong.RESULTS) as fh:
        stored = json.load(fh)
    assert t1_strong.run(t1_strong.GRID) == stored['rows']
    assert t1_strong.edge_cases() == stored['edge cases']


# --- C82-C90 and C92: residue classes and rigidity (drafts/2026-12-31-residue-classes.md) ---
# Lemma R (a)-(c) and Theorems 1 to 9 are numbered as in the draft; in the note they are
# Lemma R (1)-(3) and named results in Sections 3.2, 3.3, 3.5, 3.6 and 4.3.
# Sanity checks of finite consequences and of the explicit sets. None is evidence for the proofs,
# which are about infinite sets. For a finite E a prime can move although every class mod it is
# met, so no test asserts sigma(p) = p.

def _stored_residue():
    import json
    import residue
    with open(residue.RESULTS) as fh:
        return json.load(fh)


def _sigma_apply(sigma, n):
    return prod(sigma.get(p, p) ** e for p, e in factorint(n).items())


def _nu_classes(R, m):
    """nu_m from the set R of classes met (Lemma R (c)); exact for an infinite E as well."""
    star = sum((-c) % m in R for c in R)
    return star + (star != len(R))


def test_C82_counts_agree_on_H_E():
    # K1: nu_m(E) = nu_phi(m)(E) for every phi in H_E (brute.py), m = p, p^2, p*r
    import residue
    s = residue.summary_k1([residue.k1(E) for E in residue.k1_sets()])
    assert s == _stored_residue()['K1']
    assert s['failures'] == 0 and s['nonidentity'] == 354 and s['moved'] == 1018


def test_C82_truncated_S_E():
    # K2 and K3 on every 10th set; the full run is the slow test below
    import residue
    s = residue.summary_k2([residue.k2(E, residue.BOUND) for E in residue.k2_sets()[::10]])
    assert s['full class, sigma(p) < p'] == 0 and s['nu_m > phi(m)'] == 0
    # Weak for p >= 5: a set of 3 elements meets every class mod p only for p = 2, 3, where
    # sigma(p) >= p is clear without the count. The check with power is test_C82_count_on_additive_sets.
    assert s['full class, moved'] > 0 and s['missed class, sigma(p) < p'] > 0
    for B in (residue.BOUND, residue.BOUND_2):
        t = _stored_residue()[f'K2 and K3, bound {B}']
        assert t['full class, sigma(p) < p'] == 0 and t['nu_m > phi(m)'] == 0


@pytest.mark.slow
def test_C82_truncated_S_E_full():
    import residue
    stored = _stored_residue()
    for B in (residue.BOUND, residue.BOUND_2):
        assert residue.summary_k2(residue.run_k2(B)) == stored[f'K2 and K3, bound {B}']


def test_C82_count_on_additive_sets():
    # K5: sigma with sigma(p) < p, and maximal sets on which phi_sigma is additive (from the
    # definition). There nu_p <= sigma(p) must hold; random sets of the same size break it often.
    import residue
    s = residue.k5()
    assert s == _stored_residue()['K5 (added after the review)']
    assert s['nu_p > sigma(p)'] == 0 and s['nu_(p^2) > sigma(p)^2'] == 0 and s['every class met'] == 0
    assert s['could fail'] > 500 and s['control: nu_p > sigma(p)'] > 100
    assert s['nu_p = sigma(p), could fail'] > 0                             # the bound is attained


def test_C82_finite_set_with_all_classes_can_move_the_prime():
    # K4: {11, 15, 49} meets every class mod 3, and (3 5) is in S_E
    import residue
    E = (11, 15, 49)
    assert residue.meets_every_class(E, 3) and residue.nu(E, 3) == 3
    sols = wide.search(E, 100, invariant=False)[1]
    assert {3: 5, 5: 3} in [{p: q for p, q in s.items() if p != q} for s in sols]


def test_C82_count_from_classes():
    # Lemma R (c), on seeded random sets
    import residue
    rng = random.Random(2026123102)
    for _ in range(400):
        E = rng.sample(range(1, 200), rng.randint(1, 25))
        for m in (2, 3, 5, 7, 9, 11, 25):
            R = {a % m for a in E}
            assert residue.nu(E, m) == _nu_classes(R, m)
            assert (residue.nu(E, m) == m) == (len(R) == m)


def test_C85_few_missed_classes():
    # s missed classes mod p leave nu_p >= p - 2s + 1, so nu_p > (previous prime) if 2s <= the gap.
    # Every set of at most 3 missed classes, for p < 40; the bound is attained.
    from sympy import prevprime
    for p in primerange(5, 40):
        for s in (1, 2, 3):
            low = p
            for M in combinations(range(p), s):
                low = min(low, _nu_classes(set(range(p)) - set(M), p))
            assert low >= p - 2 * s + 1
            assert low == p - 2 * s + 1 or p < 2 * s + 1
            if 2 * s <= p - prevprime(p):
                assert low > prevprime(p)


def test_C82_sets_with_nontrivial_G_E_miss_a_class():
    # Task 2: classes named in the draft's table, on truncations, for C10, C14, C19 (one monoid), C37,
    # C40-C42 and C69. Not tested: C32, whose missed class is read off from its proof.
    import perfect
    import profinite
    assert all(pow(2, k, 5) for k in range(4))                              # C10: 0 mod 5
    assert perfect.residues_all_exponents(5)[1] == {1, 3}                   # C37: 0 mod 5
    E, classes, _, _ = profinite.build(31)                                  # C40, C41, C42: -1 mod p
    big = [p for C in classes[1:] for p in C if p >= 5]
    assert big and all((a + 1) % p for p in big for a in E)
    # C14: -1 mod p_k, q_k, on the first three terms that scripts/pairs.py finds
    pq = [(5, 13), (521, 131), (212943121, 8872631)]
    for n, (p, q) in enumerate(pq, 1):
        assert isprime(p) and isprime(q) and (p * q + 1) % 2 ** (n + 1) == 2 ** n
        assert all(x % y == 1 for x in (p, q) for old in pq[:n - 1] for y in old)
    assert all((a + 1) % r for r in chain.from_iterable(pq) for a in [1] + [p * q for p, q in pq])
    assert all(2 ** i * 3 ** j % 5 for i in range(4) for j in range(4))     # C19: 0 mod 5
    E, classes, _, _, free = profinite.build_free(15)                       # C69: -1 mod p, 0 mod z
    assert all((a + 1) % p for C in classes[1:] for p in C for a in E)
    assert free and all(a % z for z in free for a in E)


def test_C82_no_prime_can_be_dropped():
    # E = {n = 1 mod 3q} meets every class mod p for p not in {3, q}; 3 and q divide nothing in D
    for q in (5, 7, 11, 13):
        for p in primerange(5, 60):
            met = {(1 + 3 * q * i) % p for i in range(p)}
            assert (len(met) == p) == (p != q)
        assert all(d % 3 and d % q for d in (1, 2))


def test_C83_class_sums_of_a_nonincreasing_sequence():
    # The inequality behind (b): sum over a class >= (1/m) * sum over all n >= r, cut at whole blocks
    from fractions import Fraction
    rng = random.Random(2026123103)
    for _ in range(50):
        m, blocks = rng.randint(1, 12), 20
        p = sorted((Fraction(rng.randint(0, 1000), 1000) for _ in range(m * (blocks + 1))), reverse=True)
        for r in range(1, m + 1):
            cls = sum(p[r + i * m - 1] for i in range(blocks))
            assert m * cls >= sum(p[r - 1:r - 1 + m * blocks])


def test_C83_condition_is_needed():
    # p_n supported on n = 1 mod 15: (3 5) fixes every element of D
    E = range(1, 600, 15)
    assert all(d % 3 and d % 5 for a in E for b in E for d in (a, a + b))


def test_C84_primes_meet_every_class():
    primes = list(primerange(2, 40000))
    for p in primerange(5, 200):
        assert len({l % p for l in primes}) == p                # primes
        assert len({l % p for l in primes if l > 2}) == p       # odd primes
        assert len({(l - 1) % p for l in primes}) == p          # primes - 1
        assert {l for l in primes if l % p == 0} == {p}         # the class 0 is met only by p


def _polygonal(s, n):
    return ((s - 2) * n * n - (s - 4) * n) // 2


@pytest.mark.parametrize('s', [3, 5, 6, 7, 8, 9, 10, 11, 12])
def test_C86_polygonal_numbers(s):
    # P_s mod p^k has period p^k (p odd), so one period gives the classes of the infinite set.
    # (i) The step of the proof of Theorem 5: with e = v_p(s - 4), the classes met mod p^K include
    #     every multiple of p^(2e+1). (ii) Condition (2) of Theorem 4 itself: the smallest k that
    #     satisfies it. For s = 11, p = 7 (7 divides s - 4) no k <= 7 does; there only the growth of
    #     nu_(7^k) / 5^k is checked, by a factor near 7/5 per step.
    import numpy as np
    def nu(m):
        n = np.arange(1, m + 1, dtype=np.int64)
        R = np.zeros(m, bool)
        R[_polygonal(s, n) % m] = True
        star = int((R & R[(-np.arange(m)) % m]).sum())
        return star + (star != int(R.sum()))
    assert [_polygonal(s, n) for n in (1, 2, 3)] == [1, s, 3 * s - 3]
    for p in primerange(5, 24):
        e = 0 if (s - 4) % p else 1
        K = 2 * e + 3
        met = {_polygonal(s, n) % p ** K for n in range(1, p ** K + 1)}
        assert set(range(0, p ** K, p ** (2 * e + 1))) <= met
    smallest = {5: {7: 1, 12: 1, 9: 2}.get(s, 4), 7: {9: 1, 11: None}.get(s, 6), 11: 3}
    for p, prev in ((5, 3), (7, 5), (11, 7)):
        assert next((k for k in range(1, 8) if nu(p ** k) > prev ** k), None) == smallest[p], p
        if smallest[p] is None:
            r = [nu(p ** k) / prev ** k for k in range(4, 8)]
            assert all(1.15 < y / x < 1.45 for x, y in zip(r, r[1:]))


def test_C86_families():
    # The counts quoted in the draft for the families that miss classes
    for p in primerange(3, 200):
        tri = _nu_classes({n * (n + 1) // 2 % p for n in range(1, p + 1)}, p)
        j, i = divmod(p, 8)
        assert tri == 2 * j + (4 if i == 7 else 2)
        sq = _nu_classes({n * n % p for n in range(1, p + 1)}, p)
        assert sq == ((p + 1) // 2 if p % 4 == 1 else 2)
        d = n_order(2, p)
        assert _nu_classes({pow(2, k, p) for k in range(d)}, p) == (d if d % 2 == 0 else 1)
        if p % 4 == 3:
            assert _nu_classes({n * n % p ** 2 for n in range(1, p ** 2 + 1)}, p ** 2) == 2
            assert all(q % 4 == 1 for q in factorint((p * p + 1) // 2))


def test_C92_second_proofs_by_the_count():
    # The finite facts behind the Remark in Appendix C.3, modulo p^k <= 30000, k <= 3.
    # The inequality of C85 for large k is proved there, not tested here.
    def v(n, p):
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        return k

    def fib(n, m):
        # (F_n, F_(n+1)) mod m by doubling
        if n == 0:
            return 0, 1 % m
        a, b = fib(n // 2, m)
        c, d = a * (2 * b - a) % m, (a * a + b * b) % m
        return (d, (c + d) % m) if n % 2 else (c, d)

    F, L = [0, 1], [2, 1]
    for _ in range(200):
        F.append(F[-1] + F[-2])
        L.append(L[-1] + L[-2])
    assert all(F[m + h] - F[m - h] == F[h] * L[m] for m in range(2, 100, 2) for h in range(2, m + 1, 2))
    assert {n % 5 for n in (5, 1, 2, 3, 34)} == set(range(5)) and {5, 1, 2, 3, 34} <= set(F)
    for p in primerange(3, 60):
        d = n_order(2, p)
        w = v(2 ** d - 1, p)
        z = next(n for n in range(1, 200) if F[n] % p == 0)
        e = v(F[z], p)
        for k in (1, 2, 3):
            m = p ** k
            if m > 30000:
                continue
            squares = {n * n % m for n in range(1, m + 1)}
            if p % 4 == 3:
                assert _nu_classes(squares, m) == 2
            else:
                assert {-c % m for c in squares} == squares
            order = n_order(2, m)
            assert order == d * p ** max(0, k - w)
            assert _nu_classes({pow(2, n, m) for n in range(order)}, m) == (order if d % 2 == 0 else 1)
            if p >= 7 and k >= e:
                classes, pair = set(), (1, 1)
                while True:
                    classes.add(pair[0])
                    pair = pair[1], sum(pair) % m
                    if pair == (1, 1):
                        break
                values = {fib(4 * z * s, m)[0] for s in range(1, p ** (k - e) + 1)}
                assert len(values) == p ** (k - e) and all(-c % m in classes for c in values)
                assert _nu_classes(classes, m) >= p ** (k - e)
    for p in primerange(3, 2000):
        if p % 4 == 3:
            f = factorint(p * p + 1)
            assert f.pop(2) == 1 and all(q % 4 == 1 for q in f)


def test_C87_Q4_example():
    # E = {n = 3 mod 45}: (3 5) is additive on E and does not preserve it; every p >= 7 has all classes
    E = list(range(3, 45 * 60, 45))
    sigma = {3: 5, 5: 3}
    phi = {n: _sigma_apply(sigma, n) for n in set(E) | {a + b for a in E for b in E}}
    assert all(phi[a + b] == phi[a] + phi[b] for a in E for b in E)
    assert phi[3] == 5 and 5 % 45 != 3
    for p in primerange(7, 200):
        assert len({(3 + 45 * i) % p for i in range(p)}) == p


def test_C88_density():
    # The bound: 2|R| = |R u -R| + |R n -R|; and the sets of density near 1/4
    rng = random.Random(2026123104)
    for _ in range(300):
        m = rng.choice((9, 25, 27, 49, 121))
        R = set(rng.sample(range(m), rng.randint(1, m)))
        neg = {(-c) % m for c in R}
        assert 2 * len(R) == len(R | neg) + len(R & neg) <= m + _nu_classes(R, m)
    for p, q in ((3, 5), (5, 7), (11, 13)):
        E = [n for n in range(1, p * q + 1) if 1 <= n % p <= (p - 1) // 2 and 1 <= n % q <= (q - 1) // 2]
        assert 4 * len(E) == (p - 1) * (q - 1)
        assert all((a + b) % r for r in (p, q) for a in E for b in E + [0])


def test_C89_thin_set():
    # Finite stages: h(N) = log2(N) + 1 and h(N) = log2(log2(N)) + 1
    from math import log2
    import residue
    for N, floor, h in ((60, lambda n: 2 ** n, lambda x: log2(x) + 1),
                        (11, lambda n: 2 ** 2 ** n, lambda x: log2(log2(x)) + 1)):
        E, classes = residue.thin(N, floor)
        assert E == sorted(set(E)) and len(E) == N
        assert all(a % p == c for a, (p, c) in zip(E, classes))
        assert all(i <= h(a) for i, a in enumerate(E, 1))
    E, _ = residue.thin(5 + 7 + 11 + 13, lambda n: 2 ** n)
    assert all(residue.meets_every_class(E, p) for p in (5, 7, 11, 13))


@pytest.mark.parametrize('classes', [[(3, 5)], [(3, 7), (5, 11)], [(5,), (3, 7)], [(3,), (5,), (7,)]])
def test_C90_prescribed_classes(classes):
    # Theorem 9 on a truncation: valuations constant on each class over all of D, nu_p = 2 on the
    # classes and p elsewhere, and exchanging two classes of the same size does not preserve E
    import residue
    M = prod(prod(C) for C in classes)
    A = residue.prescribed(classes, 40 * M * max(prod(C) for C in classes))
    A = [part[:40] for part in A]
    E = sorted(set(chain.from_iterable(A)))
    assert all(len(part) >= 5 for part in A) and len(E) == sum(map(len, A))
    v = lambda p, n: next(e for e in range(99) if n % p ** (e + 1))
    for d in set(E) | {a + b for a in E for b in E}:
        for C in classes:
            assert len({v(p, d) for p in C}) == 1
    B = set(chain.from_iterable(classes))
    for p in B:
        assert residue.nu(E, p) == 2
    for p in (q for q in primerange(3, 30) if q not in B):
        assert residue.nu(E, p) == p
    for C, C2 in combinations(classes, 2):
        if len(C) == len(C2):
            swap = {**dict(zip(C, C2)), **dict(zip(C2, C))}
            in_E = lambda n: n % M == 1 or any(
                n % prod(K) ** 2 == prod(K) and n % (M // prod(K)) == 1 for K in classes)
            assert all(in_E(n) for n in E)
            assert not all(in_E(_sigma_apply(swap, n)) for n in E)


# --- C93-C96: split extensions, one element, progressions, an impossible infinite class
# (drafts/2026-12-31-prescribed-partitions.md) --------------------------------------------
# In the note the results have names: C94 is the Theorem (H_E is a semidirect product), Section 2.3 and
# Appendix C.15, and the Corollary (groups with one element of order 2), Section 6.5; C93 the Theorem
# (sets with one element), Section 4.4; C95 is in Sections 3.2 and 4.3 and Appendix C.3; C96 in Section
# 6.2 and Appendix C.16. Sanity checks of finite consequences. None is evidence for the proofs.

def _stored_partitions():
    import json
    import partitions
    with open(partitions.RESULTS) as fh:
        return json.load(fh)


def test_C94_complement_of_the_kernel_exhaustive():
    # every set that is not pinned in C44's exhaustive range: T n H_E is a complement to K, where T =
    # the maps that are increasing on every profile class; on 200 sets H_E also from brute.py
    import partitions
    r = partitions.run_p1_p2()
    assert r == _stored_partitions()['P1, P2']
    assert r['split'] == r['sets'] == 2590 and r['brute failures'] == 0
    assert r['K and Q nontrivial'] == 379        # on the others the statement is empty
    assert r['control Z/4 splits'] is False      # the check can fail
    # C91, the finite step of a second proof (Section 2 of the draft, not in the note):
    # (p q) in H_E, p | a, p does not divide b => q | a b (a + b)
    assert r['P2 failures'] == 0 and r['P2 cases'] == 1764


@pytest.mark.parametrize('E', sorted(C43_TABLE))
def test_C94_table_of_C43(E):
    # the same on the examples of C43; Corollary (groups with one element of order 2): one involution
    # forces |K| <= 2, and K = 1 for Z/4
    import nonpinned
    import partitions
    r = solve(E)
    s = partitions.split_check(r['P'], r['H'], nonpinned.profile_classes(E))
    assert partitions.is_split(s, len(r['H'])), E
    involutions = sum(order(g) == 2 for g in r['H'])
    if involutions == 1:
        assert s['K'] == 1 or (s['K'] == 2 and s['Q'] % 2 == 1), E
    if C43_TABLE[E][1] == 'Z/4':
        assert involutions == 1 and s['K'] == 1
    if C43_TABLE[E][1] == 'Z/6':
        assert involutions == 1 and (s['K'], s['Q']) == (2, 3)


def test_C93_one_element_sets():
    # H_{x} = prod_e Sym{odd p : v_p(x) = e}: 200 random x with brute.py, x <= 60 with wide.py
    import partitions
    r = partitions.run_p3()
    assert r == _stored_partitions()['P3']
    assert r['failures'] == r['failures, wide.search'] == 0 and r['nontrivial H'] == 130
    x = 3 * 5 * 7 ** 2 * 11 ** 2 * 13 ** 3
    P, want = partitions.predicted_one_element(x)
    assert P == [2, 3, 5, 7, 11, 13] and len(want) == 4 == len(brute.H({x})[1])
    for classes in ([(3, 5)], [(3, 7), (5, 11)], [(5,), (3, 7)], [(3, 5, 7), (11, 13)]):
        # only the order of the predicted group for the number of a partition; H_E is not computed here
        _, want = partitions.predicted_one_element(partitions.one_number(classes))
        assert len(want) == prod(factorial(len(C)) for C in classes)


def test_C95_progressions():
    # Section 3.2 (arithmetic progressions), Appendix C.3 (primes in an arithmetic progression) and
    # Section 4.3 (one residue class and further numbers), on truncations. The check with power: for
    # random permutations sigma of the primes up to 19, phi_sigma is additive on the first 60 elements
    # iff sigma is in the predicted group
    import partitions
    r = partitions.run_p4()
    assert r == _stored_partitions()['P4']
    t = r['truncations']
    assert t['progressions, gcd 1'] == 124
    assert t['odd q | m divides an element of D'] == t['classes: one missed'] == t['shape: failures'] == 0
    for k in ('permutations, integers', 'permutations, primes'):
        assert r[k]['mismatch'] == 0 and 0 < r[k]['in S_E'] < r[k]['sigma']
    assert r['permutations, integers']['in G_E'] < r['permutations, integers']['in S_E']     # gcd(a, m) > 1
    f = r['progression and further numbers']
    assert f['c_j: mismatch'] == f['one number: mismatch'] == 0
    assert r['{1 mod 1155} u {1695}']['mismatch'] == 0


def test_C95_proof_step_2():
    # Step 2 of the longer proof of S_E <= Sym(B), which is only in the draft (Section 4, Theorem 3).
    # The note has a shorter proof without these congruences, so this test checks nothing in the note.
    # The r and s of that step: pr and s in E, and no prime <= x divides r, s or t = (pr + s)/2
    from sympy import totient
    from sympy.ntheory.modular import crt
    import partitions
    cases = expected = 0
    for m in partitions.MODULI + (7, 10, 11, 14, 20, 26, 28, 33, 44, 52, 63, 76, 77, 121):
        B = partitions.odd_primes_of(m)
        x = max(B, default=2)
        expected += int(totient(m)) * sum(1 for p in primerange(3, x + 1) if m % p)
        for a in range(1, m + 1):
            if factorint(m).keys() & factorint(a).keys():
                continue
            for p in primerange(3, x + 1):
                if m % p == 0:
                    continue
                mods, rr, ss = [], [], []
                for q in primerange(2, x + 1):
                    k = factorint(m).get(q, 0)
                    M = q ** k if k and (q > 2 or k > 1) else (4 if q == 2 else q)
                    c = a if k and (q > 2 or k > 1) else 1
                    mods.append(M)
                    rr.append(1 if q == p else pow(p, -1, M) * c % M)
                    ss.append(c % M)
                r, s = (int(crt(mods, v)[0]) or prod(mods) for v in (rr, ss))
                assert (p * r - a) % m == 0 and (s - a) % m == 0 and (p * r + s) % 4 == 2
                t = (p * r + s) // 2
                assert all(n % q for n in (r, s, t) for q in primerange(2, x + 1))
                cases += 1
    assert cases == expected > 500


def test_C95_examples():
    import partitions
    # 1695 = 3 * 5 * 113; 3 and 5 divide exactly 1695 and 3390, and 7 and 11 divide nothing
    E = partitions.progression(1, 1155, 200) + [1695]
    D = {a + b for a in E for b in E + [0]}
    assert partitions.second_construction([(3, 5), (7, 11)])[0] == 1695 == 3 * 5 * 113
    for p in (3, 5):
        assert {d for d in D if d % p == 0} == {1695, 3390}
    assert all(d % p for d in D for p in (7, 11))
    # equal cofactors t_1 = t_2 = 17: the swap (3 5) maps E onto E, but it is not additive
    A = partitions.progression(1, 15, 60)
    swap = {3: 5, 5: 3}
    E = A + [51, 85]
    assert {_sigma_apply(swap, n) for n in E} == set(E) and not partitions.additive(swap, E)
    # a number = -1 modulo a prime of another class can split that class: 5 + 1 = 6 separates 3 and 7
    A = partitions.progression(1, 105, 60)
    assert partitions.additive({3: 7, 7: 3}, A + [21])
    assert not partitions.additive({3: 7, 7: 3}, A + [21, 5])


def test_C96_no_sum_of_two_different_S_numbers():
    # Lemma (sums of integers composed of S), Appendix C.16, up to 10^9 for the first primes of S;
    # the full range 10^12 is in results/partitions.json
    import partitions
    from sympy import jacobi_symbol
    S = partitions.no_sum_primes(6)
    assert S == [2, 11, 59, 163, 331, 619] == _stored_partitions()['P5']['S']
    for i, s in enumerate(S[1:], 1):
        assert isprime(s) and s % 8 == 3 and jacobi_symbol(2, s) == -1 == jacobi_symbol(-1, s)
        assert all(jacobi_symbol(t, s) == (1 if t % 3 == 1 else -1) for t in S[:i])
    count, solutions = partitions.sum_solutions(S, 10 ** 9)
    assert count > 1000 and solutions == 0
    # a second set (Section 5 of the draft, not in the note): 2 and primes = 13 mod 24, each a square
    # modulo the smaller ones
    S2 = [2, 13]
    while len(S2) < 6:
        S2.append(next(p for p in range(S2[-1] + 24, 10 ** 6, 24)
                       if isprime(p) and all(jacobi_symbol(p, s) == 1 for s in S2[1:])))
    assert all(jacobi_symbol(t, s) == (-1 if t == 2 else 1) for i, s in enumerate(S2) for t in S2[:i])
    assert partitions.sum_solutions(S2, 10 ** 9)[1] == 0
    # controls: other primes = 3 mod 8, and S with 3 added, have solutions
    assert partitions.sum_solutions([2, 11, 19, 43, 59, 67], 10 ** 6)[1] > 100
    assert partitions.sum_solutions([2, 3, 11, 59], 10 ** 6)[1] > 100
