# K3 (C54): refinement isolates the prime 2 (discovery notes, 2026-12-25)

Status: discovery draft. The proof below was checked by hand, step by step and against the code of `scripts/refine.py`, in the session that wrote it up, and then reviewed (claim-reviewer, 2026-12-25, reviews/2026-12-25-proof-C54.md: sound, six minor findings, fixed here and in the C54 row). Human read pending. Integrated 2026-12-25: the refinement rule and the proof are in the note (Open questions, Question 3, first sub-item, Proposition (refinement isolates 2)), reviewed there (reviews/2026-12-25-C54-integration.md), and C54 is PROOF.

## Statement

Let E be a finite nonempty set of positive integers, D = E ∪ (E + E), and P(E) the set of primes dividing some element of D. Then 2 ∈ P(E), and in the stable colouring returned by `refine.refine(*refine.structure(E))` no other prime of P(E) has the colour of 2.

Elements of D never share a colour with a prime (the initial colours differ, and each round refines), so 2 is alone in its class in the whole colouring.

This does not follow from Lemma 3 (2 is its own orbit): C60 shows that a refinement class can contain several orbits.

## Proof

Let n = |E| ≥ 1. For a ∈ E, 2a ∈ D, so 2 ∈ P(E). For a prime p and k ≥ 1 put

- A_p(k) = #{a ∈ E : p^k | a},
- U_p(k) = #{unordered pairs {a, b} from E, a = b allowed : p^k | a + b}.

Suppose an odd prime q ∈ P(E) has the same stable colour as 2.

**Step 1 (A and U are colour invariants).** If p and p′ have the same stable colour, then A_p(k) = A_p′(k) and U_p(k) = U_p′(k) for all k ≥ 1.

*The colouring is stable.* In each round the new colour of x is an injective relabelling of a signature whose first entry is the old colour of x, so the new partition refines the old one. The loop stops when the number of classes has not changed, and then the two partitions are equal. So two objects with the same returned colour have the same signature in terms of the previous round's colours, which are the returned colours up to renaming.

*What the signatures contain.* The signature of a prime p contains the multiset of (colour of d, v_p(d)) over the d ∈ D with p | d; D is a set, so each d occurs once. The colour of d refines its initial colour, which records whether d ∈ E. The signature of d also contains the list of colour pairs over `as_sum[d]`. `structure` creates one triple (a, b, a + b) for each a ≤ b in E, and `refine` appends (a, b) to `as_sum[a + b]` once per triple, so the length of the list is U(d) = #{unordered {a, b}, a = b allowed : a + b = d}. (For a = b, `as_summand[a]` gets the same entry twice. The proof does not use `as_summand`.)

So the colour of p determines, for each k ≥ 1,

- A_p(k) = Σ over d ∈ D with v_p(d) ≥ k of [d ∈ E], and
- U_p(k) = Σ over d ∈ D with v_p(d) ≥ k of U(d).

Only k ≥ 1 is available, because a prime's signature does not list the d it does not divide. An element of E that is also a sum counts once in A, through membership, and U(d) times in U; the two do not interfere.

**Step 2 (common minimum).** min over E of v_p is the largest k ≥ 0 with A_p(k) = n, where A_p(0) = n. By Step 1 it is the same number m for p = 2 and p = q. Put k = m + 1, s = A_2(k) = A_q(k) and t = n − s. By the choice of m, s < n, so t ≥ 1.

**Step 3 (ordered pairs).** Let p be 2 or q, and write a = p^m a′ for a ∈ E. Then p | a′ for exactly s elements, and p^k | a + b iff p | a′ + b′. This holds if p divides both a′ and b′ (s² ordered pairs) and fails if p divides exactly one of them. Let T_p be the number of ordered pairs (a, b) with p ∤ a′, p ∤ b′ and p | a′ + b′. The number of ordered pairs with p^k | a + b is s² + T_p.

- p = 2: the sum of two odd numbers is even, so T_2 = t².
- p = q: for r ≢ 0 mod q let n_r be the number of a ∈ E with a′ ≡ r mod q, so Σ n_r = t. Then T_q = Σ_r n_r n_(−r). Since q is odd, r ≢ −r, so the nonzero residues split into two-element sets {r, −r}, and
  T_q = Σ_{r, −r} 2 n_r n_(−r) ≤ Σ_{r, −r} (n_r + n_(−r))² / 2 ≤ t²/2.

**Step 4 (unordered pairs).** The ordered pairs count each {a, b} with a ≠ b twice and each {a, a} once, so 2U_p(k) = s² + T_p + #{a ∈ E : p^k | 2a}. For p = 2 the last term is n, because v_2(2a) ≥ m + 1 for every a ∈ E. For p = q it is s, because q is odd. Hence

- 2U_2(k) = s² + t² + n,
- 2U_q(k) = s² + T_q + s ≤ s² + t²/2 + s,

and 2U_2(k) − 2U_q(k) ≥ t²/2 + t > 0, since n − s = t ≥ 1. This contradicts Step 1. ∎

## Where the hypotheses are used

- **q odd**, twice. Step 3: r ≢ −r, which gives the factor 1/2 in T_q. Step 4: q^k | 2a iff q^k | a. For q = 2 both fail, as they must.
- **E finite.** `refine` is defined only for finite E. Then D and P(E) are finite, so the number of classes is bounded and the loop stops (Step 1). In the proof, finiteness makes n, s, t, A and U finite, so that s < n and the subtraction n − s make sense. Nothing is claimed for infinite E, and nothing about a truncation transfers to the infinite set.
- **E nonempty.** 2 ∈ P(E); m exists, as a minimum over E (Step 2); and t ≥ 1.
- **The doubles a + a are in the structure.** Without the pairs a = b, the difference 2U_2(k) − 2U_q(k) would be t² − T_q − t, which can be 0 (t = 1, T_q = 0; or t = 2, T_q = 2), so this argument would fail for t ≤ 2. The claim itself fails then: for E = {1, 5} with only the triple 1 + 5 = 6, D = {1, 5, 6}, and the primes 2 and 3 each divide only 6, once, so they have the same signature in every round and share a colour (by hand; not in the test).

The proof uses only membership in E, the numbers U(d) and the exponents. These reach the primes' colours after two rounds: round 1 puts [d ∈ E] and U(d) into the colour of d, and round 2 puts them into the colours of the primes. So 2 is already isolated after at most two rounds. (By hand; the test looks only at the final colouring.)

## Edge cases

| Case | What happens |
| --- | --- |
| E = {1} | D = {1, 2}, P(E) = {2}: there is no odd q. |
| E = {a} | An odd q ∈ P(E) divides a. If A_2 = A_q, then n = t = 1, s = 0, U_2(m + 1) = 1 (from 2a) and U_q(m + 1) = 0. |
| 1 ∈ E | 1 has no primes, but it counts in n and in the pairs. Then m = 0 for every p, and a′ = 1 is one of the t elements. |
| All of E even | m ≥ 1 for p = 2. Either A_q differs, or q^m divides all of E too and the proof runs with k = m + 1. |
| All of E divisible by 2q | The same, with m ≥ 1. Only the a′ matter, and they may be taken with respect to different primes: a = 2^m a′ and a = q^m a″. The proof never compares a′ with a″, only the counts s, t and T. |
| m = 0 | k = 1 and a′ = a. |
| q = 3 | One pair {1, 2} of residues, T_3 = 2 n_1 n_2 ≤ t²/2, with equality iff n_1 = n_2. Example E = {1, 5}: U_2(1) = 3 and U_3(1) = 1, and the bound for 2U_3 is attained. |
| s > 0 | The elements with p^(m+1) | a may be different for 2 and q. Only their number s is used. |
| Elements of E that are also sums | See Step 1: A uses membership, U uses the number of representations. |

## Consistency with C60

In the C60 set, refinement puts the 8 vertex primes, two orbits of H_E, into one class. All 8 are odd. The proof separates 2 from an odd prime and says nothing about two odd primes: for these both sides have the bound T ≤ t²/2, and no contradiction arises. In fact the vertex primes there have equal A and U, as Step 1 requires (tested). So the argument does not prove too much: it gives no support to C46.

## Computational check

`test_C54_two_isolated` in `tests/test_claims.py`. A and U are computed directly from E, by listing pairs, not from the colours. 3,164 sets, 3,101 of them distinct: 10 edge cases, all nonempty subsets of [1, 10], all 1- and 2-subsets of [1, 60], 300 random sets (seed 20261225, some with planted multiples of 2q or scaled by (2q)^m), and the C60 set.

- For every odd q ∈ P(E), (A_2, U_2) ≠ (A_q, U_q).
- Whenever A_2 = A_q, the formula for U_2(m + 1) and the bound for U_q(m + 1) hold. This case occurs for 1,533 pairs (E, q), counted over the 3,164 sets: 467 with m = 0, s = 0; 1,031 with m = 0, s > 0; 24 with m > 0, s = 0; 11 with m > 0, s > 0. The bound is attained 463 times.
- `refine.refine` gives 2 a colour that nothing else has.
- Step 1 against the code: primes with the same stable colour have equal A and U. In 918 of the sets some class has at least two primes, so this is not vacuous.

The test prints these counts but does not assert them. It asserts only that each of the four (m, s) cases, an attained bound and a merged class occur.

These are finite checks of the steps. They do not replace the proof.

## Not checked

- No human review, and no Lean version.
- The two-round remark is by hand only.
- `refine` gets its factorisations from `sympy.factorint`; the statement assumes that they are correct.
- Nothing about infinite E.

## Follow-up (not done here)

- Integration: put the proof into the note, and state the refinement rule there first (one addition triple per unordered pair, a = b included; the signature of an element lists the pairs that sum to it). Step 1 needs both, and it is the only step that depends on the code.
- C56. If C54 is proved, the hypothesis "whenever the stable colouring gives 2 its own colour" in C56 is automatic for finite nonempty E. C56 itself does not follow: its implication S1–S8 ⇒ C46d is still only a sketch in drafts/2026-12-14-pinning.md.
- drafts/2026-12-14-pinning.md still lists "a proof of K3" under *What was not tried*, and the note (Question 3, What is open (b)) calls C54 a conjecture. Both are left for an integration session after review.

*2026-12-25, integration:* the first and third points are done. C56 is unchanged: still a sketch, still CONJECTURE.

*2026-12-26:* C56 is now proved in the note and PROOF (reviews/2026-12-26-C56-integration.md). Its proof uses C54 twice.
