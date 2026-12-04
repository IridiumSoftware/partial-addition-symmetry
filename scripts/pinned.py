"""Exact set of pinned primes for finite E: a prime is pinned iff no
element of G_E moves it. Uses colour refinement, then for each prime in a
non-singleton colour class searches for one symmetry that moves it."""
from collections import defaultdict
from refine import structure, refine, fac

def pinned_primes(E):
    E, Es, triples, D, P = structure(E)
    if not P:
        return set(), P
    pc = refine(E, Es, triples, D, P)
    cls = defaultdict(list)
    for p, c in pc.items():
        cls[c].append(p)
    cons_all = [('in', a) for a in E if a > 1] + [('add', a, b) for a, b, _ in triples]
    pinned = {p for p in P if len(cls[pc[p]]) == 1}
    # fast path: a single swap (p0 q) that preserves the structure moves p0
    Es_ = Es
    touch = defaultdict(list)
    for c in cons_all:
        ns = [c[1]] if c[0] == 'in' else [c[1], c[2], c[1] + c[2]]
        for p in {p for n in ns for p in fac(n)}:
            touch[p].append(c)
    def swap_ok(p0, q):
        sw = {p0: q, q: p0}
        def ph(n):
            r = 1
            for p, e in fac(n).items():
                r *= sw.get(p, p) ** e
            return r
        for c in touch[p0] + touch[q]:
            if c[0] == 'in':
                if ph(c[1]) not in Es_: return False
            elif ph(c[1] + c[2]) != ph(c[1]) + ph(c[2]): return False
        return True
    movable = set()
    for c in cls.values():
        if len(c) > 1:
            for i, a in enumerate(c):
                for b in c[i+1:]:
                    if (a not in movable or b not in movable) and swap_ok(a, b):
                        movable |= {a, b}
    for p0 in P:
        if p0 in pinned or p0 in movable or len(cls[pc[p0]]) == 1:
            continue
        order = [p0] + sorted((p for p in P if p != p0), key=lambda p: (len(cls[pc[p]]), p))
        pos = {p: i for i, p in enumerate(order)}
        cons = defaultdict(list)
        for c in cons_all:
            ns = [c[1]] if c[0] == 'in' else [c[1], c[2], c[1] + c[2]]
            k = max(pos[p] for n in ns for p in fac(n))
            cons[k].append(c)
        s, used = {}, set()
        def phi(n):
            r = 1
            for p, e in fac(n).items():
                r *= s[p] ** e
            return r
        def rec(i):
            if i == len(order):
                return True
            p = order[i]
            dom = [q for q in cls[pc[p]] if q not in used and not (i == 0 and q == p0)]
            for q in dom:
                s[p] = q; used.add(q)
                ok = all((phi(c[1]) in Es) if c[0] == 'in'
                         else (phi(c[1] + c[2]) == phi(c[1]) + phi(c[2])) for c in cons[i])
                if ok and rec(i + 1):
                    used.discard(q); del s[p]
                    return True
                used.discard(q); del s[p]
            return False
        if not rec(0):
            pinned.add(p0)
    return pinned, P

if __name__ == '__main__':
    from refine import solve
    import random
    random.seed(3)
    # cross-check against full enumeration on small sets
    bad = 0
    for _ in range(150):
        E = random.sample(range(1, 80), random.randint(1, 4))
        r = solve(E)
        if r['capped']:
            continue
        want = set(r['pinned'])
        got, _ = pinned_primes(E)
        if got != want:
            bad += 1; print('MISMATCH', E, sorted(got), sorted(want))
    print('cross-check mismatches:', bad)
