import numpy as np, time, itertools
from sympy import primerange
from fastH import H_elements, order
LIM = 2 * 160**3 + 10
spf = np.zeros(LIM, dtype=np.int32)
for p in range(2, int(LIM**0.5) + 1):
    if spf[p] == 0:
        m = spf[p*p::p]; m[m == 0] = p; spf[p*p::p] = m
idx = np.nonzero(spf == 0)[0]; spf[idx] = idx
def fac(n):
    f = {}
    while n > 1:
        p = int(spf[n]); f[p] = f.get(p, 0) + 1; n //= p
    return f
ps = list(primerange(3, 160))
t0 = time.time(); tested = 0; hits = []
for combo in itertools.permutations(ps, 4):
    if combo[0] != min(combo): continue     # one rep per rotation
    V = set(combo)
    E = [combo[i] * combo[(i+1) % 4]**2 for i in range(4)]
    ok = True; newp = set()
    for i in range(4):
        for j in range(i+1, 4):
            f = fac(E[i] + E[j])
            new = [p for p in f if p not in V and p != 2]
            if len(new) != 1 or f[new[0]] != 1 or new[0] in newp:
                ok = False; break
            newp.add(new[0])
        if not ok: break
    if not ok: continue
    tested += 1
    P, G = H_elements(set(E))
    if len(G) == 4 and 4 in {order(g) for g in G}:
        hits.append((combo, E)); print("Z/4 HIT", combo, E, f"{time.time()-t0:.0f}s", flush=True)
        if len(hits) >= 3: break
print(f"passed filter: {tested}, Z/4 hits: {len(hits)}, {time.time()-t0:.0f}s")
