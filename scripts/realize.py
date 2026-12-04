"""Exact H_E for finite E: permutations of P(E) (primes dividing E ∪ (E+E))
with phi(E) = E and phi additive on E. By Lemma 4, G_E = H_E x Sym(rest)."""
import sys
from itertools import combinations
from math import factorial
from sympy import factorint

FAC = {}
def fac(n):
    if n not in FAC:
        FAC[n] = factorint(n)
    return FAC[n]

def H(E):
    E = sorted(E); Es = set(E)
    D = set(E) | {a + b for a in E for b in E}
    P = sorted({p for d in D for p in fac(d)})
    # order: primes of E first (strong constraint phi(a) in E), then the rest
    pe = sorted({p for a in E for p in fac(a)})
    order = pe + [p for p in P if p not in pe]
    pairs = [(a, b) for i, a in enumerate(E) for b in E[i:]]
    # constraints keyed by the last prime (in `order`) they need
    pos = {p: i for i, p in enumerate(order)}
    def need(ns):
        ps = {p for n in ns for p in fac(n)}
        return max((pos[p] for p in ps), default=-1)
    cons = [[] for _ in order]
    for a in E:
        k = need([a])
        if k >= 0: cons[k].append(('in', a))
    for a, b in pairs:
        cons[need([a, b, a + b])].append(('add', a, b))
    out = []
    s = {}
    used = set()
    def phi(n):
        r = 1
        for p, e in fac(n).items():
            r *= s[p] ** e
        return r
    def rec(i):
        if i == len(order):
            out.append(dict(s)); return
        p = order[i]
        for q in P:
            if q in used: continue
            s[p] = q; used.add(q)
            ok = True
            for c in cons[i]:
                if c[0] == 'in':
                    if phi(c[1]) not in Es: ok = False; break
                else:
                    a, b = c[1], c[2]
                    if phi(a + b) != phi(a) + phi(b): ok = False; break
            if ok: rec(i + 1)
            used.discard(q); del s[p]
    rec(0)
    return P, out

def orbits(P, G):
    seen = set(); orbs = []
    for p in P:
        if p in seen: continue
        o = {p}; frontier = [p]
        while frontier:
            x = frontier.pop()
            for g in G:
                y = g[x]
                if y not in o: o.add(y); frontier.append(y)
        seen |= o
        if len(o) > 1: orbs.append(sorted(o))
    return orbs

def describe(E):
    P, G = H(E)
    orbs = orbits(P, G)
    young = 1
    for o in orbs: young *= factorial(len(o))
    return len(G), orbs, young

# sanity
for E in [{3}, {3, 5}, {21, 55}, {1, 2, 3}]:
    print(sorted(E), "|H| =", describe(E)[0], "orbits", describe(E)[1])

M = int(sys.argv[1]) if len(sys.argv) > 1 else 50
best = {}
for k in (2, 3):
    for E in combinations(range(1, M + 1), k):
        n, orbs, young = describe(set(E))
        if n > 1 and n < young:
            key = n
            if key not in best or max(E) < max(best[key][0]):
                best[key] = (E, orbs, young)
print("\nnon-Young H_E (|H| < product of orbit factorials), smallest max element per order:")
for n in sorted(best):
    E, orbs, young = best[n]
    print(f"|H|={n}: E={E}, orbits={orbs}, Young bound={young}")
odd = [n for n in best if n % 2 == 1]
print("odd orders found:", odd)
