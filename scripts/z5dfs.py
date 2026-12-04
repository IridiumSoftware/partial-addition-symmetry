"""Directed n-cycle r0->r1->...->r0, E = {r_i * r_{i+1}^2}.
Require: adjacent sum a_i + a_{i+1} = 2^e * r_{i+1} * q (q prime, new),
distance-2 sum a_i + a_{i+2} = 2^f * q' (q' prime, new), same e and f
throughout; all new primes distinct. Then confirm exact H_E = Z/n."""
import sys, time
from sympy import primerange, isprime
from fastH import H_elements, order

n = 5
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 400
ps = list(primerange(3, LIM))

def v2split(x):
    e = 0
    while x % 2 == 0:
        x //= 2; e += 1
    return e, x

def adj_ok(ri, rj, rk):           # a_i = ri rj^2, a_j = rj rk^2
    e, q = v2split(ri * rj + rk * rk)
    return (e, q) if isprime(q) else None

def d2_ok(ri, rj, rk, rl):        # a_i = ri rj^2, a_k = rk rl^2
    e, q = v2split(ri * rj * rj + rk * rl * rl)
    return (e, q) if isprime(q) else None

t0 = time.time(); hits = []; cand = 0
def dfs(cyc):
    global cand
    if len(cyc) == n:
        V = set(cyc); R = lambda i: cyc[i % n]
        adj = [adj_ok(R(i), R(i+1), R(i+2)) for i in range(n)]
        if None in adj or len({e for e, _ in adj}) != 1: return
        d2 = [d2_ok(R(i), R(i+1), R(i+2), R(i+3)) for i in range(n)]
        if None in d2 or len({e for e, _ in d2}) != 1: return
        new = [q for _, q in adj] + [q for _, q in d2]
        if len(set(new)) != len(new) or set(new) & V: return
        cand += 1
        E = {R(i) * R(i+1) ** 2 for i in range(n)}
        P, G = H_elements(E)
        if len(G) == n and n in {order(g) for g in G}:
            hits.append((tuple(cyc), sorted(E)))
            print("Z/%d HIT" % n, tuple(cyc), sorted(E), f"{time.time()-t0:.0f}s", flush=True)
        return
    for p in ps:
        if p in cyc or p < cyc[0]: continue
        c = cyc + [p]
        k = len(c)
        # prune with sums fully determined by the partial path
        if k >= 3 and adj_ok(c[k-3], c[k-2], c[k-1]) is None: continue
        if k >= 4 and d2_ok(c[k-4], c[k-3], c[k-2], c[k-1]) is None: continue
        dfs(c)
        if len(hits) >= 2: return

for r0 in ps:
    dfs([r0])
    if len(hits) >= 2 or time.time() - t0 > 1400: break
print(f"candidates fully checked: {cand}, hits: {len(hits)}, {time.time()-t0:.0f}s")
