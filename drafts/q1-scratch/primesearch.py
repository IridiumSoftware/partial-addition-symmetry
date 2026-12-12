"""Search a, with d = D (divisible by every prime <= span), such that the values a + d*m are prime
for m in Epos, and each orbit of the other midpoints has constant factorization shape."""
import sys, json, time
import numpy as np
from sympy import factorint, primerange

MR = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
def isprime(n):
    if n < 2: return False
    for p in MR:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in MR:
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def shape(n):
    return tuple(sorted(factorint(n).values()))

def search(Epos, orbits, D, a_start, blocks, B=10**7, sieve_to=200000, want=3, log=sys.stdout):
    small = list(primerange(3, sieve_to))
    hits = []
    for b in range(blocks):
        a0 = a_start + b * B
        ok = np.ones(B, dtype=bool)
        idx0 = (-a0) % 2; ok[idx0::1] &= True
        # a must be odd
        ok[(a0 % 2 == 0) * 0::2] &= (a0 % 2 == 1)
        if a0 % 2 == 0: ok[0::2] = False
        else: ok[1::2] = False
        for l in small:
            if D % l == 0:
                ok[(-a0) % l::l] = False            # a = 0 mod l kills every value
            else:
                inv = pow(D % l, -1, l)
                for m in Epos:
                    r = (-m * D) % l                # a = -m D mod l => l | a + mD
                    start = (r - a0) % l
                    if a0 + start + m * D == l: continue
                    ok[start::l] = False
        for j in np.flatnonzero(ok):
            a = a0 + int(j)
            if not all(isprime(a + D * m) for m in Epos): continue
            good = True; shapes = []
            for orb in orbits:
                sh = {shape(a + D * m) for m in orb}
                if len(sh) != 1: good = False; break
                shapes.append(sh.pop())
            if good:
                hits.append({'a': a, 'D': D, 'shapes': shapes})
                print(json.dumps(hits[-1]), file=log, flush=True)
                if len(hits) >= want: return hits
    return hits

if __name__ == '__main__':
    from sympy import primorial
    S = (0, 3, 4, 5, 10, 16)
    Epos = [2 * s for s in S]
    orbits = [[3, 16, 19], [4, 13, 21], [5, 7, 26], [9, 14, 15]]
    D = int(primorial(11))  # product of primes <= 31
    t0 = time.time()
    h = search(Epos, orbits, D, a_start=1, blocks=int(sys.argv[1]) if len(sys.argv) > 1 else 5, want=3)
    print('hits', len(h), 'time', round(time.time() - t0, 1))
