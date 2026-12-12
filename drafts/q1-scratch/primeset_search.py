"""Random search over sets of k primes below B for H_E of each small group type (repo solver refine.solve)."""
import sys, random, time, json
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
import refine
from sympy import primerange
from math import lcm

def perm_order(h):
    seen = set(); L = 1
    for p in h:
        if p in seen: continue
        c = 0; q = p
        while q not in seen: seen.add(q); q = h[q]; c += 1
        L = lcm(L, c)
    return L

def gtype(H):
    return (len(H), tuple(sorted(perm_order(h) for h in H)))

NAMES = {(1,(1,)):'1',(2,(1,2)):'Z2',(3,(1,3,3)):'Z3',(4,(1,2,4,4)):'Z4',(4,(1,2,2,2)):'V4',(5,(1,5,5,5,5)):'Z5',
         (6,(1,2,3,3,6,6)):'Z6',(6,(1,2,2,2,3,3)):'S3',(8,(1,2,2,2,2,2,4,4)):'D4',(8,(1,2,2,2,2,2,2,2)):'Z2^3',
         (8,(1,2,2,2,4,4,4,4)):'Z2xZ4',(8,(1,2,4,4,4,4,4,4)):'Q8',(7,(1,)+(7,)*6):'Z7',(10,(1,2,2,2,2,2,5,5,5,5)):'D5'}

if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    ks = [int(x) for x in sys.argv[3].split(',')]; B = int(sys.argv[4])
    rng = random.Random(seed); P = list(primerange(3, B))
    best = {}; t0 = time.time(); n = 0
    while time.time() - t0 < secs:
        k = rng.choice(ks); E = sorted(rng.sample(P, k)); n += 1
        r = refine.solve(E, cap=5000)
        if r['capped']: continue
        t = gtype(r['H']); name = NAMES.get(t, str(t[0]))
        key = (max(E), len(E))
        if name not in best or key < (max(best[name]), len(best[name])):
            best[name] = E
    print(json.dumps({'seed': seed, 'trials': n, 'best': best}))
