# Review: C69 in the note (Theorem (profinite times Sym(ℕ)))

Scope: the working copy of `note/partial-addition-symmetry.md` and row C69 of `claims.md`, on top of 20c948c. The reviewer (claim-reviewer agent, read-only) ran nothing and was asked to re-derive the proof from the note alone before opening the row, the draft or the earlier review. The session that commissioned the review gave no opinion. The report is given in full; its quotations are from the text before the fixes. The last section is the session's.

## Report (claim-reviewer, 2026-12-29)

**Verdict.** No, there is no gap or error in the integrated proof. It is complete and proves exactly the stated Theorem, and it supports raising C69 to PROOF. I have three minor findings, all in the text around the proof or in the ledger.

Files read, all under `/Users/aarongreen/partial-addition-symmetry/`:
- `note/partial-addition-symmetry.md`
- `claims.md`
- `drafts/2026-12-29-Q2-free-primes.md`
- `reviews/2026-12-29-proof-Q2.md`
- `tests/test_claims.py` (imports; lines 750–1024, the C40, C41, C42 and C69 tests)
- `scripts/profinite.py`
- `README.md` in full, and the `profinite.py` row of `scripts/README.md`

### Reading order

I kept to the prescribed order.

1. In the note, I first read Setup, the Structure section up to Colour refinement, Part B up to the end of Profinite products, and the last section of Appendix C. I re-derived the Theorem from these alone.
2. I then read the rest of the note, for (c) and (d).
3. Only after that did I open `claims.md`, the draft, the earlier review, the tests and the script.

Commit titles in my starting context mentioned an earlier review with "one gap and three minor findings fixed". I did not know their content before step 3.

All arithmetic is by hand. I ran no code, tests or git commands.

### Steps re-derived

| Step | Result |
| --- | --- |
| Stage 1 | Correct. D_(<1) = {1, 2} and Δ_(<1) = Λ_(<1) = ∅, so (C) and (L) are empty. (S) starts at n = 2. f_1 > 1 is required explicitly. |
| Order of definitions | Correct. Step 1 uses only data from stages < n. Step 2 uses C_n and earlier sets. Step 3 uses D_(<n+1) and Δ_(<n+1), which exist once f_n and C_n are chosen. (S) at stage 2j + 1 refers to Δ_(<2j) and Λ_(<2j), fixed earlier. |
| Steps 1 and 3 possible | Correct. Each excludes finitely many primes. |
| Δ_(<n) ∩ Λ_(<n) = ∅ | Correct in both index orders: k ≤ i by step 3 at stage i, k > i by step 1 at stage k. |
| Moduli pairwise coprime | Correct. For a prime q constrained by (S), stage 2j needs q ∉ C_(2j), Δ_(<2j), Λ_(<2j). Stage 2j + 1 also needs q ∉ C_(2j+1) and q ≠ z_(2j). Each is given by step 1, the case split or step 3. |
| Exclusions on z_n | Every one the proof uses is stated in step 3: divides nothing in D_(<n+1), not in Δ_(<n+1), not in Λ_(<n), in no pair j ≤ n, odd. |
| (F1′) | Correct. C_n and z_n avoid pair j for n ≥ 2j, so both statuses are settled by stage 2j. No prime has both. |
| (F2) | Correct. It uses (A), f_n > 1 and E = {1} ∪ {f_n}. |
| E pinned | Correct (details in (b)). |
| Profile of C_k | Correct (details in (b)). |
| Zero profile of z_i | Correct. The two bullets and D_(<i+1) cover all of D by (F2). The case l ≤ i < n uses f_l + 1 ∈ D_(<i+1), hence 1 ∈ E. |
| Every prime outside Λ in reach | Correct. For p undesignated and not free, and q ∈ C_k, the pair {p, q} has index j > k, so q ∈ Δ_(<2j). The pair is never skipped and falls in the exactly-one case. This uses only that some C_k is nonempty. |
| Separation | Correct. The four cases cover every pair not inside one C_k and not inside Λ. In the last case the designated prime does not divide s, by the case list for f_l + f_n. |
| Conclusion | Correct. The classes are {2}, the C_k, Λ and singletons, and Lemma 5 gives the full product. Λ is infinite because the z_n are distinct. |
| Topology | Correct. A basic neighbourhood of the identity fixes finitely many primes, so it restricts finitely many factors. This is the product topology, with finite discrete Sym(C_k). |

**Edge cases**
- c_k = 1 for all k gives Sym(Λ) with E infinite and pinned. No step uses c_k ≥ 2.
- The prime 2 is alone in its class, since 2 ∈ D and all other primes are odd.
- A free prime 3 is fine whenever step 3 admits it. All elements of D are then ≡ 1 or 2 mod 3.
- A pair with one free prime is separated by zero against nonzero profile. A pair with two free primes lies in one class, as intended.

### Answers

**(a) The two unreviewed texts: both correct.**

*Example modulo 101*
- 2485 = 4·621 + 1, and 2485 − 35 = 2450 = 2·35². So (A) and (B) hold with C_1 = {5, 7}, which step 1 allows.
- 101·24 = 2424 gives f_1 ≡ 61. Then 2f_1 = 4970 ≡ 21 and f_1 + 1 ≡ 62.
- With f_2 ≡ 1: 2f_2 ≡ 2, f_2 + 1 ≡ 2, f_1 + f_2 ≡ 62. The nine listed elements are all of D_(<3), and the nine residues are right.
- An admissible z_1 exists, for example 13. It is not in pair 1 or C_1, and 2485, 2486, 4970 ≡ 2, 3, 4 mod 13.
- f_2 exists, since its moduli are pairwise coprime.
- 101 passes every other exclusion of step 3 at stage 2: not in C_1, not in C_2 (step 1, pair 1), not z_1. Only the pair condition excludes it.
- The contradiction is real. Pair 1 contains no prime of Λ_(<2) = {z_1}, so (S) is not skipped at stage 3. It asks for −1 mod 101 while (L) asks for 1.
- The draft's shorter version is also correct.

*Remark 1 of the draft*
- ρ_n > 2·max E_n implies that ρ_n divides nothing in D(E_n).
- f_n ≡ 1 mod ρ_(n−1) and f_n > 1 give f_n > ρ_(n−1), so the ρ_n increase and are distinct. With the two stated exclusions, step 3 holds.
- Excluding only pairs with 2j ≤ n is enough. Coprimality at stage 2j + 1 and (F1) use the exclusion only for n ≥ 2j.
- The last sentence is right: in every non-skipped case f_(2j) ≡ 1 mod q, so q < f_(2j) < ρ_(2j).

**(b) Parts taken over by reference: they apply unchanged, and the reasons given are complete.**
- *Pinning.* It uses φ(1) = 1, φ(E) = E and additivity on (f_n, 1) (Lemma 1, 1 ∈ E), f_n ≠ 1, φ(2) = 2 (Lemma 3) and v_2(f_n + 1) = n from (A). The note names all of these.
- *(F2).* See the table.
- *Case list for C_k.*
  - D_(<k): step 1.
  - f_k, 2f_k: (B), p odd.
  - f_n, 2f_n, f_n + 1 for n > k: (C).
  - f_k + 1: (B).
  - f_l + f_n: l < n = k uses f_l ∈ D_(<k). l < k < n uses f_l + 1 ∈ D_(<k). l = k < n gives 1. k < l gives 2.
- 1 ∈ E is used here only through the definition of D_(<k), so nothing is missing.
- "(S) constrains no designated prime" follows from (F1′), which stands before it.

**(c) No passage of the note or of `claims.md` still calls Question 2 open, and none is made false by the Theorem.**
- I read the whole note except part of the References in detail, and all of `claims.md`.
- "Whether prescribed classes occur is still open" (Q2) refers to Q3 and is correct.
- The new sentences are true where they stand:
  - *Summary.* "Every such product" includes finite products, through c_k = 1 for k > K.
  - *Certificates.* F₀ = {1} and v_2(f_n + 1) = n, so condition (3) holds. That condition is proved for infinite E too.
  - *Paragraph after the covering Proposition.* True.
  - *Q2, the new table row, the new Open checks row.* True. By (F1′), "skip pairs with a free prime" is exact.
- Rows C14, C40, C41 and C42 remain correct. C42's "for this E no prime has the zero profile" is about the C40 set.
- Two places are true but slightly behind (F2, F3).

**(d) Notation: no clash and no leftovers.**
- Λ, z_n, (L) and (F1′) are not used elsewhere in the note. An unindexed z occurs locally for the rank of apparition (Part A) and as a variable in Step 2 of the whole-group proof.
- The new section contains no R, ρ, (R), E_n or D(E_n). The note's other uses of ρ are the restriction map, ρ_E(N) and the pinning quotient, so the renaming avoids a real clash.
- The list of renamings in the C69 row is right and complete for draft against note. The script docstring, a test comment and `scripts/README.md` also keep R; the row mentions only r_n for them. This is harmless.

**(e) Confirmed.**
- There is no claim of novelty, and Open checks says that no literature search was made.
- The new section does not mention truncation tests. The sentence on truncations in Part B is about C40 and is correctly limited.
- There is no claim beyond the draft. Two small additions are not in the draft, and both are correct: the check that 101 passes the other exclusions, and the remark that this E satisfies condition (3).

**(f) The row's claim equals the Theorem in the note.**
- Tier: "PROOF (uses Lemmas 1, 3, 5)" is honest. Lemma 4 only names the two factors, and the row says so. The parts of C40's proof used by reference rest on the same lemmas, and C40 is named under "depends on". Adding "and parts of the proof of C40" would be more explicit but is not required.
- Tests: they build the construction as stated, including the skip in (S) and the order of the exclusions. The row correctly calls them sanity checks on truncations, not evidence for the infinite statement.
- Status: see F1.

### Findings

**F1 (minor; `claims.md`, C69, Tier and Status).** Out of date, as you announced.
- At fault: "CONJECTURE (proof in draft, reviewed by claim-reviewer only, no human read)" and "no literature search; not in the note; human read pending".
- Tier fix: "PROOF (uses Lemmas 1, 3, 5)".
- Status fix: keep the draft review, then "integrated into the note 2026-12-29; reviewed there (claim-reviewer; [this file]: no gap, three minor findings); raised from CONJECTURE to PROOF on that review; no literature search (listed in the note's Open checks); human read pending".
- The claim's opening words "Question 2, open part" could become "Question 2, second part".
- Commit the row together with the note. Until then the note states as a theorem what the ledger calls a conjecture.

**F2 (minor, optional; note, opening of Part B).**
- At fault: "They realize every finite group and every countable product of finite symmetric groups, and they can defeat colour refinement." and "The theorem on products is elementary."
- Both are true, but there are now two theorems on products, and the Summary mentions the second.
- Fix: "… every countable product of finite symmetric groups, also times Sym(ℕ), …" and "The theorems on products are elementary."

**F3 (minor, optional; `claims.md`, C48).**
- At fault: "The note's pinning steps are instances: powers of 2 and even perfect numbers S1; m_n and f_n S3 (v_2(a + 1)); Fibonacci and Lucas S4."
- The note now also lists the thin rigid set (C59) and the C69 set as instances of (3).
- Fix: "m_n, f_n and the sets of C59 and C69 S3".

### Not checked

- That the tests pass, and results only a run shows (for example 157 as the only prime caught in the second control).
- The git diff and branch. I read the working copy, so I cannot say which sentences are new beyond what you named.
- Novelty and prior art.
- The other proofs in the note. I read them only for (c) and (d).
- Whether the draft's pre-registration section is unchanged since 5d3792c.

## Fixes made (integration session, 2026-12-29)

- **F1.** Fixed: tier and status rewritten as proposed, and the claim now opens with "Question 2, second part". The row, the note and this file are in one commit.
- **F2.** Fixed: the opening of Part B names the products times Sym(ℕ), and says that the theorems on products are elementary.
- **F3.** Fixed in row C48. Its tier and claim are otherwise unchanged.
- The proof in Appendix C was not changed after the review. The fixes were not sent back for a re-read; they change one passage at the opening of Part B and ledger text.
- **Checked by the session, by running code:** the residues of the example modulo 101, and one concrete choice of z_1, C_2 and f_2 for which 101 passes every condition of step 3 except the pair condition (z_1 = 13, C_2 = {37, 41}). This concerns the example only.
- **Tier.** Raised from CONJECTURE to PROOF: this review re-derived the integrated proof from the note alone and found no gap, and it covered the two texts that the earlier review had not seen. Still unchecked, and named in the status: human read; literature search.
