import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from freiman import A, gtype
from itertools import combinations
from math import gcd
from functools import reduce
NAMES = {(3,(1,3,3)):'Z3',(4,(1,2,4,4)):'Z4',(5,(1,5,5,5,5)):'Z5',(8,(1,2,2,2,2,2,4,4)):'D4',
         (6,(1,2,3,3,6,6)):'Z6',(6,(1,2,2,2,3,3)):'S3',(7,(1,)+(7,)*6):'Z7',(8,(1,2,4,4,4,4,4,4)):'Q8'}
k, N = int(sys.argv[1]), int(sys.argv[2])
found = {}
t0 = time.time()
for top in range(k - 1, N + 1):
    for mid in combinations(range(1, top), k - 2):
        S = (0,) + mid + (top,)
        if reduce(gcd, S) != 1: continue
        if S[::-1] < tuple(top - x for x in S): pass
        G = A(S)
        name = NAMES.get(gtype(G))
        if name in ('Z4', 'Z5', 'D4', 'Z6', 'Z7', 'Q8', 'Z3'):
            m = len({a + b for a in S for b in S})
            found.setdefault(name, []).append((top, m, S))
for name, L in found.items():
    L.sort()
    print(name, len(L), 'first:', L[:3], flush=True)
print('time', round(time.time() - t0), file=sys.stderr)
