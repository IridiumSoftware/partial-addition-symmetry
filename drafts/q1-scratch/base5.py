"""Step 2 in base 5 (vertex 2*5^v, edge 5^u+5^v): is A(S) = Aut(X) for every graph on <= 5 vertices?
A(S) by backtracking: a partial map must preserve every coincidence s+t=u+v among mapped elements, both ways."""
from itertools import combinations, combinations_with_replacement, permutations
import sys

def A(S):
    S = sorted(S); n = len(S); idx = {s: i for i, s in enumerate(S)}
    sums = {}
    for i, j in combinations_with_replacement(range(n), 2):
        sums.setdefault(S[i] + S[j], []).append((i, j))
    # key[i][j] = class id of S[i]+S[j]
    cls = {v: k for k, v in enumerate(sums)}
    key = [[cls[S[i] + S[j]] for j in range(n)] for i in range(n)]
    out = []
    img = [None] * n; used = [False] * n
    def ok(k):
        # pairs (i,j),(a,b) all among 0..k: sum equal iff image sums equal
        for i in range(k + 1):
            for j in range(i, k + 1):
                for a in range(k + 1):
                    for b in range(a, k + 1):
                        if (i == k or j == k or a == k or b == k):
                            if (key[i][j] == key[a][b]) != (key[img[i]][img[j]] == key[img[a]][img[b]]):
                                return False
        return True
    def go(k):
        if k == n:
            out.append(tuple(img)); return
        for t in range(n):
            if not used[t]:
                img[k] = t; used[t] = True
                if ok(k): go(k + 1)
                used[t] = False
        img[k] = None
    go(0)
    return S, out

def check(nv, edges, base, vd, ed):
    S = [vd * base ** v for v in range(nv)] + [ed * base ** u + ed * base ** v for u, v in edges]
    Ss, auts = A(S)
    es = {frozenset(e) for e in edges}
    aut = {p for p in permutations(range(nv)) if {frozenset((p[u], p[v])) for u, v in edges} == es}
    vpos = [Ss.index(vd * base ** v) for v in range(nv)]
    got = sorted(tuple(vpos.index(m[vpos[v]]) if m[vpos[v]] in vpos else -1 for v in range(nv)) for m in auts)
    return got == sorted(aut) and len(auts) == len(aut)

for base, vd, ed in [(9, 4, 2), (5, 2, 1)]:
    bad = tot = 0
    for nv in range(1, 6):
        pairs = list(combinations(range(nv), 2))
        for mask in range(1 << len(pairs)):
            edges = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
            tot += 1
            if not check(nv, edges, base, vd, ed):
                bad += 1; print('FAIL', base, nv, edges)
    print(f'base {base}: {tot} labelled graphs on 1-5 vertices, failures {bad}', flush=True)
# control: a deliberately broken encoding (base 3, digits 2 and 1) must fail somewhere
fails = sum(not check(nv, [p for i, p in enumerate(combinations(range(nv), 2)) if m >> i & 1], 3, 2, 1)
            for nv in range(1, 5) for m in range(1 << (nv * (nv - 1) // 2)))
print('control base 3 failures (should be > 0):', fails)
