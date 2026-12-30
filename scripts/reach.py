"""Q5: how fast reach grows for the powers of 2 and the Fibonacci numbers (C72, C73).

Truncations only; EVIDENCE for the rate, not a proof of any asymptotic statement
(drafts/2026-12-29-Q5-reach.md).

Powers of 2, E_K = {1, 2, ..., 2^K}, K = 1 .. 60:
  r2(K) = |P(E_K)| from the factorizations of 2^m + 1, m <= K;
  P(E_K) checked against {2} u {p : ord_p(2) = 2c, c <= K} (from 2^(2c) - 1) for every K,
  and against the factorizations of all of D(E_K) for K <= 20;
  c_m = #{p : ord_p(2) = 2m}: c_m >= 1 for m != 3 (Bang-Zsigmondy) and (2m+1)^c_m <= 2^m + 1;
  the bounds K <= r2(K) <= 1 + sum_m log(2^m+1)/log(2m+1) (C72);
  rho2(K) = number of primes in reach alone in their profile class (Lemma 5; E_K is pinned).
Fibonacci, E_n = {F_2, ..., F_n} = E n [1, F_n], n = 2 .. 60:
  every element of D(E_n) factorized; r_F(n) = |P(E_n)|; the primes reached only through
  "generic" sums F_i + F_j (|i - j| odd and >= 5, both indices >= 3), for which no product
  formula is known to us; the lower bound n - 4 (Carmichael, n >= 12) and the size bound
  r_F(n) <= |D(E_n)| * W(2 F_n), W(X) = largest w with p_1 ... p_w <= X (C72);
  rho_F(n) from the profile classes (E_n is pinned);
  the identities used to sort the sums, checked on the whole range.
Every truncation: (reach, rho) cross-checked against pinned.pinned_primes, which finds moving symmetries directly (no use of Lemma 5).

Run from scripts/:  python reach.py      (writes results/reach.json)
"""
import json
import math
import os
from collections import defaultdict
from functools import lru_cache

from sympy import factorint, n_order, prime

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 'reach.json')
KMAX = 60
NMAX = 60
CROSS_K = 20          # all of D(E_K) factorized up to this K
PIN_K = 60            # pinned.pinned_primes cross-check, powers of 2 (every K)
PIN_N = 60            # pinned.pinned_primes cross-check, Fibonacci (every n >= 3)


@lru_cache(maxsize=None)
def fac(n):
    return tuple(sorted(factorint(n).items()))


def primes_of(n):
    return {p for p, _ in fac(n)}


def v(p, n):
    return dict(fac(n)).get(p, 0)


# ---------- powers of 2 ----------

def pow2_E(K):
    return [2 ** k for k in range(K + 1)]


def D_of(E):
    E = sorted(set(E))
    return sorted(set(E) | {a + b for i, a in enumerate(E) for b in E[i:]})


def reach_direct(E):
    return sorted({p for d in D_of(E) for p in primes_of(d)})


def order_2m_primes(m):
    """Primes p with ord_p(2) = 2m, read off 2^(2m) - 1."""
    return sorted(p for p in primes_of(2 ** (2 * m) - 1) if p != 2 and n_order(2, p) == 2 * m)


def upper2(K):
    return 1 + sum(math.log(2 ** m + 1) / math.log(2 * m + 1) for m in range(1, K + 1))


def classes(primes, D):
    """Profile classes (Lemma 5) of the given primes over D."""
    prof = defaultdict(list)
    for d in D:
        for p, e in fac(d):
            prof[p].append((d, e))
    cl = defaultdict(list)
    for p in primes:
        cl[tuple(prof[p])].append(p)
    return list(cl.values())


def pow2_rows():
    rows = []
    reach_odd = set()
    c = {}
    for K in range(1, KMAX + 1):
        new = primes_of(2 ** K + 1) - {2}
        reach_odd |= new
        c[K] = order_2m_primes(K)
        by_order = {p for m in range(1, K + 1) for p in c[m]}
        # profiles: for odd p, v_p(2^j (2^m + 1)) = v_p(2^m + 1); 2 is alone (v_2(2) = 1)
        D_odd = [2 ** m + 1 for m in range(1, K + 1)]
        cls = classes(sorted(reach_odd), D_odd)
        singles = sum(1 for C in cls if len(C) == 1)
        # the classes predicted by lifting the exponent: same order 2c, same v(2^c + 1), c * min > K
        lte = defaultdict(list)
        for m in range(1, K + 1):
            for p in c[m]:
                key = (m, v(p, 2 ** m + 1)) if m * p > K else ('alone', p)
                lte[key].append(p)
        lte_ok = sorted(map(sorted, cls)) == sorted(map(sorted, lte.values()))
        big = sorted((sorted(C) for C in cls if len(C) > 1), key=lambda C: C[0])
        r = 1 + len(reach_odd)
        row = {
            'K': K, 'r2': r, 'lower': K if K >= 3 else K + 1, 'upper': round(upper2(K), 4),
            'r2 / K': round(r / K, 4), 'r2 / (K log K)': round(r / (K * math.log(K)), 4) if K > 1 else None,
            'rho2': 1 + singles, 'primes in non-singleton classes': r - 1 - singles,
            'classes = LTE prediction': lte_ok,
            'c_K': len(c[K]), 'order-2K primes': c[K],
            'reach = {2} u {ord_p(2) = 2c, c <= K}': reach_odd == by_order,
            'non-singleton classes': big if K in (14, 20, 30, 40, 50, 60) else None,
        }
        rows.append(row)
    return rows, c


def pow2_checks(rows, c):
    out = {}
    out['c_m >= 1 for every m != 3, c_3 = 0'] = all((len(c[m]) >= 1) == (m != 3) for m in c)
    out['(2m+1)^c_m <= 2^m + 1 for every m'] = all((2 * m + 1) ** len(c[m]) <= 2 ** m + 1 for m in c)
    out['product of order-2m primes divides 2^m + 1'] = all((2 ** m + 1) % math.prod(c[m]) == 0 for m in c)
    out['reach identity for every K'] = all(r['reach = {2} u {ord_p(2) = 2c, c <= K}'] for r in rows)
    out['lower <= r2 <= upper for every K'] = all(r['lower'] <= r['r2'] <= r['upper'] for r in rows)
    out['profile classes = LTE prediction for every K'] = all(r['classes = LTE prediction'] for r in rows)
    direct = all(reach_direct(pow2_E(K)) == sorted({2} | {p for m in range(1, K + 1) for p in c[m]})
                 for K in range(1, CROSS_K + 1))
    out[f'reach from all of D(E_K) agrees, K <= {CROSS_K}'] = direct
    # without 1: m runs to K - 1
    out['without 1: P({2..2^K}) = P({1..2^(K-1)}) for 2 <= K <= 12'] = all(
        reach_direct([2 ** k for k in range(1, K + 1)]) == reach_direct(pow2_E(K - 1)) for K in range(2, 13))
    return out


# ---------- Fibonacci ----------

def fibs(n):
    F = [0, 1]
    while len(F) <= n + 2:
        F.append(F[-1] + F[-2])
    return F


def lucas(n):
    L = [2, 1]
    while len(L) <= n + 2:
        L.append(L[-1] + L[-2])
    return L


F = fibs(2 * NMAX + 4)
L = lucas(2 * NMAX + 4)


def fib_E(n):
    return sorted({F[i] for i in range(2, n + 1)})


def sum_kind(i, j):
    """Sort the sum F_i + F_j (2 <= j <= i) by the formula that factors it, or 'generic'."""
    d = i - j
    if j == 2:
        return 'F_i + 1'
    if d % 2 == 0:
        return 'i - j even'
    if d == 1:
        return 'consecutive'
    if d == 3:
        return 'difference 3'
    return 'generic'


def identities_ok(nmax):
    ok = True
    for i in range(2, nmax + 1):
        for j in range(2, i + 1):
            d = i - j
            s = F[i] + F[j]
            if d % 2 == 0:
                m, k = (i + j) // 2, d // 2
                ok &= s == (F[m] * L[k] if k % 2 == 0 else L[m] * F[k])
            elif d == 1:
                ok &= s == F[i + 1]
            elif d == 3:
                ok &= s == 2 * F[i - 1]
        # F_i + 1 with 1 = F_1 or F_2, whichever has the parity of i
        j = 1 if i % 2 else 2
        m, k = (i + j) // 2, (i - j) // 2
        ok &= F[i] + 1 == (F[m] * L[k] if k % 2 == 0 else L[m] * F[k])
    return ok


def W(X):
    """Largest w with p_1 p_2 ... p_w <= X: a bound on omega(d) for d <= X."""
    w, prod_ = 0, 1
    while prod_ * prime(w + 1) <= X:
        w += 1
        prod_ *= prime(w)
    return w


def rank(p):
    k = 1
    while F[k] % p:
        k += 1
    return k


def fib_rows():
    rows = []
    for n in range(2, NMAX + 1):
        E = fib_E(n)
        idx = {F[i]: i for i in range(2, n + 1)}
        D = D_of(E)
        reach_E = {p for a in E for p in primes_of(a)}
        by_kind = defaultdict(set)
        for i in range(2, n + 1):
            for j in range(2, i + 1):
                by_kind[sum_kind(i, j)] |= primes_of(F[i] + F[j])
        reach = sorted(reach_E | set().union(*by_kind.values()))
        structured = reach_E | set().union(*(s for k, s in by_kind.items() if k != 'generic'))
        only_generic = set(reach) - structured
        cls = classes(reach, D)
        singles = sum(1 for C in cls if len(C) == 1)
        Dsize = len(D)
        upper = Dsize * W(2 * F[n])
        z_max = max(rank(p) for p in structured)
        rows.append({
            'n': n, 'F_n': F[n], '|E_n|': len(E), '|D|': Dsize, 'r_F': len(reach),
            'from E alone': len(reach_E), 'structured': len(structured),
            'only from generic sums': len(only_generic),
            'generic sums': sum(1 for i in range(2, n + 1) for j in range(2, i + 1) if sum_kind(i, j) == 'generic'),
            'lower': n - 4 if n >= 12 else None,
            'lower with Lucas factors': 2 * n - 5 - n // 2 if n >= 12 else None,
            'upper |D| W(2F_n)': upper,
            'max rank of a structured prime': z_max,
            'r_F / n': round(len(reach) / n, 4),
            'r_F / (n^2 log n)': round(len(reach) / (n * n * math.log(n)), 4),
            'rho_F': singles, 'primes in non-singleton classes': len(reach) - singles,
            'non-singleton classes': sorted((sorted(C) for C in cls if len(C) > 1), key=lambda C: C[0])
            if n in (25, 30, 40, 50, 60) else None,
        })
    return rows


def fib_checks(rows):
    out = {}
    out['lower n - 4 <= r_F for 12 <= n'] = all(r['lower'] <= r['r_F'] for r in rows if r['lower'] is not None)
    out['lower 2n - 5 - floor(n/2) <= structured for 12 <= n'] = all(
        r['lower with Lucas factors'] <= r['structured'] for r in rows if r['lower'] is not None)
    out['r_F <= |D| W(2F_n) for every n'] = all(r['r_F'] <= r['upper |D| W(2F_n)'] for r in rows)
    out['identities, n <= NMAX'] = identities_ok(NMAX)
    # Carmichael's instances on the range: F_k has a primitive prime divisor iff k not in {1, 2, 6, 12}
    seen, prim = set(), {}
    for k in range(1, NMAX + 1):
        ps = primes_of(F[k]) if F[k] > 1 else set()
        prim[k] = bool(ps - seen)
        seen |= ps
    out['primitive divisor of F_k iff k not in {1, 2, 6, 12}, k <= NMAX'] = all(
        prim[k] == (k not in (1, 2, 6, 12)) for k in prim)
    # every structured prime has rank of apparition <= max(2n - 2, n + 1)
    out['structured primes have rank <= max(2n - 2, n + 1)'] = all(
        r['max rank of a structured prime'] <= max(2 * r['n'] - 2, r['n'] + 1) for r in rows)
    return out


# ---------- cross-check of rho against pinned.pinned_primes ----------

def pinned_cross_check():
    from pinned import pinned_primes
    out = {}
    for K in range(1, PIN_K + 1):
        pin, P = pinned_primes(pow2_E(K))
        out[f'2^{K}'] = [len(P), len(pin)]
    for n in range(3, PIN_N + 1):
        pin, P = pinned_primes(fib_E(n))
        out[f'F_{n}'] = [len(P), len(pin)]
    return out


def commit_info():
    import subprocess
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True, cwd=HERE).stdout.strip()
    dirty = bool(subprocess.run(['git', 'status', '--porcelain', '--untracked-files=no'],
                                capture_output=True, text=True, cwd=HERE).stdout.strip())
    return commit, dirty


def run():
    p_rows, c = pow2_rows()
    f_rows = fib_rows()
    pc = pinned_cross_check()
    agree = all(pc[f'2^{r["K"]}'] == [r['r2'], r['rho2']] for r in p_rows if r['K'] <= PIN_K) and \
        all(pc[f'F_{r["n"]}'] == [r['r_F'], r['rho_F']] for r in f_rows if 3 <= r['n'] <= PIN_N)
    return {
        'powers of 2': p_rows, 'powers of 2 checks': pow2_checks(p_rows, c),
        'Fibonacci': f_rows, 'Fibonacci checks': fib_checks(f_rows),
        'pinned_primes cross-check [|P|, pinned]': pc,
        'pinned_primes agrees with (reach, rho) from Lemma 5': agree,
    }


def main():
    commit, dirty = commit_info()
    data = {
        'claim': 'C72, C73', 'draft': 'drafts/2026-12-29-Q5-reach.md',
        'commit': commit, 'dirty': dirty,
        'note': 'truncations only; EVIDENCE for the rate, not a proof of any asymptotic statement',
        'parameters': {'KMAX': KMAX, 'NMAX': NMAX, 'CROSS_K': CROSS_K, 'PIN_K': PIN_K, 'PIN_N': PIN_N,
                       'powers of 2': 'E_K = {2^0, ..., 2^K} (1 included, as in exp_rate.py)',
                       'Fibonacci': 'E_n = {F_2, ..., F_n} = E n [1, F_n] (1 included)',
                       'randomness': 'none (deterministic; no seed needed)'},
    }
    data.update(run())
    os.makedirs(os.path.dirname(RESULTS), exist_ok=True)
    with open(RESULTS, 'w') as fh:
        json.dump(data, fh, indent=1)
    for k in ('powers of 2 checks', 'Fibonacci checks', 'pinned_primes cross-check [|P|, pinned]'):
        print(k, json.dumps(data[k], indent=1))
    for r in data['powers of 2']:
        if r['K'] in (1, 2, 3, 5, 10, 14, 20, 30, 40, 50, 60):
            print('2^K', {k: r[k] for k in ('K', 'r2', 'lower', 'upper', 'r2 / (K log K)', 'rho2')})
    for r in data['Fibonacci']:
        if r['n'] in (5, 10, 12, 20, 25, 30, 40, 50, 60):
            print('F_n', {k: r[k] for k in ('n', 'r_F', 'from E alone', 'structured', 'only from generic sums',
                                             'lower', 'lower with Lucas factors', 'upper |D| W(2F_n)', 'r_F / (n^2 log n)', 'rho_F')})


if __name__ == '__main__':
    main()
