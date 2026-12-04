"""Q5 and Q8 experiments.
Part A: E = primes <= N. Is every prime in reach pinned?
Part B: pinned-prime counts for E n [1, N]: squares, Fibonacci, powers of 2,
        random sets with p_n = 1/n (averaged).
Part C: random sets with p_n = 1/n^2, 1/n, n^-0.75: fraction of the 25
        primes below 100 that E n [1, N] pins, as N grows (nested)."""
import random, time, json
from math import isqrt
from sympy import primerange, primepi, isprime
from pinned import pinned_primes

t0 = time.time()
out = {}

# Part A
A = []
for N in [10, 30, 100, 300, 1000, 2000]:
    E = list(primerange(2, N + 1))
    pin, P = pinned_primes(E)
    above = [q for q in P if q > N]
    A.append((N, int(primepi(N)), len(P), len(pin), above))
    print('A', N, 'pi(N)=', int(primepi(N)), '|P(E)|=', len(P), 'pinned=', len(pin),
          'primes above N in reach:', above, f'{time.time()-t0:.0f}s', flush=True)
out['A'] = A

# Part B
Ns = [10, 100, 1000, 10**4, 10**5]
def fib(N):
    a, b, s = 1, 2, {1}
    while b <= N:
        s.add(b); a, b = b, a + b
    return sorted(s)
fixed = {
    'squares': lambda N: [k * k for k in range(1, isqrt(N) + 1)],
    'Fibonacci': fib,
    'powers of 2': lambda N: [2 ** k for k in range(64) if 2 ** k <= N],
}
B = {}
for name, f in fixed.items():
    B[name] = []
    for N in Ns:
        pin, P = pinned_primes(f(N))
        B[name].append((N, len(P), len(pin)))
        print('B', name, N, '|P|=', len(P), 'pinned=', len(pin), f'{time.time()-t0:.0f}s', flush=True)
out['B'] = B

# Part C (and random 1/n for Part B)
rates = {'1/n^2': lambda n: 1 / n ** 2, '1/n': lambda n: 1 / n, 'n^-0.75': lambda n: n ** -0.75}
NC = [100, 1000, 10**4, 10**5, 10**6]
small = list(primerange(2, 100))
C = {}
SAMPLES = 30
rng = random.Random(12345)
for name, pr in rates.items():
    acc = {N: [] for N in NC}; accB = {N: [] for N in NC}; sizes = {N: [] for N in NC}
    for smp in range(SAMPLES):
        members = [n for n in range(1, NC[-1] + 1) if rng.random() < pr(n)]
        for N in NC:
            E = [n for n in members if n <= N]
            pin, P = pinned_primes(E) if E else (set(), [])
            acc[N].append(sum(1 for p in small if p in pin) / len(small))
            accB[N].append(len(pin)); sizes[N].append(len(E))
        print('C', name, 'sample', smp, f'{time.time()-t0:.0f}s', flush=True)
    C[name] = {N: (sum(acc[N]) / SAMPLES, sum(accB[N]) / SAMPLES, sum(sizes[N]) / SAMPLES) for N in NC}
    print('C', name, C[name], flush=True)
out['C'] = C
json.dump(out, open('exp_rate.json', 'w'), indent=1, default=str)
print('done', f'{time.time()-t0:.0f}s')
