"""T1, strong form (C68): sanity checks for the proof in drafts/2026-12-28-T1-strong.md.

Sanity checks only, not evidence for the asymptotic statement. At small N the explicit
bound of the draft is far above 1, and nothing here bears on its constants.

For seeded uniformly random k-subsets E of [1, N]:
  (a) does refine.refine separate E (C46d)?
  (b) L1: is every prime r <= y alone in its stable colour class among primes? Do the
      invariants A_p = #{a in E : p | a} (the draft's L1) and deg p = #{d in D : p | d}
      (the pre-registered first candidate) separate the primes r <= y from every other prime?
      L3: are the residue counts N_q(0..q-1) pairwise distinct for every q in Q, the maximal
      prime powers <= y?
  (c) L2 and L4: is S_q(a) (entries of as_summand[a] whose sum is divisible by q) constant on
      the stable colour classes of E, and equal to N_q(-a mod q) + [q | 2a]? Is v_r constant
      on the colour classes of D? Does the residue readout plus CRT give back a?
y = y(N) is the least integer with lcm(1..y) >= N.

Run from scripts/:  python t1_strong.py      (writes results/t1_strong.json)
"""
import json
import math
import os
import random
from collections import defaultdict

import refine
from refine import structure
from pinning import commit_info

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 't1_strong.json')
SEED = 2026122802
TRIALS = 20
GRID = {
    10 ** 3: [2, 3, 4, 5, 10, 20, 50, 100, 200, 400, 700, 900, 990],
    10 ** 4: [2, 3, 4, 5, 10, 20, 50, 100, 200, 400, 800],
    10 ** 5: [2, 3, 4, 5, 10, 20, 50, 100, 200, 400],
}
FAST = {10 ** 3: [5, 20, 100]}          # rerun by the fast test
EDGE_FULL = [10, 30, 60, 100]            # E = [1, N]: k = N, outside the claim


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[:2] = b'\x00\x00'
    for i in range(2, math.isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def prefill(M):
    """Fill refine.FAC for 1..M from a smallest-prime-factor sieve (same values as factorint)."""
    spf = list(range(M + 1))
    for i in range(2, math.isqrt(M) + 1):
        if spf[i] == i:
            for j in range(i * i, M + 1, i):
                if spf[j] == j:
                    spf[j] = i
    for n in range(1, M + 1):
        if n in refine.FAC:
            continue
        f, m = {}, n
        while m > 1:
            p = spf[m]
            f[p] = f.get(p, 0) + 1
            m //= p
        refine.FAC[n] = f


def y_of(N):
    y, L = 1, 1
    while L < N:
        y += 1
        L = L * y // math.gcd(L, y)
    return y


def moduli(y):
    out = []
    for r in primes_upto(y):
        q = r
        while q * r <= y:
            q *= r
        out.append((r, q))
    return out


def vp(n, p):
    return refine.FAC[n].get(p, 0) if n in refine.FAC else refine.fac(n).get(p, 0)


def check_set(E, N):
    E, Es, triples, D, P = structure(E)
    col = refine.refine(E, Es, triples, D, P, full=True)
    k = len(E)
    y = y_of(N)
    Qs = moduli(y)
    small = [r for r, _ in Qs]
    separated = len({col[('n', a)] for a in E}) == k

    pcls = defaultdict(list)
    for p in P:
        pcls[col[('p', p)]].append(p)
    iso = {r: (r in P and len(pcls[col[('p', r)]]) == 1) for r in small}

    A = {p: sum(1 for a in E if a % p == 0) for p in P}
    deg = {p: sum(1 for d in D if d % p == 0) for p in P}

    def separates(inv):
        for r in small:
            if r not in inv:
                return False
            if any(p != r and inv[p] == inv[r] for p in P):
                return False
        return True
    A_order = all(r in A and all(A[r] > A[p] for p in P if p > r) for r in small)

    counts = {q: [0] * q for _, q in Qs}
    for a in E:
        for _, q in Qs:
            counts[q][a % q] += 1
    inj = {q: len(set(c)) == q for q, c in counts.items()}

    # L2 against the code: S_q(a) from as_summand, built exactly as refine builds it
    as_summand = defaultdict(list)
    for a, b, c in triples:
        as_summand[a].append((b, c)); as_summand[b].append((a, c))
    S = {(a, q): sum(1 for _, c in as_summand[a] if c % q == 0) for a in E for _, q in Qs}
    l2_formula = all(S[(a, q)] == counts[q][(-a) % q] + (2 * a % q == 0) for a in E for _, q in Qs)
    # L2 as a colour invariant: S_q and v_r constant on stable classes (for isolated r)
    ncls = defaultdict(list)
    for d in D:
        ncls[col[('n', d)]].append(d)
    l2_invariant = True
    for r, q in Qs:
        if not iso[r]:
            continue
        for members in ncls.values():
            if len({vp(d, r) for d in members}) > 1:
                l2_invariant = False
            Em = [a for a in members if a in Es]
            if len({S[(a, q)] for a in Em}) > 1:
                l2_invariant = False
    # per-modulus readout: where r is isolated and N_q is injective, the residue read from
    # S_q(a) minus the correction [q | 2a] (taken from v_r(a)) must be a mod q
    def read(a, r, q):
        jr = round(math.log(q, r))
        corr = int(vp(a, r) >= (jr if r > 2 else jr - 1))
        c = S[(a, q)] - corr
        js = [j for j in range(q) if counts[q][j] == c]
        return (-js[0]) % q if len(js) == 1 else None
    usable = [(r, q) for r, q in Qs if iso[r] and inj[q]]
    per_mod = sum(1 for a in E for r, q in usable if read(a, r, q) == a % q)
    per_mod_total = len(E) * len(usable)
    # L4 readout
    readout = None
    if all(iso.values()) and all(inj.values()):
        inv = {q: {c: j for j, c in enumerate(counts[q])} for _, q in Qs}
        ok = 0
        for a in E:
            res, mod = 0, 1
            for r, q in Qs:
                # [q | 2a], read from v_r(a): r odd, v_r(a) >= j_r; r = 2, v_2(a) >= j_2 - 1
                jr = round(math.log(q, r))
                corr = int(vp(a, r) >= (jr if r > 2 else jr - 1))
                j = inv[q][S[(a, q)] - corr]
                aq = (-j) % q
                # CRT step
                t = ((aq - res) * pow(mod, -1, q)) % q
                res, mod = res + mod * t, mod * q
            res %= mod
            ok += res == a % mod      # mod = lcm(1..y) >= N >= a, so this pins a
        readout = ok
    return {
        'k': k, 'separated': separated,
        'all r <= y isolated': all(iso.values()),
        'A separates': separates(A), 'A order (A_r > A_p for p > r)': A_order,
        'deg separates': separates(deg),
        'L3 injective': all(inj.values()),
        'L2 formula': l2_formula, 'L2 colour invariant': l2_invariant,
        'readout ok': readout,
        'per-modulus readouts': per_mod_total, 'per-modulus readouts correct': per_mod,
        'usable moduli': len(usable), 'moduli': len(Qs),
    }


def run(grid, seed=SEED, trials=TRIALS):
    rng = random.Random(seed)
    rows = []
    for N in sorted(grid):
        prefill(2 * N)
        for k in grid[N]:
            agg = defaultdict(int)
            for _ in range(trials):
                E = rng.sample(range(1, N + 1), k)
                r = check_set(E, N)
                for key, v in r.items():
                    if key == 'k':
                        continue
                    if key in ('per-modulus readouts', 'per-modulus readouts correct'):
                        agg[key] += v
                        continue
                    if key in ('usable moduli', 'moduli'):
                        agg['all moduli usable'] += r['usable moduli'] == r['moduli'] if key == 'moduli' else 0
                        continue
                    if key == 'readout ok':
                        agg['readout attempted'] += v is not None
                        agg['readout all correct'] += v == k
                    else:
                        agg[key] += bool(v)
            rows.append({'N': N, 'k': k, 'y': y_of(N), 'trials': trials, **dict(agg)})
    return rows


def edge_cases():
    out = []
    for N in EDGE_FULL:
        prefill(2 * N)
        r = check_set(list(range(1, N + 1)), N)
        out.append({'E': f'[1, {N}]', **r})
    # 1 in E, and all-even sets, at N = 1000, k = 200
    rng = random.Random(SEED + 1)
    prefill(2000)
    E = [1] + rng.sample(range(2, 1001), 199)
    out.append({'E': '1 in E, N = 1000, k = 200', **check_set(E, 1000)})
    E = rng.sample(range(2, 1001, 2), 200)
    out.append({'E': 'all even, N = 1000, k = 200 (not uniform; L3 fails at q = 2 by design)', **check_set(E, 1000)})
    return out


def threshold(rows):
    """Per N: the least k in the grid from which at least 90% of the trials are separated."""
    out = {}
    for N in sorted({r['N'] for r in rows}):
        rs = sorted((r for r in rows if r['N'] == N), key=lambda r: r['k'])
        t = None
        for i, r in enumerate(rs):
            if all(s['separated'] >= 0.9 * s['trials'] for s in rs[i:]):
                t = r['k']; break
        out[str(N)] = t
    return out


def log_lcm(y):
    return sum(math.log(q) for _, q in moduli(y))


def bound(logN, k, Nk_over_N, y=None):
    """The draft's explicit bound on P(E fails C46d), as a function of log N, k and
    kappa = k (N - k) / N.  y is the least integer with lcm(1..y) >= N."""
    if y is None:
        y = 2
        while log_lcm(y) < logN:
            y += 1
    kap = Nk_over_N
    piy = len(primes_upto(y))
    e1 = (16 * math.log(y) + 32 * math.e ** 2) * y ** 2 * (y + 1) ** 2 / kap \
        + math.exp(logN - kap / (2 * y))
    e3 = piy * (y ** 2.5 / math.sqrt(2 * kap) + 8 * y ** 3 / kap)
    return {'y': y, 'eps1': e1, 'eps3': e3, 'total': e1 + e3}


def inequality_checks():
    """Finite checks of the elementary inequalities the proof uses."""
    out = {}
    # max binomial(H, 1/2) mass <= 1/sqrt(H + 1)
    out['binomial max mass <= 1/sqrt(H+1), H <= 2000'] = all(
        math.comb(H, H // 2) / 2 ** H <= 1 / math.sqrt(H + 1) for H in range(0, 2001))
    # rho = (k-1)(N-k-1) N (N-1) / (k (N-k) (N-2)(N-3)) <= 1 + 8/N for N >= 7
    ok = True
    for N in range(7, 400):
        for k in range(2, N - 1):
            rho = (k - 1) * (N - k - 1) * N * (N - 1) / (k * (N - k) * (N - 2) * (N - 3))
            ok &= rho <= 1 + 8 / N
    out['rho <= 1 + 8/N, 7 <= N < 400'] = ok
    # lcm(1..2m) >= 4^m / 3, and y(N) <= log2(3N) + 2
    L, ok = 1, True
    for n in range(1, 401):
        L = L * n // math.gcd(L, n)
        if n % 2 == 0:
            ok &= 3 * L >= 4 ** (n // 2)
    out['lcm(1..2m) >= 4^m/3, m <= 200'] = ok
    out['y(N) <= log2(3N) + 2, N = 2..10^5'] = all(
        y_of(N) <= math.log2(3 * N) + 2 for N in list(range(2, 2000)) + [10 ** e for e in range(4, 6)])
    return out


def bound_table():
    rows = []
    for e in (4, 5, 10, 20, 30, 40, 50, 60, 80, 100):
        logN = e * math.log(10)
        b = bound(logN, None, math.exp(logN) / 4)        # k = N/2, kappa = N/4
        rows.append({'N': f'10^{e}', 'k': 'N/2', **b})
    # k = (log N)^8, delta = 1/2 (kappa >= k/2)
    for e in (10, 20, 50, 100, 200, 400, 1000):
        logN = e * math.log(10)
        k = logN ** 8
        b = bound(logN, k, k / 2)
        rows.append({'N': f'10^{e}', 'k': '(ln N)^8, kappa = k/2', **b})
    return rows


def main(grid=GRID):
    commit, dirty = commit_info()
    rows = run(grid)
    data = {
        'claim': 'C68', 'draft': 'drafts/2026-12-28-T1-strong.md',
        'commit': commit, 'dirty': dirty,
        'note': 'sanity checks only, not evidence for the asymptotic statement; '
                'the explicit bound is far above 1 at these N',
        'parameters': {'seed': SEED, 'trials per (N, k)': TRIALS,
                       'grid': {str(N): ks for N, ks in grid.items()},
                       'edge cases': 'E = [1, N] for N in %s; 1 in E; all even' % EDGE_FULL},
        'rows': rows,
        'fast rows': run(FAST),
        'separation typical from k (>= 90% of trials, grid values)': threshold(rows),
        'edge cases': edge_cases(),
        'inequalities': inequality_checks(),
        'bound table': bound_table(),
    }
    with open(RESULTS, 'w') as fh:
        json.dump(data, fh, indent=1)
    for r in rows:
        print(r)
    print(data['separation typical from k (>= 90% of trials, grid values)'])
    for r in data['edge cases']:
        print(r)
    print(data['inequalities'])
    for r in data['bound table']:
        print(r)


if __name__ == '__main__':
    main()
