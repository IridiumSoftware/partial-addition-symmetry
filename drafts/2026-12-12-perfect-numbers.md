# Even perfect numbers (discovery notes, 2026-12-12)

Source: work done in a separate session, checked again here with `scripts/perfect.py`. Claims C37–C39. Reviewed: reviews/2026-12-12-proof-C37.md (gaps 1–4 fixed below).

Only *even* perfect numbers N_p = 2^(p−1)(2^p − 1), p a Mersenne exponent, are covered. Nothing here says anything about odd perfect numbers, none of which is known.

## C37: G_E ≠ 1 for every nonempty set of even perfect numbers (draft proof)

**Claim.** Let E be a nonempty set of even perfect numbers. Then 5 and 13 lie outside P(E). So the transposition (5 13) is in G_E, by Lemma 4, and G_E is not trivial.

**Proof (draft).** By the Euclid–Euler theorem, every even perfect number is N_p = 2^(p−1)(2^p − 1) with 2^p − 1 prime. Then p is prime, because if p = ab with 1 < a, b, then 2^a − 1 divides 2^p − 1. Primality of p matters: p = 4 gives 120 ≡ 0 mod 5.

Let q be an odd prime and m = ord_q(2). For p ≥ 2 the exponents p − 1 and p are nonnegative, and 2^k mod q depends only on k mod m. So N_p mod q depends only on p mod m. Every prime p either divides m or lies in a class r mod m with gcd(r, m) = 1.

- **q = 5, with ord = 4.**
  - p = 2 gives 6 ≡ 1.
  - p ≡ 1 (mod 4) gives 1 · (2 − 1) = 1.
  - p ≡ 3 (mod 4) gives 4 · (8 − 1) = 28 ≡ 3.
  - So every N_p is 1 or 3 mod 5. The sums of two are 2, 4 or 6 ≡ 1, so none is 0 mod 5.
- **q = 13, with ord = 12.**
  - p = 2 gives 6, and p = 3 gives 4 · 7 = 28 ≡ 2.
  - Every other prime is 1, 5, 7 or 11 mod 12. These give 1 · 1 = 1, 3 · 5 = 15 ≡ 2, 12 · 10 = 120 ≡ 3 and 10 · 6 = 60 ≡ 8.
  - So the residues lie in R = {1, 2, 3, 6, 8}. Their negatives are {12, 11, 10, 7, 5}, which do not meet R. So no element of R, and no sum of two elements of R, is 0 mod 13.

So neither 5 nor 13 divides any element of D = E ∪ (E + E). Lemma 4 then gives Sym({5, 13}) ⊆ G_E. ∎

This uses nothing about which p are Mersenne exponents, only that p is prime.

## Structure for a fixed E

The elements of E have distinct 2-adic valuations (p − 1). Every φ ∈ S_E fixes 2 (Lemma 3), and φ(E) = E. So φ fixes E pointwise, E is pinned, and H_E is the Young subgroup on the profile classes (Lemma 5).

## The general unreachability test (scripts/perfect.py)

Let m = ord_q(2). The set R below contains every residue N_p mod q that could occur:

- N_r mod q for every r in [1, m] with gcd(r, m) = 1. Every prime p ∤ m lies in one of these classes. Including all of them needs no knowledge of which primes are Mersenne exponents. Dirichlet's theorem is not used: R only has to be a superset.
- N_p mod q for each prime p | m that is a known Mersenne exponent. The script only consults the list for p ≤ 20000, where it is complete.

q is *never reached* if 0 ∉ R and R ∩ (−R) = ∅. Then q divides no element of D for any set E of even perfect numbers.

The test is sound but one-sided. A prime that fails it may still never be reached.

## C38: the 52 known even perfect numbers, primes 3 ≤ q ≤ 20000

Of the 2261 primes:

- 471 lie in P(E).
- 77 are outside P(E) and pass the never-reached test.
- 1713 are outside P(E), but the test does not settle them.

Among primes ≤ 20000, the profile classes with more than one element are 25 pairs and one triple, {1511, 2711, 6691}. Each class is truncated at 20000: a class may also contain larger primes. Valuations are computed mod q⁶; the script asserts that none reaches 6.

## C39: never-reached primes up to 2·10⁶

There are 632 primes q < 2·10⁶ with ord_q(2) ≤ 20000 that pass the test. The first ten are 5, 13, 43, 73, 151, 233, 241, 257, 281, 331.

**Discrepancy.** The other session reported 631. Two variants of the rule for primes p | m were tried, and neither gives 631:

- counting every prime p | m gives 580;
- counting only r coprime to m gives 646.

The cause cannot be confirmed without the other session's script. The likely one is a cutoff ord_q(2) ≤ 10⁴ instead of ≤ 20000 (checked 2026-12-13):

- exactly one of the 632 primes, q = 1761601, has order above 10⁴ (ord = 11010), and the next largest order is 9060, so any cutoff from 9060 to 11009 gives 631;
- the only other single change that gives 631 is counting one non-exponent prime as a Mersenne exponent: 30 candidates (23, 41, 43, 47, …, 2687), each dividing ord_q(2) for some q in range.

632 is the count for the parameters as stated (q < 2·10⁶, ord_q(2) ≤ 20000). `test_C39_never_reached_primes_below_2e6` asserts the 1761601 fact.
