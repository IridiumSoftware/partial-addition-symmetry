import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from freiman import A, gtype
from itertools import combinations
from math import gcd
from functools import reduce
k, N = int(sys.argv[1]), int(sys.argv[2])
best = {}
for mid in combinations(range(1, N), k - 2):
    S = (0,) + mid + (N,)
    if reduce(gcd, S) != 1: continue
    G = A(S)
    t = gtype(G)
    m = len({a + b for a in S for b in S})
    if t not in best or m < best[t][0]:
        best[t] = (m, S)
for t, (m, S) in sorted(best.items()):
    print(t, 'distinct sums', m, S)
