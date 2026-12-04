"""Checks for the COMPUTED claims in claims.md. Claim IDs are in each test name.
Fast suite: python -m pytest -q -m "not slow"   Full: python -m pytest -q"""
import random
from collections import Counter

import pytest
from sympy import factorint, n_order, primerange

from refine import solve
from pinned import pinned_primes
from fastH import H_elements, order
import brute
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
    rng = random.Random(11)
    for _ in range(80):
        E = rng.sample(range(1, 120), rng.randint(1, 4))
        for g in solve(E)['H']:
            assert g.get(2, 2) == 2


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


@pytest.mark.parametrize('B', [(2,), (3,), (6,), (2, 3), (2, 3, 5)])
def test_C19_bases_prediction(B):
    for p in primerange(2, 1500):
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


def test_C11_F31_example():
    assert factorint(fib_mod(31, 10 ** 12)) == {557: 1, 2417: 1}
    assert vp_fib(557, 31 * 557) == 2 and vp_fib(2417, 31 * 557) == 1


def test_C10_primes_7_mod_8_never_divide_2c_plus_1():
    for p in primerange(3, 20000):
        if p % 8 == 7:
            assert n_order(2, p) % 2 == 1


# --- C21: densities (slow) ---------------------------------------------------

@pytest.mark.slow
def test_C21_density_base2_near_hasse():
    ps = list(primerange(3, 10 ** 6))
    share = sum(1 for p in ps if free_pred(p, (2,))) / len(ps)
    assert abs(share - 7 / 24) < 0.003
