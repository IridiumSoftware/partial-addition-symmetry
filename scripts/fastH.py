"""Fast exact |H_E| for finite E: enumerate the action on primes of E,
then extend to primes of sums by matching factorizations (forced except
where a sum has several new primes with equal exponent)."""
from itertools import permutations
from collections import defaultdict
from sympy import factorint

FAC = {}
def fac(n):
    if n not in FAC:
        FAC[n] = factorint(n)
    return FAC[n]

def phi(n, s):
    r = 1
    for p, e in fac(n).items():
        r *= s[p] ** e
    return r

def H_elements(E):
    E = sorted(E); Es = set(E)
    pairs = [(a, b) for i, a in enumerate(E) for b in E[i:]]
    D = set(E) | {a + b for a, b in pairs}
    P = sorted({p for d in D for p in fac(d)})
    V = sorted({p for a in E for p in fac(a)})
    out = []
    for img in permutations(V):
        s = dict(zip(V, img))
        if any(phi(a, s) not in Es for a in E):
            continue
        cons = [(a + b, phi(a, s) + phi(b, s)) for a, b in pairs]
        extend(s, cons, set(s.values()), P, out)
    return P, out

def extend(s, cons, used, P, out):
    # find a constraint with unassigned primes; check fully assigned ones
    for d, t in cons:
        fd, ft = fac(d), fac(t)
        if sorted(fd.values()) != sorted(ft.values()):
            return
        un = [p for p in fd if p not in s]
        if not un:
            if phi(d, s) != t:
                return
            continue
        # assigned primes must land on primes of t with the same exponent
        for p in fd:
            if p in s and ft.get(s[p]) != fd[p]:
                return
        free_targets = defaultdict(list)
        for q, e in ft.items():
            if q not in used:
                free_targets[e].append(q)
        p = un[0]
        for q in free_targets[fd[p]]:
            s[p] = q; used.add(q)
            extend(s, cons, used, P, out)
            used.discard(q); del s[p]
        return
    # all constraints satisfied; primes of P not yet assigned must be fixed? They
    # don't occur, since every prime of P divides some element of D.
    if len(s) == len(P) and set(s.values()) == set(P):
        out.append(dict(s))

def order(g):
    k, cur = 1, dict(g)
    while any(cur[p] != p for p in cur):
        cur = {p: g[cur[p]] for p in cur}; k += 1
    return k

if __name__ == "__main__":
    for E in [{3}, {3, 5}, {21, 55}, {5, 6, 7}, {3, 7, 19}, {99, 147, 847}]:
        P, G = H_elements(E)
        print(sorted(E), "|H| =", len(G))
