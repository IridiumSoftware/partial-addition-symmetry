from collections import defaultdict
from sympy import factorint, isprime
from sympy.ntheory.modular import crt

N = 4
ps, qs, ms = [], [], []
used = set()

def bad_primes(E_list):
    D = set()
    for a in E_list:
        for b in E_list:
            D.add(a + b)
        D.add(a)
    s = set()
    for d in D:
        s |= set(factorint(d))
    return s

def find_prime(res_mods, avoid):
    mods = [m for _, m in res_mods]; ress = [r for r, _ in res_mods]
    r, M = crt(mods, ress)
    r, M = int(r), int(M)
    t = r if r > 2 else r + M
    while True:
        if isprime(t) and t not in avoid:
            return t
        t += M

for n in range(1, N + 1):
    E_prev = [1] + ms
    avoid = bad_primes(E_prev) | used | {2}
    earlier = ps + qs
    base = [(1, x) for x in earlier]
    p = find_prime(base + [(1, 2 ** (n + 1))], avoid)
    q = find_prime(base + [((2 ** n - 1) % 2 ** (n + 1), 2 ** (n + 1))], avoid | {p})
    ps.append(p); qs.append(q); ms.append(p * q); used |= {p, q}
    print(f"n={n}: p={p}, q={q}, m={p*q}, v2(m+1)={factorint(p*q+1).get(2,0)}")

E = [1] + ms
D = set(E) | {a + b for a in E for b in E}
prof = defaultdict(dict)
for d in D:
    for r, e in factorint(d).items():
        prof[r][d] = e
classes = defaultdict(list)
for r, pr in prof.items():
    classes[tuple(sorted(pr.items()))].append(r)
nonsingle = [c for c in classes.values() if len(c) > 1]
print("non-singleton profile classes:", nonsingle)
print("expected pairs:", list(zip(ps, qs)))
