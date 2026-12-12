"""Small integer sets S with prescribed Freiman group A(S) (order-2 sum automorphisms)."""
from itertools import combinations
import sys

def A(S):
    S = list(S); n = len(S)
    cls = {}
    key = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            key[i][j] = cls.setdefault(S[i] + S[j], len(cls))
    out = []; img = [0]*n; used = [False]*n
    def ok(k):
        a = img
        for i in range(k + 1):
            for j in range(i, k + 1):
                kij = key[i][j]; mij = key[a[i]][a[j]]
                for x in range(k + 1):
                    for y in range(x, k + 1):
                        if i != k and j != k and x != k and y != k: continue
                        if (kij == key[x][y]) != (mij == key[a[x]][a[y]]): return False
        return True
    def go(k):
        if k == n: out.append(tuple(img)); return
        for t in range(n):
            if not used[t]:
                img[k] = t; used[t] = True
                if ok(k): go(k + 1)
                used[t] = False
    go(0)
    return out

def order(p):
    n = len(p); seen = [False]*n; from math import lcm; L = 1
    for i in range(n):
        c = 0; j = i
        while not seen[j]: seen[j] = True; j = p[j]; c += 1
        if c: L = lcm(L, c)
    return L

def gtype(G):
    """crude isomorphism type for small groups: order + sorted element orders."""
    return (len(G), tuple(sorted(order(g) for g in G)))
