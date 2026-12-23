"""C46 against graph sets with controlled sums (claims C60 onward).

Draft and pre-registration: drafts/2026-12-22-C46-controlled-sums.md.

X = C3 + C_k (k = 3, 4, 5), p an injective labelling of its vertices by odd
primes, E = {p_u p_v : uv an edge}. Shape (e = f = 1 here, forced, see draft):
  adjacent edges uv, vw:  p_u + p_w = 2 q            q  an odd prime
  disjoint edges uv, xy:  p_u p_v + p_x p_y = 2 q'   q' an odd prime
  all q, q' distinct and not vertex primes; `relaxed` allows exactly the
  coincidences forced by two vertices with two common neighbours (C4).

The search (`search`) uses a sieve. The check (`verify_shape`) does not: it
factorises every element of D with sympy. `analyse` compares refine.refine with
the orbits of H_E from fastH.H_elements (and brute.H), which do not use
refinement.

Run from scripts/:  python controlled.py [k ...]   (writes results/controlled.json)
"""
import json
import os
import random
import subprocess
import sys
import time
from collections import defaultdict
from itertools import combinations

import numpy as np
from sympy import factorint

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 'controlled.json')
SEED = 20261222


# --- graphs ------------------------------------------------------------------

def cycle(k, start=0):
    return [(start + i, start + (i + 1) % k) for i in range(k)]

def graph(k):
    """C3 on vertices 0..2, C_k on 3..k+2."""
    return cycle(3) + cycle(k, 3)

def edge_pairs(X):
    """Pairs of distinct edges: ('adj', (u, v, w)) with middle v, or ('non', (e1, e2))."""
    out = []
    for e1, e2 in combinations(X, 2):
        s = set(e1) & set(e2)
        if s:
            (v,) = s
            u, = set(e1) - s
            w, = set(e2) - s
            out.append(('adj', (e1, e2), (u, v, w)))
        else:
            out.append(('non', (e1, e2), None))
    return out


# --- the independent check: factorise every element of D ---------------------

def verify_shape(X, lab, relaxed=False):
    """lab: vertex -> prime. Checks the shape from sympy factorisations only.
    Returns (ok, report)."""
    vp = [lab[v] for v in sorted(lab)]
    bad = []
    if len(set(vp)) != len(vp) or any(len(factorint(p)) != 1 or p % 2 == 0 or
                                      sum(factorint(p).values()) != 1 for p in vp):
        bad.append('vertex labels not distinct odd primes')
    E = {}
    for u, v in X:
        E[(u, v)] = lab[u] * lab[v]
    if len(set(E.values())) != len(E):
        bad.append('elements of E not distinct')
    news = defaultdict(list)          # new prime -> list of (kind, pair key)
    es, fs = set(), set()
    for kind, (e1, e2), uvw in edge_pairs(X):
        s = E[e1] + E[e2]
        F = factorint(s)
        two = F.pop(2, 0)
        if kind == 'adj':
            u, v, w = uvw
            es.add(two)
            if F.get(lab[v]) != 1:
                bad.append(f'adjacent sum {s}: middle prime {lab[v]} not to exponent 1')
                continue
            F.pop(lab[v])
            if len(F) != 1 or list(F.values()) != [1]:
                bad.append(f'adjacent sum {s} = 2^{two} * {lab[v]} * {F}: not one new prime')
                continue
            (q,) = F
            news[q].append(('adj', frozenset((u, w))))
        else:
            fs.add(two)
            if len(F) != 1 or list(F.values()) != [1]:
                bad.append(f'disjoint sum {s} = 2^{two} * {F}: not one new prime')
                continue
            (q,) = F
            news[q].append(('non', frozenset((e1, e2))))
    if len(es) > 1:
        bad.append(f'e not uniform: {sorted(es)}')
    if len(fs) > 1:
        bad.append(f'f not uniform: {sorted(fs)}')
    for q, uses in news.items():
        if q in vp:
            bad.append(f'new prime {q} is a vertex prime')
        if len(uses) > 1:
            forced = relaxed and all(k == 'adj' for k, _ in uses) and len({w for _, w in uses}) == 1
            if not forced:
                bad.append(f'new prime {q} occurs in {len(uses)} sums: {uses}')
    # doubles 2a: a odd squarefree with two prime factors, so 2a = 2 p_u p_v
    for (u, v), a in E.items():
        if factorint(2 * a) != {2: 1, lab[u]: 1, lab[v]: 1}:
            bad.append(f'2*{a} does not factor as 2*{lab[u]}*{lab[v]}')
    rep = {'e': sorted(es), 'f': sorted(fs), 'new primes': len(news),
           'shared new primes': sorted(q for q, u in news.items() if len(u) > 1),
           'failures': bad}
    return not bad, rep


# --- the search (sieve-based) --------------------------------------------------

def sieve(M):
    s = np.ones(M + 1, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for i in range(3, int(M ** 0.5) + 1, 2):
        if s[i]:
            s[i * i::2 * i] = False
    return s

class Searcher:
    """Labellings of C3 + C_k with the shape, odd vertex primes below N, e = f = 1."""

    def __init__(self, N):
        self.N = N
        self.isp = sieve(N * N)
        self.P = np.array([p for p in range(3, N) if self.isp[p]], dtype=np.int64)
        P = self.P
        # 'A-graph': pairs with (x + y) = 2 * odd prime
        self.nbr = {}
        for x in P:
            s = x + P
            m = (s % 4 == 2) & self.isp[s // 2] & (P != x)
            self.nbr[int(x)] = P[m]
        ea, eb = [], []
        for x in P:
            ys = self.nbr[int(x)]
            ys = ys[ys > x]
            ea.append(np.full(len(ys), x)); eb.append(ys)
        self.EA = np.concatenate(ea); self.EB = np.concatenate(eb)
        self.EP = self.EA * self.EB

    def good(self, s):
        """s: array of sums; True where s = 2 * odd prime."""
        return (s % 4 == 2) & self.isp[s // 2]

    def cycles(self, k, rng, cap, deadline):
        """Labellings c of C_k (vertex i <-> c[i]) meeting all internal conditions.
        c[0] is the least label (rotations); reflections removed at the end."""
        V = list(range(k))
        X = cycle(k)
        nb = {v: [w for e in X for w in e if v in e and w != v] for v in V}
        dist2 = {v: {w for x in nb[v] for w in nb[x] if w != v} for v in V}
        # order: follow distance-2 partners so every vertex after the second has one
        order = [0]
        while len(order) < k:
            rest = [v for v in V if v not in order]
            rest.sort(key=lambda v: (-len(dist2[v] & set(order)), v))
            order.append(rest[0])
        pos = {v: i for i, v in enumerate(order)}
        plans = []
        for j, v in enumerate(order):
            done = set(order[:j])
            adj = sorted(dist2[v] & done)
            new_edges = [w for w in nb[v] if w in done]
            old_edges = [e for e in X if set(e) <= done]
            dis = [(w, e) for w in new_edges for e in old_edges if not ({v, w} & set(e))]
            plans.append((v, adj, new_edges, dis))
        P0 = list(self.P)
        rng.shuffle(P0)
        out, lab = [], {}

        def rec(j):
            if len(out) >= cap or time.time() > deadline:
                return
            if j == k:
                c = tuple(lab[v] for v in V)
                # canonical under reflection fixing vertex 0
                if c[1] < c[-1] or k < 3:
                    out.append(c)
                return
            v, adj, new_edges, dis = plans[j]
            if adj:
                cand = self.nbr[lab[adj[0]]]
                for a in adj[1:]:
                    cand = np.intersect1d(cand, self.nbr[lab[a]], assume_unique=True)
            else:
                cand = self.P
            cand = cand[cand > lab[0]]
            used = np.array(list(lab.values()), dtype=np.int64)
            cand = cand[~np.isin(cand, used)]
            for w, e in dis:
                if not len(cand):
                    break
                s = cand * lab[w] + lab[e[0]] * lab[e[1]]
                cand = cand[self.good(s)]
            for x in cand:
                lab[v] = int(x)
                rec(j + 1)
                del lab[v]
                if len(out) >= cap or time.time() > deadline:
                    return

        for x in P0:
            lab[order[0]] = int(x)
            rec(1)
            del lab[order[0]]
            if len(out) >= cap or time.time() > deadline:
                break
        return out, order

    def triangles(self, c):
        """Triangles (a, b, d) whose own sums and cross sums with the cycle c have the shape."""
        k = len(c)
        S = [c[i] * c[(i + 1) % k] for i in range(k)]
        m = ~np.isin(self.EA, c) & ~np.isin(self.EB, c)
        idx = np.nonzero(m)[0]
        for s in S:
            idx = idx[self.good(self.EP[idx] + s)]
            if not len(idx):
                return []
        nb = defaultdict(set)
        for a, b in zip(self.EA[idx], self.EB[idx]):
            nb[int(a)].add(int(b)); nb[int(b)].add(int(a))
        out = []
        for a in sorted(nb):
            for b in sorted(nb[a]):
                if b > a:
                    for d in sorted(nb[a] & nb[b]):
                        if d > b:
                            out.append((a, b, d))
        return out


def search(k, N, seed=SEED, cap=20000, minutes=20, max_sets=3, relaxed=None, searcher=None):
    if relaxed is None:
        relaxed = (k == 4)
    t0 = time.time()
    S = searcher or Searcher(N)
    rng = random.Random(seed)
    cyc, order = S.cycles(k, rng, cap, t0 + 60 * minutes)
    X = graph(k)
    found, rejected = [], 0
    for c in cyc:
        for tri in S.triangles(c):
            lab = {0: tri[0], 1: tri[1], 2: tri[2]}
            lab.update({3 + i: c[i] for i in range(k)})
            ok, rep = verify_shape(X, lab, relaxed)
            if ok:
                found.append(lab)
            else:
                rejected += 1
            if len(found) >= max_sets:
                break
        if len(found) >= max_sets or time.time() > t0 + 60 * minutes:
            break
    secs = time.time() - t0
    return {'k': k, 'N': N, 'relaxed': relaxed, 'seed': seed, 'cycles': len(cyc),
            'cycle cap hit': len(cyc) >= cap, 'time cap hit': secs > 60 * minutes,
            'rejected by verify_shape': rejected, 'found': found, 'seconds': round(secs, 1)}


# --- analysis: refinement versus orbits ------------------------------------------

def E_of(X, lab):
    return sorted(lab[u] * lab[v] for u, v in X)

def analyse(X, lab, use_brute=True):
    from refine import structure, refine
    from fastH import H_elements
    import brute
    from nonpinned import orbits, partition
    E = E_of(X, lab)
    E_, Es, triples, D, P = structure(E)
    col = refine(E_, Es, triples, D, P)
    ref = partition(P, lambda p: col[p])
    Pf, G = H_elements(set(E))
    orb = orbits(Pf, G)
    out = {'E': E, 'labels': {str(v): lab[v] for v in sorted(lab)}, '|P(E)|': len(P),
           'refinement classes': [c for c in ref if len(c) > 1],
           'orbits (fastH)': [c for c in orb if len(c) > 1], '|H_E| (fastH)': len(G),
           'refinement = orbits': ref == orb}
    tri = sorted(lab[v] for v in (0, 1, 2))
    other = sorted(lab[v] for v in lab if v > 2)
    out['triangle primes'] = tri
    out['other cycle primes'] = other
    out['refinement merges triangle and other cycle'] = col[tri[0]] == col[other[0]]
    out['some orbit meets both'] = any(set(o) & set(tri) and set(o) & set(other) for o in orb)
    if use_brute:
        t = time.time()
        Pb, B = brute.H(set(E))
        key = lambda g: tuple(g[p] for p in P)
        out['brute agrees'] = Pb == P and sorted(map(key, B)) == sorted(map(key, G))
        out['brute seconds'] = round(time.time() - t, 1)
    return out


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, cwd=HERE).stdout.strip()

def main(ks, Ns=(500, 1000, 2000, 5000, 10000), **kw):
    runs, analyses = [], []
    for k in ks:
        for N in Ns:
            r = search(k, N, **kw)
            print({x: r[x] for x in r if x != 'found'}, 'found', len(r['found']), flush=True)
            runs.append({x: r[x] for x in r if x != 'found'} | {'found': len(r['found'])})
            for lab in r['found']:
                a = analyse(graph(k), lab)
                a.update({'k': k, 'N': N, 'shape': verify_shape(graph(k), lab, r['relaxed'])[1]})
                print(a, flush=True)
                analyses.append(a)
            if r['found']:
                break
    payload = {'commit': git('rev-parse', 'HEAD'),
               'dirty': bool(git('status', '--porcelain', '--untracked-files=no')),
               'script': 'scripts/controlled.py', 'seed': SEED,
               'parameters': {'ks': list(ks), 'Ns': list(Ns), **kw},
               'runs': runs, 'sets': analyses}
    return payload

if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]] or [3, 4, 5]
    payload = main(ks)
    with open(RESULTS, 'w') as fh:
        json.dump(payload, fh, indent=1)
