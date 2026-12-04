from math import isqrt
try:
    from primecountpy import prime_pi
    src = "primecount"
except Exception:
    from sympy import primepi as prime_pi
    src = "sympy"
xs = [10**k for k in range(1, 13)]
fib = [1, 2]
while fib[-1] < 10**13: fib.append(fib[-1] + fib[-2])
for x in xs:
    pr = int(prime_pi(x)) if (src == "primecount" or x <= 10**10) else None
    sq = isqrt(x)
    p2 = x.bit_length() if x & (x - 1) else x.bit_length()  # 2^k <= x, k>=0
    p2 = sum(1 for k in range(60) if 2**k <= x)
    fb = sum(1 for f in fib if f <= x)
    print(x, pr, sq, p2, fb)
print("source:", src)
