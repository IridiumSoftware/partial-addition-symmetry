from itertools import permutations
from collections import defaultdict
from sympy import factorint, primerange, n_order, isprime, nextprime

def phi(n, s):
    r = 1
    for p, e in factorint(n).items():
        r *= s.get(p, p) ** e
    return r

def group(E, primes):
    """Brute-force G_E restricted to permutations supported on `primes`."""
    E = set(E); out = []
    for perm in permutations(primes):
        s = dict(zip(primes, perm))
        if all(phi(a, s) in E for a in E) and all(
            phi(a + b, s) == phi(a, s) + phi(b, s) for a in E for b in E):
            out.append({p: q for p, q in s.items() if p != q})
    return out

pr = [2, 3, 5, 7, 11, 13]
print("== brute force on primes <= 13 ==")
for E in [{3}, {3, 5}, {1, 2, 3}, {15}]:
    g = group(E, pr)
    moves2 = any(2 in s for s in g)
    print(sorted(E), "size", len(g), "| any element moves 2:", moves2,
          "| contains (3 5):", {3: 5, 5: 3} in g)
# [1,3] should fix primes <= 6, i.e. 2,3,5, and be free on 7,11,13 (3! = 6)

print("\n== powers of 2 ==")
bad = [p for p in primerange(3, 200000) if p % 8 == 7 and n_order(2, p) % 2 == 0]
print("p = 7 mod 8 with even ord_p(2), p < 2e5:", bad)
Qp = [p for p in primerange(3, 200) if n_order(2, p) % 2 == 1]
print("odd primes < 200 with odd ord_p(2) (free class):", Qp)

def v(p, n):
    k = 0
    while n % p == 0:
        n //= p; k += 1
    return k

# LTE separation: same order 2c, then v differs at exponent c*p
byord = defaultdict(list)
for p in primerange(3, 3000):
    o = n_order(2, p)
    if o % 2 == 0:
        byord[o].append(p)
fails = 0; pairs = 0
for o, ps in byord.items():
    c = o // 2
    for p in ps:
        assert v(p, pow(2, c) + 1) >= 1
        for q in ps:
            if q == p: continue
            pairs += 1
            M = c * p
            vp = v(p, pow(2, M, p ** 6) + 1 if False else 0) if False else None
            # compute valuations mod high prime powers
            def val(r, e):
                m = r ** 8
                x = (pow(2, e, m) + 1) % m
                k = 0
                while x % r == 0 and k < 8:
                    x //= r; k += 1
                return k
            if val(p, M) == val(q, M) and val(p, c) == val(q, c):
                fails += 1
print(f"same-order pairs checked (p<3000): {pairs}, unseparated: {fails}")

print("\n== Fibonacci ==")
def fib_mod(n, m):
    def fd(n):
        if n == 0: return (0, 1)
        a, b = fd(n >> 1)
        c = (a * ((2 * b - a) % m)) % m
        d = (a * a + b * b) % m
        return (d, (c + d) % m) if n & 1 else (c, d)
    return fd(n)[0]

def rank(p):
    a, b, n = 0, 1, 0
    while True:
        a, b, n = b, (a + b) % p, n + 1
        if a == 0: return n

def vf(p, n, k=6):
    x = fib_mod(n, p ** k); j = 0
    while x % p == 0 and j < k:
        x //= p; j += 1
    return j

F31 = fib_mod(31, 10 ** 12)
print("F_31 =", F31, "=", factorint(F31))
print("v_557(F_31*557) =", vf(557, 31 * 557), " v_2417(F_31*557) =", vf(2417, 31 * 557))
byrank = defaultdict(list)
for p in primerange(3, 3000):
    if p == 5: continue
    byrank[rank(p)].append(p)
pairs = fails = 0
for z, ps in byrank.items():
    for p in ps:
        for q in ps:
            if p == q: continue
            pairs += 1
            if vf(p, z * p) - vf(p, z) != 1 or vf(q, z * p) - vf(q, z) != 0:
                fails += 1
print(f"same-rank pairs (p<3000): {pairs}, LTE pattern failures: {fails}")
print("largest same-rank class sizes:", sorted((len(v_) for v_ in byrank.values()), reverse=True)[:5])
