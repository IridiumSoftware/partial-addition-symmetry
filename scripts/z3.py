import sys
sys.argv = ["x", "0"]
exec(open("realize.py").read().split("# sanity")[0])
from itertools import permutations
from sympy import primerange, factorint
hits = []
ps = list(primerange(3, 80))
seen = set()
for r1, r2, r3 in permutations(ps, 3):
    key = min((r1, r2, r3), (r2, r3, r1), (r3, r1, r2))
    if key in seen: continue
    seen.add(key)
    E = {r1 * r2**2, r2 * r3**2, r3 * r1**2}
    P, G = H(E)
    if len(G) == 3:
        hits.append((r1, r2, r3, sorted(E), G))
    if len(hits) >= 5: break
print("Z/3 hits:", len(hits))
for r1, r2, r3, E, G in hits[:5]:
    a = sorted(E)
    sums = {x + y: factorint(x + y) for i, x in enumerate(a) for y in a[i+1:]}
    g = [s for s in G if any(k != v for k, v in s.items())][0]
    cyc = {k: v for k, v in g.items() if k != v}
    print(f"r=({r1},{r2},{r3}) E={a}\n  pair sums: {sums}\n  generator moves: {cyc}")
