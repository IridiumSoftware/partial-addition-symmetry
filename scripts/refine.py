"""Exact constrained group H_E for finite E, using colour refinement to
restrict each prime's possible images, then backtracking.

Structure (preserved by every phi in G_E): primes dividing D = E u (E+E),
elements of D, exponent-labelled prime-element incidences, membership in E,
and the addition triples (a, b, a+b) with a, b in E."""
from collections import defaultdict
from sympy import factorint

FAC = {}
def fac(n):
    if n not in FAC:
        FAC[n] = factorint(n)
    return FAC[n]

def structure(E):
    E = sorted(set(E))
    Es = set(E)
    triples = [(a, b, a + b) for i, a in enumerate(E) for b in E[i:]]
    D = sorted(Es | {c for _, _, c in triples})
    P = sorted({p for d in D for p in fac(d)})
    return E, Es, triples, D, P

def refine(E, Es, triples, D, P, full=False):
    """Stable colouring. Returns the colours of the primes; with full=True,
    the whole colouring, keyed ('p', p) for primes and ('n', d) for d in D."""
    inc = {d: fac(d) for d in D}
    by_prime = defaultdict(list)
    for d in D:
        for p, e in inc[d].items():
            by_prime[p].append((d, e))
    as_summand = defaultdict(list); as_sum = defaultdict(list)
    for a, b, c in triples:
        as_summand[a].append((b, c)); as_summand[b].append((a, c))
        as_sum[c].append((a, b))
    col = {('n', d): (d in Es,) for d in D}
    col.update({('p', p): ('prime',) for p in P})
    def relabel(sig):
        keys = sorted(set(sig.values()), key=repr)
        idx = {k: i for i, k in enumerate(keys)}
        return {k: idx[v] for k, v in sig.items()}
    col = relabel(col)
    ncls = len(set(col.values()))
    while True:
        sig = {}
        for d in D:
            sig[('n', d)] = (
                col[('n', d)],
                tuple(sorted((col[('p', p)], e) for p, e in inc[d].items())),
                tuple(sorted((col[('n', o)], col[('n', c)]) for o, c in as_summand[d])),
                tuple(sorted(tuple(sorted((col[('n', a)], col[('n', b)]))) for a, b in as_sum[d])),
            )
        for p in P:
            sig[('p', p)] = (col[('p', p)],
                             tuple(sorted((col[('n', d)], e) for d, e in by_prime[p])))
        new = relabel(sig)
        k = len(set(new.values()))
        col = new
        if k == ncls:
            break
        ncls = k
    if full:
        return col
    return {p: col[('p', p)] for p in P}

def solve(E, cap=20000):
    E, Es, triples, D, P = structure(E)
    pc = refine(E, Es, triples, D, P)
    cls = defaultdict(list)
    for p, c in pc.items():
        cls[c].append(p)
    order = sorted(P, key=lambda p: (len(cls[pc[p]]), p))
    pos = {p: i for i, p in enumerate(order)}
    def need(ns):
        return max(pos[p] for n in ns for p in fac(n)) if any(fac(n) for n in ns) else -1
    cons = defaultdict(list)
    for a in E:
        if a > 1:
            cons[need([a])].append(('in', a))
    for a, b, c in triples:
        cons[need([a, b, c])].append(('add', a, b))
    s, used, out = {}, set(), []
    def phi(n):
        r = 1
        for p, e in fac(n).items():
            r *= s[p] ** e
        return r
    def rec(i):
        if len(out) >= cap:
            return
        if i == len(order):
            out.append(dict(s)); return
        p = order[i]
        for q in cls[pc[p]]:
            if q in used:
                continue
            s[p] = q; used.add(q)
            ok = True
            for c in cons[i]:
                if c[0] == 'in':
                    if phi(c[1]) not in Es:
                        ok = False; break
                elif phi(c[1] + c[2]) != phi(c[1]) + phi(c[2]):
                    ok = False; break
            if ok:
                rec(i + 1)
            used.discard(q); del s[p]
    rec(0)
    pinned = [p for p in P if all(g[p] == p for g in out)]
    return {'P': P, 'H': out, 'size': len(out), 'capped': len(out) >= cap,
            'pinned': pinned, 'classes': [v for v in cls.values() if len(v) > 1]}

if __name__ == '__main__':
    tests = {(3,): 1, (3, 5): 2, (21, 55): 8, (5, 6, 7): 2, (3, 7, 19): 6,
             (99, 147, 847): 3, (147, 2527, 10051, 207): 4,
             (13467, 4920547, 36500719, 1850047, 639): 5}
    for E, want in tests.items():
        r = solve(E)
        print(E, '|H| =', r['size'], 'expected', want, 'OK' if r['size'] == want else 'MISMATCH')
