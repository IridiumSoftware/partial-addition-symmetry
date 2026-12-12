"""Designed search for a set of 5 primes E = {p0..p4} with H_E = Z/5.

Forced shape (see drafts/2026-12-11-Q1-certificates-notes.md): all p_i in one class
mod 4, so every sum is 2*(odd), and no fixed odd prime divides any sum.
Chiral link: side sum p_i+p_{i+1} = 2*l_i*x_i and chord sum p_i+p_{i+2} = 2*l_i*y_i,
with all 15 primes l_i, x_i, y_i distinct and outside E. The rotation i -> i+1
preserves this; the reflection does not. Each hit is checked with refine.solve.
Usage (from scripts/): python ../drafts/q1-scratch/z5_construct.py N SECS
"""
import sys, time, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refine
from primeset_search import gtype, NAMES
from sympy import isprime, factorint, primerange

def semi(n):
    """n = l*x with l != x primes -> both orderings, else []."""
    f = factorint(n)
    if len(f) == 2 and all(e == 1 for e in f.values()):
        a, b = f
        return [(a, b), (b, a)]
    return []

def lx(a, b):
    s = a + b
    return semi(s // 2) if s % 4 == 2 else []

def link(a, b, c):
    """side (a,b), chord (a,c) share exactly l: return (l, x, y) or None."""
    A, B = (a + b) // 2, (a + c) // 2
    if (a + b) % 4 != 2 or (a + c) % 4 != 2:
        return None
    fa, fb = factorint(A), factorint(B)
    if len(fa) != 2 or len(fb) != 2 or any(e > 1 for e in list(fa.values()) + list(fb.values())):
        return None
    common = set(fa) & set(fb)
    if len(common) != 1:
        return None
    l = common.pop()
    return l, A // l, B // l

def prog(res, mod, lo, N, r4):
    """primes p in (lo, N], p = res mod mod, p = r4 mod 4."""
    for p in range(lo + 1, N + 1):
        if p % mod == res % mod and p % 4 == r4 and isprime(p):
            yield p

if __name__ == '__main__':
    N, secs = int(sys.argv[1]), float(sys.argv[2])
    P = list(primerange(3, N + 1)); t0 = time.time(); hits = []; checked = 0
    def out_of_time(): return time.time() - t0 > secs
    for p0 in P:
        if out_of_time(): break
        r4 = p0 % 4
        for p1 in P:
            if p1 <= p0 or p1 % 4 != r4: continue
            for l0, x0 in lx(p0, p1):
                for p2 in range(p0 + 1, N + 1):
                    if (p0 + p2) % l0 or p2 % 4 != r4 or p2 == p1 or not isprime(p2): continue
                    L0 = link(p0, p1, p2)
                    if not L0 or L0[0] != l0: continue
                    for l1, x1 in lx(p1, p2):
                        for p3 in range(p0 + 1, N + 1):
                            if (p1 + p3) % l1 or p3 % 4 != r4 or p3 in (p1, p2) or not isprime(p3): continue
                            L1 = link(p1, p2, p3)
                            if not L1 or L1[0] != l1: continue
                            for l2, x2 in lx(p2, p3):
                                for p4 in range(p0 + 1, N + 1):
                                    if (p2 + p4) % l2 or p4 % 4 != r4 or p4 in (p1, p2, p3) or not isprime(p4): continue
                                    L2 = link(p2, p3, p4)
                                    if not L2 or L2[0] != l2: continue
                                    L3 = link(p3, p4, p0); L4 = link(p4, p0, p1)
                                    if not L3 or not L4: continue
                                    E = [p0, p1, p2, p3, p4]
                                    aux = [q for L in (L0, L1, L2, L3, L4) for q in L]
                                    if len(set(aux)) != 15 or set(aux) & set(E): continue
                                    checked += 1
                                    r = refine.solve(E, cap=5000)
                                    name = NAMES.get(gtype(r['H']), str(len(r['H'])))
                                    hits.append((E, name))
                                    print(E, name, flush=True)
                                    if out_of_time(): break
    print(json.dumps({'N': N, 'secs': round(time.time() - t0, 1), 'candidates': checked,
                      'Z5': [E for E, n in hits if n == 'Z5']}))
