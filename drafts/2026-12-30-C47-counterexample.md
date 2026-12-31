# C47 against pairs outside its fitting range (discovery notes, 2026-12-30)

Status: discovery notes for row C78 in claims.md. Integrated on 2026-12-30: C47 is refuted by C78, and the note's Q3 (product criterion) says so (reviews/2026-12-30-C47-integration.md). The text below is as written before that; three statements in it are corrected at the end. Code: `scripts/young_pairs.py`. Output: `results/young_pairs.json` (commit e076bd0, clean tree). Test: `test_C78_young_criterion_on_pairs`.

## How this came about

Not pre-registered. The author asked whether an analysis proposing that C47 be demoted to an observation was right. To check its claim that C47 had never been tested outside the data it was fitted to, C47's criterion was run, in a scratch script, on two samples of pairs that it had never seen. Both had exceptions. `young_pairs.py` was then written to record that run, committed (e076bd0), and run once. The search was not designed to find counterexamples. These were the first samples outside the fitting range that contain sets for which H_E is a product of symmetric groups.

## Question

C47: for finite E that is not pinned, H_E = ∏ Sym(O) over its orbits O on P(E) if and only if

- (Ya) H_E acts on E as a Young subgroup of Sym(E);
- (Yb) each element of E that H_E moves has exactly one prime factor that H_E moves;
- (Yc) each moved prime that divides no element of E lies in a profile class that is an orbit of H_E.

It was fitted to the exhaustive part of C44, the 2- and 3-subsets of [1, 60] and of the odd primes below 100 (drafts/2026-12-14-non-pinned.md, C47). Every set in C44 for which H_E is a product of symmetric groups has |E| ≤ 3. Outside the fitting range C44 had only 330 sets with 4 or 5 elements that are not pinned, and H_E was a product for none of them.

## Method

Two samples:

- every 2-subset of [1, 300];
- the 4,999 random pairs of C52 (`pinning.sample_C()`, seed 2026121403).

Pairs are pinned or not by K2 (C51, proved), and only those that are not pinned are kept. For each of them, H_E comes from `brute.H`, which uses no refinement, and the group is asserted to move E. The orbits, "H_E is a product" (|H_E| = ∏ |O|!, valid because H_E ≤ ∏ Sym(O)), and Ya, Yb, Yc are computed from that group and from factorisations, written from C47's statement and not taken from `nonpinned.py`. Then `nonpinned.features`, the code behind C44 and C47, whose H_E comes from `refine.solve`, is compared with them on every pair.

## Results

| Sample | Not pinned | Product, criterion holds | Not a product, criterion fails | Product, criterion fails | Not a product, criterion holds |
| --- | --- | --- | --- | --- | --- |
| all pairs in [1, 300] | 4,514 | 3,422 | 1,080 | 12 | 0 |
| random pairs of C52 | 408 | 152 | 255 | 1 | 0 |

`nonpinned.features` agrees with the independent computation on all 4,922 pairs.

On pairs, Ya always holds, since every subgroup of Sym(E) is Young when |E| = 2. Yc holds on every pair of both samples, also on the 1,332 and 219 pairs with a moved prime that divides no element of E, where it could fail. So on these pairs the criterion is Yb alone, and they say nothing about Ya or Yc.

The 13 exceptions, each failing Yb and satisfying Ya and Yc:

- {45, 75}, {63, 147}, {90, 150}, {126, 294}, {175, 245}, {180, 300}. H_E has order 2 and swaps two primes, both of which divide both elements: for {45, 75} = {3²·5, 3·5²}, the primes 3 and 5.
- {105, 231}, {105, 285}, {165, 255}, {165, 285}, {195, 255}, {195, 285}, and from the random pairs {4830, 9870}. H_E has order 4. A profile class of two primes divides both elements, so the kernel of ρ swaps those primes, and ρ swaps the two elements with a second pair of primes. For {4830, 9870} = {2·3·5·7·23, 2·3·5·7·47}: H_E = Sym({5, 7}) × Sym({23, 47}), and each element has the three moved primes 5, 7 and 23 or 47.

The description of the two kinds comes from reading the output. The test asserts the list, the conditions and the orbits of the two named pairs, not the classification of all 13.

### {45, 75} by hand

D = {45, 75, 90, 120, 150}, with 90 = 2·3²·5, 120 = 2³·3·5 and 150 = 2·3·5², so P(E) = {2, 3, 5}. Every element of H_E fixes 2 (Lemma 3) and permutes P(E) (Lemma 4), so H_E ≤ Sym({3, 5}). The swap σ = (3 5) gives φ(45) = 75, φ(75) = 45, φ(90) = 150, φ(150) = 90 and φ(120) = 120. So φ(E) = E and φ is additive on E: φ(45 + 75) = 120 = 75 + 45, φ(2·45) = 150 = 2·75, and φ(2·75) = 90 = 2·45. By Lemma 1, φ ∈ G_E, and so H_E = Sym({3, 5}). Its orbits are {2} and {3, 5}, so H_E = ∏ Sym(O) is a product. Both elements are moved, and each has the two moved prime factors 3 and 5, so Yb fails.

## What this shows, and what it does not

- C47's direction "H_E is a product ⇒ Ya ∧ Yb ∧ Yc" is false: Yb is not necessary. {45, 75} alone refutes it.
- The other direction, "Ya ∧ Yb ∧ Yc ⇒ H_E is a product", has no exception among these 4,922 pairs. That is no evidence for it beyond pairs: nothing here has three or more elements outside the fitting range.
- Why the fitting range missed this: the smallest counterexample has 75 > 60. Pairs outside [1, 60] were never run through the criterion before.
- C44's statement that the criterion agrees with H_E on its own range is still true, and is a fact about that range only.
- C45's exact test, H_E is a product iff |ρ(H_E)| · ∏ |C|! = ∏ |O|!, is unaffected.

## For the integration session (proposal, not done here)

- C47: tier "CONJECTURE, REFUTED by C78", keeping its row, ID and statement (the convention at the top of claims.md).
- C78: from EVIDENCE to COMPUTED after a claim-reviewer review.
- The note, Q3 (product criterion): keep C45's exact test and replace the criterion with one sentence saying that a criterion fitted to the small sets is refuted by {45, 75}.
- Rows that mention C47 (C44, and C47's own evidence description) to be checked.

## Corrections (integration, 2026-12-30)

- "Two samples of pairs that it had never seen", and the title: the first sample is not wholly new to C47. 358 of its 4,514 pairs that are not pinned lie in the fitting range (pairs in [1, 60] and pairs of odd primes below 100), where the criterion holds. The other 4,156, and all 408 random pairs, are new.
- "Pairs outside [1, 60] were never run through the criterion before": the pairs of odd primes below 100 were, in C44.
- "Where it could fail", about Yc: on a pair that is not pinned it cannot. H_E fixes a + b, so a moved prime that divides neither a nor b has the same valuations as every prime in its orbit (review, finding 3).

The review also gives a set with four elements for which the other direction, "Ya ∧ Yb ∧ Yc ⇒ product", fails: {143, 1867, 2555, 2671} (finding 1). It was not made a claim in the integration session.
