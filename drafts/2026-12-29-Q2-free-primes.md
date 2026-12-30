# Question 2, open part: a pinned E with G_E = ∏_k Sym(C_k) × Sym(R), R infinite (discovery notes, 2026-12-29)

Status: pre-registration. Claim: C69 (CONJECTURE). Discovery session: this draft adds a row to `claims.md`, a script extension and tests; it does not edit the note or raise any tier.

*Status update, added after the pre-registration section was committed (5d3792c; this line is the only change above the proof):* proof, truncation checks and a claim-reviewer review below (reviews/2026-12-29-proof-Q2.md: the proof is sound; one gap and three minor points in the text around it, all fixed). C69 stays at CONJECTURE; no human read yet.

*Update 2026-12-29 (integration):* the Theorem and its proof are in the note, Appendix C (Profinite products: proofs and the answer to Question 2), with a pointer in Part B, and C69 is raised to PROOF after a second claim-reviewer review (reviews/2026-12-29-C69-integration.md: no gap). The note renames R to Λ, ρ_n to z_n and condition (R) to (L). Where this draft and the note differ, the note is current. No literature search; human read pending.

## Pre-registration (written before the proof is written out or any computation is run)

This section is not edited after its commit. Later sections may only add to it.

### Background, checked against the repo on 2026-12-29

- C40 (PROOF; the note, Part B, Profinite products, Theorem "G_E can be infinite and profinite"; first proof in drafts/2026-12-13-Q2-profinite.md): for any sizes c_k ≥ 1 there is an infinite E = {1} ∪ {f_n} with G_E = ∏_k Sym(C_k) exactly. Stage n chooses C_n (step 1: c_n odd primes, none dividing an element of D_(<n), none in Δ_(<n) = C_1 ∪ … ∪ C_(n−1), none in a pair {r_j, r′_j} with j ≤ n), then f_n > 1 with (A) f_n ≡ 2^n − 1 mod 2^(n+1), (B) f_n ≡ ∏C_n mod (∏C_n)², (C) f_n ≡ 1 mod every p ∈ Δ_(<n), and (S) at stages 2j, 2j + 1 a condition for the pair j that depends on which of its primes lie in Δ_(<2j). The enumeration of pairs is fixed before the construction starts.
- C42 (PROOF; the note, Proposition "covering does not force triviality"): the C40 set is covering. An undesignated odd p is reached through a pair {p, q} with q designated.
- Lemma 4: G_E = H_E × Sym(P ∖ P(E)). Lemma 5: for pinned E, G_E is the product of Sym(C) over all profile classes, the class of the zero profile, P ∖ P(E), included.
- The note, Q2, asks whether such an E can also leave infinitely many primes free, and says that the congruence choices of C40 do not control this.
- Next free claim ID: C69 (C70 appears only inside a URL).

### Claim (C69, as pre-registered)

For any sizes c_1, c_2, … ≥ 1 there are an infinite pinned set E, disjoint sets C_k of c_k odd primes, and an infinite set R of odd primes disjoint from every C_k, with

  G_E = ∏_k Sym(C_k) × Sym(R) exactly, every prime outside R ∪ ⋃_k C_k fixed.

With every c_k = 2, G_E ≅ (Z/2)^ℕ × Sym(ℕ). So Q2 would be answered yes, for any prescribed sizes. The C_k and R are chosen by the construction; nothing is claimed about prescribed classes (Q3).

### Construction, as sketched in the task

After f_n is fixed, choose a prime r_n > 2·max(E so far) that is not designated, not yet processed by (S), and larger than every prime processed so far. R = {r_1, r_2, …}. At every later stage m, for each r_i already chosen, require f_m ≢ 0 and f_m ≢ −a (mod r_i) for every earlier a ∈ E, 1 included. Then r_i should divide no element of D. (S) pairs only primes outside R.

### Points noticed on reading, to be settled in the proof

1. **The count of forbidden residues.** The sketch asks that r_i exceed the number of forbidden residues, |E so far| + 1. But r_i is fixed at stage i while E grows, so this fails for every r_i from some stage on. Another reason is needed why an allowed residue always exists. Candidate: residue 1 is always allowed, because 1 ≡ −a mod r_i would mean r_i ∣ a + 1 ∈ D for an earlier a ∈ E. Then f_m ≡ 1 mod r_i can be imposed outright, in the same form as (C).
2. **C_m must avoid the earlier free primes.** The sketch says r_n is not designated when it is chosen, but not that later sets C_m avoid R. C40's step 1 does not give this: r_i divides no element of D_(<m), so it passes the freshness test. Without the exclusion, (B) and the condition mod r_i can clash.
3. **The enumeration.** If (S) enumerates the pairs of primes outside R, the enumeration depends on later choices, and "pair j with j ≤ n" in step 1 may not be determined at stage n. Candidate: keep C40's fixed enumeration of all pairs and let (S) impose nothing on a pair that already contains a free prime.
4. **The zero class must be exactly R.** C40's separation argument allows one prime with the zero profile. Here such a prime outside R would join the class R, and the group would be ∏ Sym(C_k) × Sym(R ∪ {p}). So it must be shown that every prime outside R divides an element of D. This is C42's covering argument, restricted to P ∖ R; it becomes part of the proof.

### Checks planned

- Every CRT system has pairwise coprime moduli and admissible residues, at every stage.
- Pinning, the case list for C_k, and (S) with its exactly-one case, redone with the new conditions in place.
- P(E) = P ∖ R, both inclusions.
- Where the failure of covering (C42) matters.
- Edge cases: the element 1, doubles, c_k = 1, the first stage, small r_i.

The claim fails, or is weakened in the row, if any of these fails: a stage with incompatible conditions, a prime outside R with the zero profile, or a pair outside R that no element of D separates and that does not lie in one C_k.

### Planned computation (truncations only; not evidence for the infinite statement beyond the case analysis)

Extend `scripts/profinite.py` to build E_N with free primes; tests `test_C69_*` in `tests/test_claims.py`:

- every r_i chosen divides no element of D(E_N);
- `profinite.check` passes, and the processed pairs are separated;
- control: the congruences mod r_i dropped; some r_i then divides an element of D(E_N).

Expected difficulty: with r_n > 2·max(E so far) at every stage, log f_n at least doubles from stage to stage, so only short truncations can be built this way. Longer ones need free primes at few stages, or a weaker size condition on r_n, if the proof allows one. The control relies on accidental divisibility, which is likely only for a small r_i.

### Out of scope

Prescribed classes (Q3), infinite classes among the C_k, non-pinned E, any edit of the note.

## Proof (added after the pre-registration commit 5d3792c)

Each step says how it relates to C40's proof (the note, Part B, Profinite products): **[same]**, **[changed]** or **[new]**.

### Changes from the sketch

All four points noticed on reading turned out to matter. The claimed result stands.

1. **Residue 1 replaces the count.** The sketch's condition "r_i exceeds |E so far| + 1" fails for each fixed r_i once m + 1 ≥ r_i, where m is the stage. It is not needed: if r_i divides no element of D_(<m), then residue 1 is allowed at stage m, since 1 ≢ 0, and 1 ≡ −a mod r_i would give r_i ∣ a + 1 ∈ D_(<m). So the construction imposes f_m ≡ 1 mod r_i outright, condition (R) below.
2. **C_n must avoid R_(<n)**, added to step 1. Without it the construction can break: with least choices and c_k = 2, r_1 = 17, and 17 is also the first prime that C40's step 1 accepts for C_2. Then (B) asks for f_2 ≡ 0 mod 17 and (R) for f_2 ≡ 1.
3. **The enumeration stays as in C40**, over all pairs of odd primes, and (S) skips a pair that contains a free prime. Every pair outside R is still handled, at its own index, and "pair j with j ≤ n" keeps its meaning in step 1.
4. **Every prime outside R must be shown to be in reach.** This is a new step, C42's covering argument restricted to P ∖ R. Separation alone would leave room for one more prime in the class of the zero profile.

The size condition r_n > 2·max(E so far) is stronger than needed. Of the size of r_n, the proof uses only that r_n divides no element of D built so far; the sketch's choice is one way to get this (Remark 1). The other exclusions of step 3 are still needed: not designated, not free already, and in no pair j ≤ n.

### Statement

**Theorem (C69).** For any sizes c_1, c_2, … ≥ 1 there are an infinite pinned set E, disjoint sets C_k of c_k odd primes, and an infinite set R of odd primes, disjoint from every C_k, with G_E = ∏_k Sym(C_k) × Sym(R), fixing every other prime. With every c_k = 2, G_E ≅ (Z/2)^ℕ × Sym(ℕ).

### Construction

Fix an enumeration {r_j, r′_j}, j ≥ 1, of all unordered pairs of distinct odd primes. **[same]** To avoid a clash of letters, write ρ_n for the free prime chosen at stage n (the r_n of the sketch and the script). Write

- E_n = {1, f_1, …, f_n}, D_(<n) = D(E_(n−1)), Δ_(<n) = C_1 ∪ … ∪ C_(n−1), as in C40;
- R_(<n) = {ρ_1, …, ρ_(n−1)}. **[new]**

At stage n ≥ 1:

1. **[changed]** Choose a set C_n of c_n odd primes, none dividing an element of D_(<n), none in Δ_(<n), none in a pair j with j ≤ n, *and none in R_(<n)*.
2. Choose an integer f_n > 1 with
   - (A) f_n ≡ 2^n − 1 mod 2^(n+1); **[same]**
   - (B) f_n ≡ ∏C_n mod (∏C_n)²; **[same]**
   - (C) f_n ≡ 1 mod p for every p ∈ Δ_(<n); **[same]**
   - (R) f_n ≡ 1 mod ρ for every ρ ∈ R_(<n); **[new]**
   - (S) **[changed]** if n ∈ {2j, 2j + 1} with j ≥ 1, a condition for pair j. *If the pair contains a prime of R_(<2j), none.* Otherwise as in C40: if both primes lie in Δ_(<2j), none; if exactly one does, f_(2j) ≡ 1 and f_(2j+1) ≡ −1 modulo the other; if neither does, the same modulo r_j, and f_(2j) ≡ f_(2j+1) ≡ 1 modulo r′_j.
3. **[new]** Choose an odd prime ρ_n that divides no element of D(E_n), is not in Δ_(<n+1) = C_1 ∪ … ∪ C_n, not in R_(<n), and not in a pair j with j ≤ n.

The last exclusion in step 3 does not follow from the first. Take pair 1 = {101, 3} with r_1 = 101, C_1 = {5, 7} and f_1 = 2485 (≡ 1 mod 4 and ≡ 35 mod 35²). Then (S) gives f_2 ≡ 1 mod 101, and modulo 101 the elements 1, 2, f_1, 2f_1, f_1 + 1, f_2, 2f_2, f_2 + 1, f_1 + f_2 of D(E_2) are 1, 2, 61, 21, 62, 1, 2, 2, 62. So 101 divides none of them. With ρ_2 = 101, stage 3 would need f_3 ≡ 1 by (R) and f_3 ≡ −1 by (S), modulo 101. (The proof uses the exclusion of pair j from ρ_n only for n ≥ 2j; j ≤ n is kept to match step 1.)

Let E = {1} ∪ {f_n : n ≥ 1} and R = {ρ_n : n ≥ 1}. Call a prime *designated* if it lies in some C_k and *free* if it lies in R.

*Steps 1 and 3 are possible.* Each excludes finitely many primes. Step 1 differs from C40 by the finite set R_(<n).

*Step 2 is possible.* **[changed]** The moduli are pairwise coprime:

- 2^(n+1) is the only even one.
- C_n is disjoint from Δ_(<n) and from R_(<n), by step 1.
- Δ_(<n) and R_(<n) are disjoint. Take ρ_i and C_k with i, k < n. If k ≤ i, step 3 at stage i keeps ρ_i out of C_k. If k > i, step 1 at stage k keeps C_k away from ρ_i.
- The ρ_i are distinct, by step 3.
- Let q be a prime constrained by (S) at stage n ∈ {2j, 2j + 1}. By the case split, q is in neither Δ_(<2j) nor R_(<2j). As j ≤ 2j ≤ n, q is not in C_(2j), C_(2j+1) (step 1) and not equal to ρ_(2j) (step 3). So q is not in C_n, Δ_(<n) or R_(<n). The two primes of a pair are distinct.

So the Chinese remainder theorem gives a residue class, and it contains infinitely many integers f_n > 1. Each prime modulus carries one prescribed residue, so no residues have to be counted.

*Two facts.*

- (F1) **[changed]** A prime of pair j that is in neither Δ_(<2j) nor R_(<2j) is never designated and never free: C_n and ρ_n avoid pair j for every n ≥ j, in particular for n ≥ 2j. So for a prime of pair j, "designated" means "in Δ_(<2j)" and "free" means "in R_(<2j)". Also, no prime is both designated and free, by the disjointness above.
- (F2) **[same]** By (A) the f_n are odd and distinct, and none is 1. So D = {1, 2} ∪ {f_n, 2f_n, f_n + 1 : n ≥ 1} ∪ {f_l + f_n : l < n}.

### E is pinned [same]

Let φ ∈ G_E. φ(1) = 1 and φ(E) = E (Lemma 1), and φ is injective, so φ(f_n) = f_j for some j. φ fixes 2 (Lemma 3, E being nonempty), and its prime permutation maps odd primes to odd primes, so φ preserves v_2. As 1 ∈ E, φ(f_n + 1) = f_j + 1. By (A), j = v_2(f_j + 1) = v_2(f_n + 1) = n. This uses only (A) and 1 ∈ E, and neither changed. By Lemma 5, G_E is the product of Sym(K) over all profile classes K.

### Each C_k lies in one class [same]

Let p ∈ C_k; p is odd. The list is C40's. It uses step 1 for D_(<k), (B) at stage k and (C) at the stages n > k, and none of these changed for p. Condition (R) concerns other primes, since C_k ∩ R = ∅.

- Elements of D_(<k), which contains 1 and 2: not divisible by p, by step 1.
- f_k and 2f_k: valuation 1, by (B).
- f_n and 2f_n, n > k: ≡ 1 and 2, by (C).
- f_n + 1: ≡ 1 for n = k, and ≡ 2 for n > k.
- f_l + f_n with l < n and n ≥ k: if n = k, ≡ f_l, and f_l ∈ D_(<k). If l < k < n, ≡ f_l + 1, and f_l + 1 ∈ D_(<k). If l = k, ≡ 1. If l > k, ≡ 2.

So p has valuation 1 at f_k and 2f_k, and 0 elsewhere in D.

### Every free prime has the zero profile [new]

Let ρ = ρ_i; ρ is odd.

- Elements of D(E_i), which contains 1, 2, every f_n, 2f_n and f_n + 1 with n ≤ i, and every f_l + f_n with l < n ≤ i: not divisible by ρ, by step 3.
- f_n, 2f_n and f_n + 1 with n > i: ≡ 1, 2 and 2 mod ρ, by (R).
- f_l + f_n with l < n and n > i: if l ≤ i, ≡ f_l + 1 mod ρ, and f_l + 1 ∈ D(E_i), so ρ does not divide it. If l > i, ≡ 2.

By (F2) this is all of D. So R ⊆ P ∖ P(E).

### Every prime outside R is in reach [new; C42's argument on P ∖ R]

- 2 = 1 + 1 ∈ D.
- p ∈ C_k divides f_k ∈ D.
- Let p be odd, not free and not designated. Pick a designated prime q, say q ∈ C_k; one exists since c_1 ≥ 1. Then q ≠ p, and {p, q} is pair j for some j. Step 1 at stage k excludes the pairs with index ≤ k, so k < j < 2j and q ∈ Δ_(<2j). Neither p nor q is free, so the pair contains no prime of R_(<2j), and (S) does not skip it. p is not designated, so exactly one prime of the pair lies in Δ_(<2j). By (S), f_(2j) ≡ 1 and f_(2j+1) ≡ −1 mod p, so p divides f_(2j) + f_(2j+1) ∈ D.

Together with the previous step, P(E) = P ∖ R. So R is exactly the class of the zero profile.

### Every other pair of primes is separated [changed]

Take two distinct primes that lie neither in one C_k nor both in R.

- *One is free, the other is not* **[new]**: the free one has the zero profile, and the other does not, by the last two steps.
- *Neither is free, and one is 2* **[same]**: 2 ∈ D, and the other prime is odd.
- *Neither is free, p ∈ C_k and p′ ∈ C_l with k ≠ l* **[same]**: p divides f_k, and p′ does not, by the case list for C_l.
- *Neither is free, both odd, and not both designated* **[changed]**: the pair is {r_j, r′_j} for some j. It contains no prime of R_(<2j), so (S) does not skip it. By (F1), a prime of the pair is designated exactly when it lies in Δ_(<2j), so the "both" case does not occur. Let s = f_(2j) + f_(2j+1) ∈ D.
  - Exactly one is designated: the other divides s, by (S). The designated one lies in some C_k and has valuation 0 at every sum f_l + f_n with l < n, by the case list for C_k.
  - Neither is designated: r_j divides s, while s ≡ 1 + 1 = 2 mod r′_j, and r′_j is odd.

### Conclusion

The profile classes are {2}, the sets C_k, the set R, and singletons. E is pinned, so Lemma 5 gives G_E = ∏_k Sym(C_k) × Sym(R), and every prime outside R ∪ ⋃_k C_k is fixed. In the form of Lemma 4: H_E = ∏_k Sym(C_k), and Sym(P ∖ P(E)) = Sym(R).

R is infinite, since every stage adds a new prime to it, so Sym(R) ≅ Sym(ℕ). The sets C_k and R are disjoint, so the topology of Sym(P) induces the product topology on G_E, and G_E ≅ ∏_k S_(c_k) × Sym(ℕ) as topological groups. The first factor is profinite, and it is infinite exactly when infinitely many c_k ≥ 2. With every c_k = 2, G_E ≅ (Z/2)^ℕ × Sym(ℕ). ∎

G_E itself is not profinite, since Sym(ℕ) is not compact. It falls under the third case of the trichotomy after Lemma 5, with C = R.

### Remarks

1. **The sketch's choice, with the pair condition of step 3, is an instance.** Suppose ρ_n > 2·max E_n, with ρ_n neither designated nor in a pair j ≤ n. Every element of D(E_n) is positive and at most 2·max E_n, so ρ_n divides none of them. For n ≥ 2, f_n ≡ 1 mod ρ_(n−1) and f_n > 1 give f_n > ρ_(n−1), so the ρ_n increase and ρ_n ∉ R_(<n). So step 3 holds. The sketch excludes only primes already processed by (S), that is, pairs with 2j ≤ n, where step 3 excludes all pairs with j ≤ n. That is enough too, since the proof uses the exclusion of pair j from ρ_n only for n ≥ 2j. Under the size condition the clash described after step 3 cannot occur: a prime q constrained by (S) has f_(2j) ≡ 1 mod q and f_(2j) > 1, so q < f_(2j) < ρ_(2j).
2. **Other residues.** The sketch allows any f_m with f_m ≢ 0 and f_m ≢ −a mod ρ_i. The invariant "ρ_i divides no element of D(E_n)" is then all that is needed, and the allowed set is never empty, because it contains 1. Fixing residue 1 loses nothing and makes (R) the same condition as (C).
3. **Where the failure of covering matters.** E is not covering, by design: P(E) = P ∖ R.
   - C42 is about the C40 set, which has no free primes. It is not affected, and the present E is no example for Q1.
   - C40's proof nowhere uses covering.
   - What is needed here is covering relative to R: every prime outside R is in reach. Otherwise a further prime could join the class R, and the group would be ∏_k Sym(C_k) × Sym(R ∪ {p}).
   - The remark in drafts/2026-12-13-covering.md that the C40 set cannot supply the Sym(ℕ) factor stays true. The set here is a different one.
4. **Fewer free primes.** If step 3 is carried out only at the stages n in some set T ⊆ ℕ⁺, the proof is the same and |R| = |T|. T = ∅ is C40. The truncations below with free primes at a few stages are of this kind.
5. **Not claimed.** The classes C_k and R are chosen by the construction. Whether a prescribed partition occurs (Q3) stays open. Nothing here was searched for in the literature.

### Edge cases

| Case | Where it enters | Why it is fine |
| --- | --- | --- |
| The element 1 | 1 ∈ E, D(E_n) | ρ_i ∤ 1. The sums 1 + f_n are the entries f_n + 1. That 1 ∈ E is also what makes residue 1 admissible: f_l + 1 ∈ D(E_i) |
| 1 + 1 = 2 | D(E_n) | Every ρ_i and every designated prime is odd, so 2 is alone in its class |
| Doubles 2f_n | D | For ρ_i: in D(E_i) if n ≤ i, and ≡ 2 if n > i. For p ∈ C_k: valuation 1 at 2f_k, as p is odd |
| c_k = 1 for some k | Classes | C_k is a singleton class with trivial factor. No step uses c_k ≥ 2 |
| c_k = 1 for all k | Conclusion | G_E = Sym(R) with E infinite and pinned |
| c_1 ≥ 1 | Primes outside R in reach | Gives a designated partner q for every undesignated p. If every c_k were 0, this step would fail; the hypothesis excludes it |
| Stage 1 | Steps 1–3 | Δ_(<1) = R_(<1) = ∅, so (C) and (R) are empty, and (S) starts at stage 2. f_1 ≡ 1 mod 4, and f_1 > 1 is required explicitly. ρ_1 avoids pair 1, C_1 and the prime divisors of D({1, f_1}) |
| Small ρ_i, with ρ_i ≤ m + 1 at a later stage m | (R) | One residue is imposed, so nothing is counted. For example ρ_1 = 17 at the stages m ≥ 16 in the computed run with N = 41 |
| ρ_i = 3 | (R) | Fine if step 3 allows it: 3 divides no element of D(E_i), lies in no pair j ≤ i, and is not in R_(<i). The residues 1 and 2 stay nonzero mod 3. In the script's enumeration 3 lies in pair 1, so it is never free there |
| ρ_(2j) against pair j, half processed | (S) at stage 2j + 1 | Step 3 at stage 2j excludes the pairs with index ≤ 2j, so pair j too. The exclusion is needed (example after step 3) |
| A pair with one or two free primes | (S) | Skipped. One free: separated by zero against nonzero profile. Two free: same class, as intended |
| A prime of a skipped pair that is not free | Separation | It is still handled in its other pairs. It is in reach through a pair with a designated partner, which is never skipped |

### Computation

`scripts/profinite.py`, functions `build_free` and `check(…, free)`. `build` and `check` are unchanged on C40's inputs: compared with the version before this session on four inputs, among them those of `test_C40_finite_stages`. The script tests truncations E_N only. It tests the case analysis, not the infinite statement. There is no random choice: the script always takes the least admissible primes and the least positive CRT solution. (For primes above 2^64, sympy's test is a probable-prime test.)

Two ways to choose ρ_n:

- `least_free`: the least prime that step 3 allows. With a free prime at every stage: N = 41 with c_k = 2, N = 31 with sizes 1, 2, 3 cycling, N = 31 with c_k = 1.
- `large_free`: the least prime above 2·max E_n outside the excluded sets, as in the sketch. The number of digits of f_n about doubles at each such stage (ρ_8 has 904 digits for c_k = 2), so the test uses N = 6 with a free prime at every stage, and N = 31 with free primes at stages 1 to 4 only.

In all of them `check` finds no failure: tags v_2(f_n + 1) = n; each C_k private to f_k and 2f_k; no free prime divides an element of D(E_N); every processed pair j ≤ (N − 1)/2 is separated unless both primes lie in one C_k or both are free; and, for the pairs that (S) does not skip and that are not both designated before stage 2j, exactly one prime divides f_(2j) + f_(2j+1). In the three `least_free` runs the processed pairs include pairs with a free prime, so the skip is exercised. In the `large_free` runs they do not.

Controls, with (R) dropped: `check` reports free primes that divide an element of D(E_31), in the `least_free` run and in the `large_free` run with stages 1 to 4. In the second only ρ_1 = 157 is caught, since an accidental divisor is unlikely for the larger ones; with N = 8 the same control finds nothing. With residue −1 in place of 1 in (R), every ρ_i with i < N divides f_(i+1) + 1. Two more tests show that the exclusions are needed: C40's step 1 alone would put ρ_1 = 17 into C_2, and with ρ_2 = 101 in the example after step 3, the coprimality assertion fails at stage 3.

What the truncations cannot show: that every prime outside R is in reach. In E_N this is checked for the primes of processed pairs only.
