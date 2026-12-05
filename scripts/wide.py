"""Search for automorphisms additive on a finite E, with each prime of D allowed
to map to ANY prime up to a bound, not only to primes dividing elements of D.

brute.py and refine.py only try images inside P(E), so they assume Lemma 4.
This module does not, so the tests can check Lemma 4 instead of assuming it.

- invariant=True searches G_E (phi(E) = E). With bound >= max(D) this is
  exhaustive: phi(E) = E bounds the image of every prime dividing E, and
  phi(a + b) = phi(a) + phi(b) <= max(D) bounds the rest.
- invariant=False searches a truncation of S_E (no phi(E) = E condition);
  images above the bound are not tried.

Returns (P, solutions), where P = primes dividing D and each solution is a
dict p -> image on P. No code runs on import."""
from sympy import factorint, primerange

FAC = {}
def fac(n):
    if n not in FAC:
        FAC[n] = factorint(n)
    return FAC[n]


def search(E, bound, invariant=True):
    E = sorted(set(E)); Es = set(E)
    D = Es | {a + b for a in E for b in E}
    P = sorted({p for d in D for p in fac(d)})
    images = list(primerange(2, bound + 1))
    pe = sorted({p for a in E for p in fac(a)})
    order = ([2] if 2 in P else []) + [p for p in pe if p != 2]
    order += [p for p in P if p not in order]
    pos = {p: i for i, p in enumerate(order)}
    def need(ns):
        return max((pos[p] for n in ns for p in fac(n)), default=-1)
    cons = [[] for _ in order]
    if invariant:
        for a in E:
            k = need([a])
            if k >= 0:
                cons[k].append(('in', a))
    for i, a in enumerate(E):
        for b in E[i:]:
            k = need([a, b, a + b])
            if k >= 0:
                cons[k].append(('add', a, b))
    s, used, out = {}, set(), []
    def phi(n):
        r = 1
        for p, e in fac(n).items():
            r *= s[p] ** e
        return r
    def rec(i):
        if i == len(order):
            out.append(dict(s)); return
        p = order[i]
        for q in images:
            if q in used:
                continue
            s[p] = q; used.add(q)
            if all((phi(c[1]) in Es) if c[0] == 'in' else phi(c[1] + c[2]) == phi(c[1]) + phi(c[2])
                   for c in cons[i]):
                rec(i + 1)
            used.discard(q); del s[p]
    rec(0)
    return P, out
