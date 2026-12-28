"""T1, weak form (C67): sanity checks for the bound P(E fails S5) <= C k^2 / sqrt(log log N).

Sanity checks only, not evidence for the asymptotic statement (drafts/2026-12-28-T1-weak.md):
  (a) on seeded random k-subsets of [1, N] and edge cases: the S5 multiset of a has
      omega_odd(a) entries; S5 fails only if two elements share omega_odd; S5 sets are
      pinned (pinning.is_pinned) and satisfy C46d;
  (b) an exact sieve of omega on [1, N], N = 10^3 .. 10^6: max_m #{omega = m}/N and
      max_m #{omega_odd = m}/N, next to Durkan's explicit Hardy-Ramanujan inequality
      (arXiv:2310.14760v2, Theorem 1.2) and the bound derived from it in the draft.

Run from scripts/:  python t1_weak.py      (writes results/t1_weak.json)
"""
import json
import math
import os
import random
from itertools import combinations

import numpy as np

from pinning import Ctx, S5, C46d, is_pinned, commit_info, v2
from refine import fac

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 't1_weak.json')
SEED = 2026122801
DRAWS = {(2, 30): 100, (2, 1000): 100, (3, 100): 100, (4, 1000): 100, (5, 1000): 100}
EDGE = [(1, 2), (1, 3), (2, 4), (1, 2, 4, 8), (2, 6, 10), (6, 10, 14), (4, 12, 20),
        (1, 9, 25), (3, 5), (15, 21), (45, 147), (45, 75), (2, 3, 5, 7)]
NS = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
A, B = 1.95, 4.096          # Durkan, Theorem 1.2: valid for real x >= 2, integer k >= 1


def omega_odd(n):
    return sum(1 for p in fac(n) if p != 2)


def s5_key(c, a):
    # the key of pinning.S5, written out
    return (v2(a), tuple(sorted((e, c.deg[p]) for p, e in fac(a).items() if p != 2)))


def check_set(E):
    c = Ctx(E)
    keys = {a: s5_key(c, a) for a in c.E}
    sizes_ok = all(len(keys[a][1]) == omega_odd(a) for a in c.E)
    s5 = S5(c)
    key_collision = len(set(keys.values())) < len(keys)
    omega_collision = any(omega_odd(a) == omega_odd(b) for a, b in combinations(c.E, 2))
    pinned = is_pinned(c)
    return {'E': list(c.E), 'sizes = omega_odd': sizes_ok, 'S5': s5,
            'S5 key collision': key_collision, 'omega_odd collision': omega_collision,
            'pinned': pinned, 'C46d': C46d(c)}


def sample(seed=SEED):
    rng = random.Random(seed)
    sets = []
    for (k, N), n in DRAWS.items():
        sets += [tuple(sorted(rng.sample(range(1, N + 1), k))) for _ in range(n)]
    return sets


def part_a(seed=SEED):
    rows = [check_set(E) for E in sample(seed) + EDGE]
    summary = {
        'sets': len(rows),
        'sizes = omega_odd fails': sum(not r['sizes = omega_odd'] for r in rows),
        'S5 disagrees with its key': sum(r['S5'] == r['S5 key collision'] for r in rows),
        'S5 fails, no omega_odd collision': sum(not r['S5'] and not r['omega_odd collision'] for r in rows),
        'S5 holds, not pinned': sum(r['S5'] and not r['pinned'] for r in rows),
        'S5 holds, not C46d': sum(r['S5'] and not r['C46d'] for r in rows),
        'S5 holds': sum(r['S5'] for r in rows),
        'no omega_odd collision': sum(not r['omega_odd collision'] for r in rows),
        'omega_odd collision, S5 holds': sum(r['S5'] and r['omega_odd collision'] for r in rows),
    }
    return summary, rows


def omega_sieve(N):
    w = np.zeros(N + 1, dtype=np.int8)
    comp = np.zeros(N + 1, dtype=bool)
    for p in range(2, N + 1):
        if not comp[p]:
            comp[p * p::p] = True
            w[p::p] += 1
    return w


def durkan(N, m):
    """Durkan's bound on #{n <= N : omega(n) = m}, m >= 1."""
    L = math.log(math.log(N)) + B
    return A * N / math.log(N) * math.exp((m - 1) * math.log(L) - math.lgamma(m))


def derived_bound(N):
    """max_m #{omega = m}/N <= 1.95 e^4.096 / sqrt(pi (log log N + 4.096)) (the draft, step 4)."""
    return A * math.exp(B) / math.sqrt(math.pi * (math.log(math.log(N)) + B))


def part_b(Ns=NS):
    out = []
    w = omega_sieve(max(Ns))
    for N in Ns:
        ws = w[1:N + 1].astype(np.int64)
        n = np.arange(1, N + 1)
        wodd = ws - (n % 2 == 0)
        cw = np.bincount(ws)
        co = np.bincount(wodd)
        ratios = {m: int(cw[m]) / durkan(N, m) for m in range(1, len(cw)) if cw[m]}
        # exact pair probability for a uniform 2-subset of [1, N]
        pair = (int((co.astype(object) ** 2).sum()) - N) / (N * (N - 1))
        out.append({
            'N': N,
            'counts omega': [int(x) for x in cw],
            'counts omega_odd': [int(x) for x in co],
            'max_m P(omega = m)': int(cw.max()) / N,
            'argmax omega': int(cw.argmax()),
            'max_m P(omega_odd = m)': int(co.max()) / N,
            'P(omega_odd(a) = omega_odd(b)), uniform 2-subset': pair,
            '1/sqrt(log log N)': 1 / math.sqrt(math.log(math.log(N))),
            'derived bound on max_m P(omega = m)': derived_bound(N),
            'max_m count/Durkan bound': max(ratios.values()),
            'Durkan holds for all m': all(r <= 1 for r in ratios.values()),
        })
    return out


def main():
    commit, dirty = commit_info()
    summary, rows = part_a()
    data = {
        'claim': 'C67', 'draft': 'drafts/2026-12-28-T1-weak.md',
        'commit': commit, 'dirty': dirty,
        'note': 'sanity checks only, not evidence for the asymptotic statement',
        'parameters': {'seed': SEED, 'draws (k, N): count': {f'{k},{N}': n for (k, N), n in DRAWS.items()},
                       'edge cases': [list(e) for e in EDGE], 'Ns': NS,
                       'Durkan constants': [A, B]},
        'part a': summary, 'part a rows': rows,
        'part b': part_b(),
    }
    with open(RESULTS, 'w') as fh:
        json.dump(data, fh, indent=1)
    print(json.dumps(summary, indent=1))
    for r in data['part b']:
        print({k: v for k, v in r.items() if not k.startswith('counts')})


if __name__ == '__main__':
    main()
