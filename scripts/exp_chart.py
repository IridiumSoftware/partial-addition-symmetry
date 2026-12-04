import random, time, json
from math import isqrt
from sympy import primerange
from pinned import pinned_primes
t0 = time.time()
Ns = [10, 30, 100, 300, 1000, 3000, 10000]
def fib(N):
    a, b, s = 1, 2, {1}
    while b <= N: s.add(b); a, b = b, a + b
    return sorted(s)
sets = {
  'primes': lambda N: list(primerange(2, N + 1)),
  'squares': lambda N: [k * k for k in range(1, isqrt(N) + 1)],
  'Fibonacci': fib,
  'powers of 2': lambda N: [2 ** k for k in range(64) if 2 ** k <= N],
}
res = {}
for name, f in sets.items():
    res[name] = []
    for N in Ns:
        pin, P = pinned_primes(f(N)); res[name].append(len(pin))
    print(name, res[name], f'{time.time()-t0:.0f}s', flush=True)
rng = random.Random(777); acc = [0] * len(Ns); S = 30
for _ in range(S):
    mem = [n for n in range(1, Ns[-1] + 1) if rng.random() < 1 / n]
    for i, N in enumerate(Ns):
        E = [n for n in mem if n <= N]
        acc[i] += len(pinned_primes(E)[0]) if E else 0
res['random 1/n'] = [round(a / S, 1) for a in acc]
print('random 1/n', res['random 1/n'])
json.dump(res, open('exp_chart.json', 'w'))
