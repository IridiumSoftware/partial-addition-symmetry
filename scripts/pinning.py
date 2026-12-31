"""Research question 2, open half: when is a finite E pinned?

Pinned: every phi in G_E fixes E pointwise. This script
  - decides pinned exactly (is_pinned: a search over permutations of E only,
    cross-checked against refine.solve);
  - evaluates the sufficient conditions S1-S6 and C46d of the inventory
    (drafts/2026-12-14-pinning.md; pre-registered there before fitting, except
    rule R3 of S6, added after the first fitting pass), and S7 and S8, added
    after fitting (post hoc);
  - runs them on the fitting set (the C44 exhaustive range) and on the
    held-out sets A (random truncations, C24's design) and B (random 4- and
    5-subsets of [1, 1000]).

Run from scripts/:  python pinning.py      (writes results/pinning.json)
"""
import json
import os
import random
import subprocess
import sys
import time
from collections import Counter, defaultdict

from sympy import primerange

from refine import structure, refine, solve, fac
from nonpinned import exhaustive_small

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 'pinning.json')
SEED_A = 2026121401
SEED_B = 2026121402
SEED_C = 2026121403
RATES = {'1/n^2': lambda n: 1 / n ** 2, '1/n': lambda n: 1 / n, 'n^-0.75': lambda n: n ** -0.75}
NS_A = [10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5]
NMAX_A = 10 ** 5
SAMPLES_A = 30
DRAWS_B = {4: 2000, 5: 2000}
SMALL = list(primerange(2, 100))      # C24's 25 primes below 100


# --- context ------------------------------------------------------------------

class Ctx:
    """Everything the conditions and the exact decision need for one finite E."""
    def __init__(self, E):
        self.E, self.Es, self.triples, self.D, self.P = structure(E)
        self.Ds = set(self.D)
        self.deg = Counter(p for d in self.D for p in fac(d))
        self._col = None

    @property
    def col(self):
        if self._col is None:
            self._col = refine(self.E, self.Es, self.triples, self.D, self.P, full=True)
        return self._col

def v2(n):
    return (n & -n).bit_length() - 1

def pat(n, skip=()):
    """Sorted exponents of the odd primes of n, leaving out the primes in skip.
    (No caller in this file passes skip; S6 computes its unfixed part itself.)"""
    return tuple(sorted(e for p, e in fac(n).items() if p != 2 and p not in skip))

def injective(keys):
    return len(set(keys)) == len(keys)


# --- sufficient conditions (inventory) ----------------------------------------
# S1-S5, rules R1 and R2 of S6, and C46d are as pre-registered. Rule R3 of S6 was
# added after the first fitting pass, and S7 and S8 after fitting (post hoc); see
# the addendum to the pre-registration in the draft.

def F0(c):
    return [a for a in c.E if a & (a - 1) == 0]        # 1 and the powers of 2

def S1(c):
    return injective([v2(a) for a in c.E])

def S2(c):
    return injective([(v2(a), pat(a)) for a in c.E])

def S3(c):
    f = F0(c); fs = set(f)
    return injective([(v2(a), tuple(v2(a + b) for b in f)) for a in c.E if a not in fs])

def S4(c):
    F = set(F0(c))
    changed = True
    while changed:
        changed = False
        for a in c.E:
            if a in F:
                continue
            if any(b in F and a - b in F for b in c.E if b < a) or \
               any(b in F and a + b in F for b in c.E):
                F.add(a); changed = True
    return len(F) == len(c.E)

def S5(c):
    return injective([(v2(a), tuple(sorted((e, c.deg[p]) for p, e in fac(a).items() if p != 2)))
                      for a in c.E])

def S6(c, trace=False, chain=True, all_sums=False, rich=False):
    """chain=False: R1, R2 only (the first implementation, missing S4's rules).
    all_sums=True: S7, post hoc (R1 also uses the multiset over all b in E).
    rich=True (with all_sums=True): S8, post hoc. The data of each sum use
    (v_p, deg p) over unfixed p instead of the exponents alone, and record
    whether the sum lies in E. unf(a) then has the same data for a itself, which
    the addendum's definition of S8 does not mention; it adds nothing, since the
    key's third entry already has (v_p(a), deg p) over unfixed p, and a is always
    in E.
    trace=True: return (passes, fixed elements, fixed primes)."""
    Fp = {2}
    Fe = set(F0(c))
    def unf(n):                       # unfixed part: (pattern, valuations at fixed primes)
        f = fac(n)
        if rich:                      # S8: incidence counts and membership too
            return (tuple(sorted((e, c.deg[p]) for p, e in f.items() if p not in Fp)),
                    tuple(sorted((q, e) for q, e in f.items() if q in Fp)), n in c.Es)
        return (tuple(sorted(e for p, e in f.items() if p not in Fp)),
                tuple(sorted((q, e) for q, e in f.items() if q in Fp)))
    while True:
        before = (len(Fp), len(Fe))
        rest = [a for a in c.E if a not in Fe]
        fixed_E = sorted(Fe)
        key = {a: (unf(a), tuple(unf(a + b) for b in fixed_E),
                   tuple(sorted((e, c.deg[p]) for p, e in fac(a).items() if p not in Fp)),
                   tuple(sorted(unf(a + b) for b in c.E)) if all_sums else ())
               for a in rest}
        cnt = Counter(key.values())
        Fe |= {a for a in rest if cnt[key[a]] == 1}
        if chain:                     # R3: S4's rules
            Fe |= {a for a in c.E if any(b in Fe and (a - b in Fe or a + b in Fe) for b in c.E)}
        fixed_d = set(Fe) | {a + b for a in Fe for b in Fe}
        for d in fixed_d:
            f = {p: e for p, e in fac(d).items() if p not in Fp}
            ce = Counter(f.values())
            Fp |= {p for p, e in f.items() if ce[e] == 1}
        if (len(Fp), len(Fe)) == before:
            break
    if trace:
        return len(Fe) == len(c.E), Fe, Fp
    return len(Fe) == len(c.E)

def C46d(c):
    """C46's proved case: the stable colouring separates the elements of E."""
    return injective([c.col[('n', a)] for a in c.E])

def S6_first(c):
    return S6(c, chain=False)

def S7(c):
    return S6(c, all_sums=True)

def S8(c):
    return S6(c, all_sums=True, rich=True)

CONDITIONS = {'S1': S1, 'S2': S2, 'S3': S3, 'S4': S4, 'S5': S5, 'S6': S6,
              'S6_first': S6_first, 'S7': S7, 'S8': S8, 'C46d': C46d}
PRE_REGISTERED = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'C46d']


# --- exact decision -----------------------------------------------------------

def profiles(c):
    prof = defaultdict(dict)
    for d in c.D:
        for p, e in fac(d).items():
            prof[p][d] = e
    return prof

def sig(n):
    return (v2(n), pat(n))

def find_moving(c, limit=None):
    """A permutation pi of E, not the identity, extending to some phi in G_E,
    or None if there is none (E pinned).

    pi extends iff psi (pi on E, psi(a + b) = pi(a) + pi(b)) is a well-defined
    injective map D -> D, agreeing with pi on E, and the multiset of prime
    profiles d -> v_p(d) is invariant under transport by psi; then sigma maps
    each prime to one whose profile is the transport of its own (draft, Method).
    Pruning only uses invariants of every phi: refinement colours of E and D
    (C46, proved half) and the exponent signature (v_2, odd pattern), as 2 is
    fixed (Lemma 3).

    Recursion depth: rec uses one stack frame per element of free (the elements
    of E that share their refinement colour with another), so about 1,000 such
    elements raise RecursionError at Python's default limit. Running this file
    as a script raises the limit; importing find_moving or is_pinned does not,
    so a caller with such an E must raise it (sys.setrecursionlimit, in a thread
    with a large stack). If refinement separates E, there is no recursion."""
    E, Es, D = c.E, c.Es, c.Ds
    col = c.col
    cls = defaultdict(list)
    for a in E:
        cls[col[('n', a)]].append(a)
    free = [a for a in E if len(cls[col[('n', a)]]) > 1]
    if not free:
        return None
    prof = profiles(c)
    base = Counter(frozenset(v.items()) for v in prof.values())
    pi = {a: a for a in E if a not in free}
    psi, inv = {}, {}
    # fixed elements: their pairwise sums are fixed
    for a in pi:
        for b in pi:
            psi[a + b] = a + b; inv[a + b] = a + b
    for a in pi:
        psi[a] = a; inv[a] = a
    nodes = [0]

    def assign(x, y, log):
        """Set psi(x) = y; False on conflict. Records new keys in log."""
        if x in psi:
            return psi[x] == y
        if y in inv:
            return False
        if col.get(('n', y)) != col[('n', x)] or sig(x) != sig(y):
            return False
        if (x in Es) != (y in Es):
            return False
        if x in Es and x in pi and pi[x] != y:
            return False
        psi[x] = y; inv[y] = x; log.append(x)
        return True

    def undo(log):
        for x in log:
            del inv[psi[x]]; del psi[x]

    def final_ok():
        moved = Counter(frozenset((psi[d], e) for d, e in v.items()) for v in prof.values())
        return moved == base

    fixed_now = set()
    for a0 in free:
        order = [a0] + [a for a in free if a != a0]
        def rec(i):
            nodes[0] += 1
            if limit and nodes[0] > limit:
                raise RuntimeError('search limit')
            if i == len(order):
                return final_ok()
            a = order[i]
            for b in cls[col[('n', a)]]:
                if b in pi.values():
                    continue
                if i == 0 and b == a0:
                    continue
                if a in fixed_now and b != a:
                    continue
                log = []
                pi[a] = b
                ok = assign(a, b, log)
                if ok:
                    for x in list(pi):
                        if not assign(a + x, b + pi[x], log):
                            ok = False; break
                if ok and rec(i + 1):
                    return True
                undo(log); del pi[a]
            return False
        if rec(0):
            return dict(pi)
        fixed_now.add(a0)
    return None

def is_pinned(E, limit=None):
    c = E if isinstance(E, Ctx) else Ctx(E)
    return find_moving(c, limit) is None

def pinned_by_solve(E, cap=20000):
    """Exact via refine.solve, or None when solve hits its cap."""
    try:
        r = solve(E, cap=cap)
    except RecursionError:
        return 'recursion'
    if r['capped']:
        return None
    def phi(n, g):
        out = 1
        for p, e in fac(n).items():
            out *= g[p] ** e
        return out
    return all(phi(a, g) == a for g in r['H'] for a in sorted(set(E)))


# --- candidate criteria (stated in the draft before the held-out runs) ----------

def K1(c):
    """pinned iff C46d"""
    return C46d(c)

def K2(E):
    """E = {a, b}: not pinned iff v_2(a) = v_2(b) and the multiset of
    (v_p(a), v_p(b)) over odd p with v_p(a) != v_p(b) is symmetric."""
    a, b = sorted(set(E))
    if v2(a) != v2(b):
        return True
    fa, fb = fac(a), fac(b)
    pairs = Counter((fa.get(p, 0), fb.get(p, 0)) for p in set(fa) | set(fb)
                    if p != 2 and fa.get(p, 0) != fb.get(p, 0))
    return any(pairs[(x, y)] != pairs[(y, x)] for x, y in pairs)

def K3(c):
    """refinement gives the prime 2 its own colour"""
    if 2 not in c.P:
        return True
    k = c.col[('p', 2)]
    return sum(1 for p in c.P if c.col[('p', p)] == k) == 1


# --- runs ---------------------------------------------------------------------

def commit_info():
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True, cwd=HERE).stdout.strip()
    dirty = bool(subprocess.run(['git', 'status', '--porcelain', '--untracked-files=no'],
                                capture_output=True, text=True, cwd=HERE).stdout.strip())
    return commit, dirty

def evaluate(E, cross_check=True, cap=20000):
    """One finite E: exact pinned, every condition, K1-K3, optional solve cross-check."""
    c = Ctx(E)
    t0 = time.time()
    pinned = is_pinned(c)
    row = {'n': len(c.E), 'pinned': pinned,
           'cond': {k: f(c) for k, f in CONDITIONS.items()}, 'K3': K3(c)}
    if len(c.E) == 2:
        row['K2'] = K2(c.E)
    if cross_check:
        ps = pinned_by_solve(c.E, cap=cap)
        row['solve'] = 'capped' if ps is None else ps
        assert ps in (None, 'recursion') or ps == pinned, (c.E, ps, pinned)
    row['seconds'] = time.time() - t0
    return c, row

def coverage(rows, names):
    """Per condition: pinned sets certified; false positives (must be 0)."""
    pin = [r for r in rows if r['pinned']]
    out = {k: {'certified': sum(r['cond'][k] for r in pin),
               'false_positives': sum(r['cond'][k] for r in rows if not r['pinned'])} for k in names}
    for k in names:
        assert out[k]['false_positives'] == 0, k
    pre = [k for k in PRE_REGISTERED if k != 'C46d']
    out['gap: pinned, no S1-S6'] = sum(1 for r in pin if not any(r['cond'][k] for k in pre))
    out['gap: pinned, not S8'] = sum(1 for r in pin if not r['cond']['S8'])
    out['gap: pinned, not C46d (K1 misses)'] = sum(1 for r in pin if not r['cond']['C46d'])
    out['pinned'] = len(pin); out['not pinned'] = len(rows) - len(pin); out['sets'] = len(rows)
    return out

def shape(E, c):
    """Cheap invariants of a set that is not pinned, with its moved elements from one witness."""
    pi = find_moving(c)
    moved = sorted(a for a in c.E if pi[a] != a)
    Es = c.Es
    return {'|E|': len(c.E), 'moved': len(moved),
            'moved_all_odd': all(a % 2 for a in moved),
            'moved_share_v2_and_pattern': len({sig(a) for a in moved}) < len(moved),
            '1 in E': 1 in Es, 'power of 2 in E': bool(F0(c)),
            'sum edges inside E': sum(1 for i, a in enumerate(c.E) for b in c.E[i:] if a + b in Es)}

def fit():
    rows, shapes, misses = [], Counter(), defaultdict(list)
    for E in exhaustive_small():
        c, r = evaluate(E)
        assert isinstance(r['solve'], bool), E      # neither capped nor out of stack: evaluate compared
        r['E'] = list(c.E)
        rows.append(r)
        if not r['pinned']:
            shapes[json.dumps(shape(E, c), sort_keys=True)] += 1
        else:
            for k in ('S6', 'S7', 'S8'):
                if not r['cond'][k]:
                    misses[k].append(list(c.E))
        if r['n'] == 2:
            assert r['K2'] == r['pinned'], E
    two = [r for r in rows if r['n'] == 2]
    out = {'coverage': coverage(rows, list(CONDITIONS)),
           'K2 on two-element sets (agree / total)': [sum(r['K2'] == r['pinned'] for r in two), len(two)],
           'S2 on two-element sets (agree / total)': [sum(r['cond']['S2'] == r['pinned'] for r in two), len(two)],
           'K3 holds': [sum(r['K3'] for r in rows), len(rows)],
           'not pinned, shapes': [dict(json.loads(k), count=v) for k, v in shapes.most_common()],
           'pinned, not S8': misses['S8'], 'pinned, not S7 (first 50)': misses['S7'][:50],
           'pinned, not S6 (count)': len(misses['S6'])}
    return out

def sample_A(seed=SEED_A):
    """Pre-registered draw: one generator, rates in order, 30 samples, n = 1..10^5."""
    rng = random.Random(seed)
    out = {}
    for name, pr in RATES.items():
        out[name] = [[n for n in range(1, NMAX_A + 1) if rng.random() < pr(n)] for _ in range(SAMPLES_A)]
    return out

def profile_separated(c):
    prof = profiles(c)
    keys = Counter(frozenset(v.items()) for v in prof.values())
    return all(v == 1 for v in keys.values())

def heldout_A(Ns=NS_A, budget=None):
    from pinned import pinned_primes
    t0 = time.time()
    draws = sample_A()
    res = {}
    for name in RATES:
        for N in Ns:
            if budget and time.time() - t0 > budget:
                break
            rows = []
            for members in draws[name]:
                E = [n for n in members if n <= N]
                c, r = evaluate(E)
                pin, P = pinned_primes(E)
                r['small_fixed_share'] = sum(1 for p in SMALL if p in pin) / len(SMALL)
                r['small_in_reach'] = sum(1 for p in SMALL if p in c.P) / len(SMALL)
                if r['pinned']:
                    r['separated'] = profile_separated(c)
                    prof = profiles(c)
                    cnt = Counter(frozenset(v.items()) for v in prof.values())
                    single = {p for p, v in prof.items() if cnt[frozenset(v.items())] == 1}
                    assert single == set(pin), (name, N)    # Lemma 5 vs pinned.pinned_primes
                    r['least unseparated prime'] = min((p for p in prof if p not in single), default=None)
                r['E_size'] = len(c.E)
                rows.append(r)
            pin = [r for r in rows if r['pinned']]
            res[f'{name}, N={N}'] = {
                'rate': name, 'N': N, 'samples': len(rows),
                'mean |E|': sum(r['E_size'] for r in rows) / len(rows),
                'pinned share': len(pin) / len(rows),
                'separated share among pinned': (sum(r['separated'] for r in pin) / len(pin)) if pin else None,
                'rigid share (H_E trivial)': sum(r.get('separated', False) for r in rows) / len(rows),
                'C24 measure: mean share of the 25 primes < 100 fixed': sum(r['small_fixed_share'] for r in rows) / len(rows),
                'mean share of the 25 primes < 100 in reach (in P(E))': sum(r['small_in_reach'] for r in rows) / len(rows),
                'least prime in a non-singleton profile class (pinned, not separated)':
                    sorted(r['least unseparated prime'] for r in pin if r['least unseparated prime']),
                'solve capped': sum(r['solve'] == 'capped' for r in rows),
                'solve recursion limit': sum(r['solve'] == 'recursion' for r in rows),
                'K3 holds': sum(r['K3'] for r in rows),
                'coverage': coverage(rows, list(CONDITIONS)),
                'not pinned sets': [[n for n in draws[name][i] if n <= N] for i, r in enumerate(rows) if not r['pinned']][:5],
                'max seconds per set': round(max(r['seconds'] for r in rows), 2),
            }
            print(name, N, {k: v for k, v in res[f'{name}, N={N}'].items() if k not in ('coverage', 'not pinned sets')},
                  f'{time.time() - t0:.0f}s', flush=True)
    return res

def sample_B(seed=SEED_B):
    rng = random.Random(seed)
    sets = []
    for k, n in DRAWS_B.items():
        sets += [tuple(sorted(rng.sample(range(1, 1001), k))) for _ in range(n)]
    return sorted(set(sets))

def heldout_B():
    rows = []
    for E in sample_B():
        c, r = evaluate(E)
        r['E'] = list(c.E); rows.append(r)
    return {'coverage': coverage(rows, list(CONDITIONS)),
            'solve capped': sum(r['solve'] == 'capped' for r in rows),
            'K3 holds': [sum(r['K3'] for r in rows), len(rows)],
            'not pinned': [r['E'] for r in rows if not r['pinned']],
            'pinned, not C46d': [r['E'] for r in rows if r['pinned'] and not r['cond']['C46d']]}

def sample_C(seed=SEED_C):
    rng = random.Random(seed)
    rand = sorted({tuple(sorted(rng.sample(range(1, 10001), 2))) for _ in range(5000)})
    pr = list(primerange(3, 30))
    fam = set()
    for p in pr:
        for q in pr:
            for r in pr:
                if len({p, q, r}) == 3:
                    for k in (0, 1):
                        a, b = 2 ** k * p * p * q, 2 ** k * p * r * r
                        if max(a, b) <= 10 ** 5:
                            fam.add(tuple(sorted((a, b))))
    return rand, sorted(fam)

def heldout_C():
    out = {}
    for name, sets in zip(('random pairs', 'structured family'), sample_C()):
        cnt = Counter()
        disagree = []
        k3 = capped = 0
        for E in sets:
            c, r = evaluate(E)
            cnt[f"pinned {r['pinned']}, K2 {r['K2']}, S2 {r['cond']['S2']}"] += 1
            k3 += r['K3']; capped += r['solve'] in ('capped', 'recursion')
            if r['K2'] != r['pinned']:
                disagree.append(list(E))
        out[name] = {'sets': len(sets), 'counts': dict(cnt), 'K2 misses': disagree,
                     'K3 holds': k3, 'solve capped or recursion': capped}
    return out

def main():
    t0 = time.time()
    commit, dirty = commit_info()
    which = sys.argv[1:] or ['fit', 'A', 'B', 'C']
    payload = {'commit': commit, 'dirty': dirty, 'script': 'scripts/pinning.py',
               'seeds': {'A': SEED_A, 'B': SEED_B, 'C': SEED_C},
               'parameters': {'fitting': 'all 2- and 3-subsets of [1, 60] and of the odd primes below 100',
                              'A': {'rates': list(RATES), 'N': NS_A, 'draw up to': NMAX_A, 'samples': SAMPLES_A},
                              'B': {'draws': DRAWS_B, 'range': [1, 1000]},
                              'C': {'random 2-subsets of [1, 10^4] (draws)': 5000,
                                    'family': '{2^k p^2 q, 2^k p r^2}, p, q, r distinct odd primes < 30, k in {0, 1}, max <= 10^5'},
                              'solve cap': 20000,
                              'pre-registered conditions': PRE_REGISTERED,
                              'post hoc conditions': ['S7', 'S8']}}
    if 'fit' in which:
        payload['fit'] = fit(); print('fit', json.dumps(payload['fit']['coverage']), f'{time.time() - t0:.0f}s', flush=True)
    if 'C' in which:
        payload['C'] = heldout_C(); print('C', json.dumps(payload['C'])[:2000], flush=True)
    if 'B' in which:
        payload['B'] = heldout_B(); print('B', json.dumps({k: v for k, v in payload['B'].items()})[:3000], flush=True)
    if 'A' in which:
        payload['A'] = heldout_A()
    payload['seconds'] = round(time.time() - t0)
    if set(which) == {'fit', 'A', 'B', 'C'}:
        with open(RESULTS, 'w') as fh:
            json.dump(payload, fh, indent=1)
    else:
        print(json.dumps(payload, indent=1)[:20000])

if __name__ == '__main__':
    # refine.solve and pinned.pinned_primes recurse once per prime
    import threading
    sys.setrecursionlimit(200000)
    threading.stack_size(1 << 30)
    th = threading.Thread(target=main); th.start(); th.join()
