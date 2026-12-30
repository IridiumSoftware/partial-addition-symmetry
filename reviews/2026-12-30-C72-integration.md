# Review: C72 in the note (Proposition (reach for sparse sets), Appendix C)

Scope: the working copy of `note/partial-addition-symmetry.md` and rows C70–C74 of `claims.md`, on top of 4382fba, with the new test `test_C74_reach_values_quoted_in_note`. The reviewer (claim-reviewer agent, read-only) ran nothing. It was asked to re-derive C72(1)–(6) from the note alone before opening `claims.md`, the draft or `reviews/2026-12-29-Q5-reach.md`. The session that commissioned the review named the changed passages and gave no opinion. The report is given in full, with its heading levels shifted down by one; its quotations are from the text before the fixes. The last section is the session's.

## Integration review: C72, rate of reach for the powers of 2 and the Fibonacci numbers (claim-reviewer, 2026-12-30)

Reviewed: the working copy of `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md`, `/Users/aarongreen/partial-addition-symmetry/claims.md` (rows C70–C74, with C21 and C23 for context), `/Users/aarongreen/partial-addition-symmetry/tests/test_claims.py` (`_reach_run` and the C70, C72, C73 and C74 tests), `/Users/aarongreen/partial-addition-symmetry/results/reach.json`, `/Users/aarongreen/partial-addition-symmetry/scripts/reach.py`, `/Users/aarongreen/partial-addition-symmetry/drafts/2026-12-29-Q5-reach.md` and `/Users/aarongreen/partial-addition-symmetry/reviews/2026-12-29-Q5-reach.md`. The tools were read-only: no tests, scripts or git commands were run.

### Verdict

**I found no gap in the proofs of items (1) to (6) as they stand in the note. C72 can be raised from CONJECTURE to PROOF.** All the dependencies the proofs cite hold: statements (a) and (b), the identity (I), lifting the exponent, Fermat, and Lemmas 3, 4 and 5. Every computed value quoted in the new text matches `results/reach.json` and the tests.

There are eleven minor findings and no gaps. None of them touches a C72 proof. Three are worth fixing in the same commit that raises the tier, because each is a sentence in Q5 that is false or too strong when read literally:
- Finding 1: "reach is eventually P ∖ Q′".
- Finding 2: Q5 states the reach at N = 2^K without saying that 1 ∈ E.
- Finding 3: "but not for these two sets".

**Reading order.** I kept to the order, with two small departures. First, I listed the note's headings before reading. Second, my first read of the note (lines 1–125) also took in the Summary, the Motivation and the Colour refinement subsection, and my read of Natural families and Q5 also took in the other Natural-families paragraphs, Q1–Q8 and the first lines of Implications. I opened `claims.md`, the tests, the results, the script, the draft and the earlier review only after re-deriving every item from the note and then reading the rest of the note.

### Steps re-derived (from the note alone, before opening the ledger or the draft)

| Step | Re-derived | Edge cases checked | Result |
| --- | --- | --- | --- |
| Primitive divisors of 2^n − 1 ↔ ord_p(2) = n; of F_k ↔ z(p) = k; different terms give different primes | yes | p = 2 never divides 2^n − 1 | holds |
| (I): F_(m+k) + F_(m−k) = F_m L_k (k even), L_m F_k (k odd), m ≥ k ≥ 0 | yes, from α^(−1) = −β | k = 0, k = 1, k = m (F_0 = 0) | holds |
| Sorting the sums (i − j even; j = 2 through F_1 or F_2; difference 1; difference 3) | yes | i = j; F_6 + F_3 = 10 = 2F_5 | holds; claimed for description only and used in no proof |
| (1) P(E_K) = {2} ∪ {p : ord_p(2) = 2c, 1 ≤ c ≤ K} | yes, both directions | K = 0 (E_0 = {1}, P = {2}, empty sum); the use of 1 ∈ E_K; 2 = 1 + 1 | holds |
| (2) r₂(K) = K + 1 for K = 1, 2; K ≤ r₂ ≤ 1 + S(K) for K ≥ 3 | yes | c_1 = 1 (3), c_2 = 1 (5), c_3 = 0 (63 = 3²·7), so r₂(3) = 3; (a) applied with n = 2m ≥ 4, n ≠ 6 | holds |
| (2) upper bound: p ≥ 2m + 1 and ∏ ∣ 2^m + 1 | yes | — | holds |
| (2) asymptotics: the error in S − log 2·T is below Σ2^(−m) < 1; split at M = K/(log K)²; log(2m + 1) ∈ (log K − 2 log log K, log 3K) | yes | — | holds |
| (2) in terms of N | yes | stated only at N = 2^K, where it is correct; for 2^K < N < 2^(K+1), log₂ N ≤ r₂ can fail (K = 3, N = 15), but the note does not claim that | holds as stated |
| (3) the n − 4 primes of rank 3..n (minus 6 and 12) and h(n) Lucas primes of rank 2m > n | yes | n = 12 (m ≥ 7, so m − 1 ≥ 6); 2m ≥ 13 avoids 6 and 12; the primes of rank 2m divide no F_k with k ≤ n; h(n) for both parities; (n − 4) + h(n) ≥ 3n/2 − 5 | holds |
| (4) \|D(E_n)\| ≤ (n − 1)(n + 2)/2; ω(d) ≤ W(2F_n); W(X) ≤ (1 + o(1)) log X/log log X; log 2F_n ~ n log α | yes | E_n has n − 1 distinct elements for n ≥ 2 | holds |
| (5) E_K pinned; {2} alone; profile = (v_p(2^m + 1))_(m ≤ K); support = odd multiples of c; LTE; k = p separates iff cp ≤ K | yes | K = 0, where ρ₂(0) = 1; p ≠ q needed for v_q(p) = 0; LTE needs p odd, p ∣ 2^c + 1, k odd | holds |
| (6) ρ_E(N) ≤ \|P(E ∩ [1, N])\| | yes | E ∩ [1, N] empty: G = Sym(P), 0 ≤ 0; Lemma 4 holds for empty E | holds |
| Remarks: 29 and 113 (16385 = 5·29·113; order 4 or 28, and 2⁴ ≢ 1, so 28; c = 14; cp = 406); "alone once K ≥ cp" | yes | min(p, q) ≤ p | holds |

### (a) Does each proof prove exactly its item?

- **(1)** Yes, for every K ≥ 0. No gap.
- **(2)** Yes. The exact values for K = 1, 2, the bounds for K ≥ 3, the asymptotics, and the translation to N at N = 2^K all hold. No gap.
- **(3)** Yes, for every n ≥ 12, including both parities and the sub-claim that exactly n − 4 of the primes divide elements of E_n. No gap.
- **(4)** Yes. The asymptotic step for W is sketched but standard and correct. No gap.
- **(5)** Yes, including the formula for ρ₂(K) and K = 0. No gap.
- **(6)** Yes, for every E and every N ≥ 1, including E ∩ [1, N] = ∅. No gap.
- **Remarks.** Correct. The phrase "share a class from N = 2¹⁴ until N = 2⁴⁰⁶" is meant exclusively: they are separated at 2⁴⁰⁶, which is how Q5 and (5) put it.

### (b) Literature

Yabuta's Theorem 1 as quoted gives (a) through z² − 3z + 2 (L = 3, M = 2, coprime, roots 2 and 1) and (b) through z² − z − 1 (the extra exception n = 12). My concern was whether Yabuta's "primitive divisor" also excludes primes dividing (γ − δ)². If it did, F_5 = 5 would be an unlisted exception. The draft's Sources table settles this: it quotes Yabuta, p. 439, with the same definition the note uses ("divides D_n but does not divide D_m for 0 < m < n"). So (a) and (b) follow as stated.

The proofs use (a) only in (2), for n = 2m, and (b) only in (3), for k ≤ n and for 2m. Everything else is elementary: Fermat, the definition of ord and of the rank, (I), and lifting the exponent. Nothing beyond (a) and (b) is imported. One wording point in the paraphrase of Yabuta is finding 7.

### (c) Contradictions and overstatement

- **No contradictions.** No passage in the Summary, the Motivation, Natural families, the Appendix A table, Q9 or Implications is contradicted by the new text. The Motivation's "58 Fibonacci numbers up to 10¹²" counts elements; Appendix B's r₂(40) = 58 counts primes. These do not clash.
- **Q5 says more than is proved, in three places** (findings 1, 2 and 3).
- **Generic sums.** The wording is right everywhere in the note: "no product formula is known to us … none is used". The script docstring still has the old wording (finding 10).
- **Rate.** The note states bounds only. It says no source settles which end of the bounds is the truth, and that the computed range proves nothing. This is honest.
- **Sources.** Bang, Zsigmondy and Carmichael are marked as not read. This is honest.

### (d) Notation

The new symbols are defined locally, and none is misused. There are several local clashes (finding 8):
- The new section uses c_m for the number of primes of order 2m. The dense-end proof in the same Appendix C uses c_m = C(2m, m)/4^m (line 917).
- M is the coefficient in Yabuta's quadratic and also M = K/(log K)² in the proof of (2), in the same section.
- L is Yabuta's coefficient, next to the Lucas numbers L_n in the same section.
- z is the variable of z² − Lz + M, next to the rank z(p) in the same section.
- γ also appears in the dense-end proof (line 888).
- The new ρ₂ sits beside ρ, the restriction map H_E → Sym(E). ρ_E(N) was already there before this change.
- S(K) sits beside S_E and S1–S8.
- T(K) sits beside T(x, y).
- h(n) sits beside h in Thin rigid sets and h_M.
- P(F) for a set F sits next to the Fibonacci numbers F_n.
- K is also a field (Chebotarev) and a colour class (Lemma on refinement).

ω(d) has the same meaning as at line 253. Q′ is used in Part A before it is defined (Appendix A defines it), but that predates this change.

### (e) Numbers

Every value checked against `results/reach.json` and the tests matches:
- r₂(60) = 99, ρ₂(60) = 29, upper bound 301.04; r₂(40) = 58, ρ₂(40) = 25.
- F_60 = 1,548,008,755,920, which lies in [2⁴⁰, 2⁴¹).
- r_F(60) = 906, with 784 primes reached only from generic sums (122 structured), and ρ_F(60) = 609.
- \|D(E_60)\| = 1714 and W(2F_60) = 11 give 18,854. I checked these by hand: the primorial of 11 primes is about 2.0·10¹¹ and of 12 primes about 7.4·10¹², against 2F_60 ≈ 3.1·10¹².
- The lower bound with Lucas factors at n = 60 is 2·60 − 5 − 30 = 85.
- r₂(14) = 15, and the only non-singleton class at K = 14 is [29, 113].
- The ratio range 0.359–0.408: the draft gives 0.3597 at K = 21 and 0.4074 at K = 59, and the test recomputes it from r₂.
- ρ < r exactly for K ≥ 14, and for n = 20 and n ≥ 23 (asserted in the tests).
- Four primes in non-singleton classes at n = 25, where F_25 = 75,025 ≤ 10⁵.

The script's definition of "only from generic sums" (reach minus the primes of E_n and of every non-generic sum, with j = 2 classed as non-generic) matches the note's sorting.

### (f) Ledger

- **C70 (LITERATURE):** honest. It uses the same "eventual reach" wording as Q5 (finding 1).
- **C71 (LITERATURE):** honest. Part (b) states "exactly when n ∉ {1, 2, 6, 12}", which includes an "only if" the note does not state. The row's check column records it as "by inspection". This is harmless but does not match the note (finding 9).
- **C72:** it states what the note states, with three differences (finding 9):
  - Its (6) is restricted to "finite nonempty E_N", while the note proves it for every E and every N ≥ 1.
  - It omits the ρ₂(K) formula of (5).
  - Its tier text says "written in the draft", which is now stale.

  On the proofs now in the note, PROOF is justified.
- **C73 (EVIDENCE):** honest.
- **C74 (COMPUTED):** honest, and `test_C74_reach_values_quoted_in_note` asserts every value the row claims. Its F_60 check (1.5·10¹² < F_60 < 1.56·10¹²) is looser than "≈ 1.55", but F_60 is a fixed integer that `_reach_run` compares exactly with the stored file, so this is not a weakness.

  One computed statement in Appendix B is in no COMPUTED row: that `pinned.pinned_primes` "gives the same counts on all 118 truncations". It is asserted only in the EVIDENCE test for C73 (finding 6).

### (g) References and Open checks

The new entries agree with the ledger and with the draft's Sources table:
- Bang, Zsigmondy and Carmichael are marked as not read, with the statements checked in Yabuta, Theorem 1.
- Yabuta is marked as read.
- The Hasse note (through Moree §9.2 and §9.4.3, and Pappalardi p. 385) matches C70.
- The C72 Open-checks row matches the draft: four web searches, no result on the order of #{p : ord_p(2) ≤ x}, and the originals not read. The draft also counts Stewart's introduction.

There are two small points (finding 11):
- The Hasse row lists "Question 5" as a place where Hasse is cited, but Q5 cites only Part A.
- The note says "density 17/24", while C70 and the draft record a Dirichlet density, with natural density "not re-checked".

### Findings

| # | Severity | Exact sentence at fault | Suggested fix |
| --- | --- | --- | --- |
| 1 | minor (false as worded; C70/Q5) | Q5: "For the powers of 2, reach is eventually P ∖ Q′, of density 17/24 (Part A, Powers of 2)". The same wording is in the C70 row: "(the eventual reach)". Reach at every N is finite, so it is never P ∖ Q′. | "For the powers of 2, the reach of the whole set is P ∖ Q′ (the union of the reaches of the truncations), of density 17/24". Likewise in C70. |
| 2 | minor (Q5 restates C72(1) without its hypothesis) | Q5: "and at N = 2^K it consists of 2 and the primes p with ord\_p(2) = 2c, 1 ≤ c ≤ K." Part A explicitly allows 1 ∉ E. Without 1 the range is c ≤ K − 1, and the lower bound K becomes K − 1. | Insert "with 1 ∈ E, as in Appendix C," after "at N = 2^K". |
| 3 | minor (overstated; this was review finding 5 on the draft, and it has come back in the note) | Q5: "Reach bounds ρ\_E(N) from above, with equality for the primes and the squares but not for these two sets." Equality holds for K ≤ 13, for n ≤ 19, and for n = 21, 22. | "…with equality at every N for the primes and the squares, but not for these two sets: it fails for 14 ≤ K < 406 by the Remark in Appendix C, and in the computed range from n = 23 on." Or simply "but not at every N for these two sets". |
| 4 | minor (wording) | Appendix C, Remarks: "so 29 and 113 share a class from N = 2¹⁴ until N = 2⁴⁰⁶." | "…from N = 2¹⁴ on, and are separated at N = 2⁴⁰⁶." |
| 5 | minor (unstated step behind a computed value) | Appendix B: "Both truncations are pinned, so the fixed primes are those alone in their profile class (Lemma 5)." Pinning is proved for E_K in (5), but not for E_n in Appendix C. | Add: "E\_n is pinned by condition (4) of the Proposition (sufficient conditions for pinned E), since F₀ = {1, 2} and F\_(k+1) = F\_k + F\_(k−1)." The cross-check with `pinned_primes` already covers this computationally. |
| 6 | minor (count wording; ledger placement) | Appendix B: "gives the same counts on all 118 truncations." 119 truncations are computed (K = 1..60 and n = 2..60). The cross-check covers 118 of them, omitting n = 2, where E = {1}. This computed fact is asserted only in the C73 (EVIDENCE) test. | "…on all 118 truncations with K ≥ 1 and n ≥ 3". Add it to C74 and assert it in `test_C74_reach_values_quoted_in_note`. |
| 7 | minor (paraphrase of the source) | Appendix C: "if L > 0 and M ≠ 0 are coprime integers and the roots γ, δ of z² − Lz + M are real, then u\_n = (γ^n − δ^n)/(γ − δ) has a primitive divisor…". For L = 2, M = 1 the roots coincide and u_n is undefined. | "…are real and distinct" (or "L² − 4M > 0"), after checking Yabuta's own hypothesis. |
| 8 | minor (notation) | c_m (Appendix C, line 917, against the new c_m), M, L and z inside the new section, γ, ρ₂ beside ρ, S(K), T(K), h(n), P(F) beside F_n, K. | At least: rename M = K/(log K)² (to, say, K₀), write Yabuta's polynomial in another variable, or with coefficients a and b, and rename the c_m of the new section (say e_m) or the binomial c_m at line 917. |
| 9 | minor (ledger) | C72: "(6) For every finite nonempty E\_N = E ∩ [1, N], ρ\_E(N) ≤ \|P(E\_N)\|". The note proves it for every E and every N ≥ 1. The row also omits the ρ₂(K) formula of (5). Its tier text reads "CONJECTURE (new elementary proofs, written in the draft; …)". C71(b) says "exactly when n ∉ {1, 2, 6, 12}", while the note states only the "if" direction. | Match the note's (6) and add the ρ₂ formula. When raising, change the tier text to "PROOF (in the note, Appendix C; uses C71, …)" and give the reason in the commit message. In C71, either add "only if" to the note or mark it as row-only. |
| 10 | minor (stale text outside the note) | `tests/test_claims.py`, in `test_C72_reach_bounds_on_truncations`: "Not evidence for the proofs, which are in the draft." `scripts/reach.py` docstring: "generic sums … which have no product formula". The second asserts what review finding 1 removed. | "…which are in the note (Appendix C)". "…for which no product formula is known to us". |
| 11 | minor (references and Open checks) | Open checks, Hasse row, "Where": "Part A (Finitely generated sets); Question 5; …". Q5 cites only Part A. Part A: "of density 17/24 among the primes", while C70 records a Dirichlet density in Hasse and says natural density was not re-checked. | Drop "Question 5" from that row, or have Q5 cite Hasse. Either write "Dirichlet density", or check a natural-density statement in Moree or Pappalardi and record where it is. |

### What I did not check

- The primary sources: Yabuta (definition and Theorem 1), Moree's survey (§9.2, §9.4.3), Pappalardi (p. 385), Hasse, Bang, Zsigmondy and Carmichael. I relied on the draft's quotations, and on the earlier review for the Lagarias analysis.
- Any test, script or git command. I did not confirm that the tests pass, that `reach.run()` reproduces the stored file, or that `results/reach.json` (which records commit 38f70e7 with a clean tree) corresponds to the current `scripts/reach.py`. Git status shows `scripts/reach.py` as unmodified.
- The changes in `scripts/note_to_latex.py`.
- That `pinned.pinned_primes` is correct and independent of Lemma 5.
- The pre-existing Appendix A entry "Fibonacci numbers | Lemma 5 plus lifting the exponent". The Fibonacci proof in Natural families actually uses Lengyel's formula. This predates the change and is outside this review.
- The asymptotic bound on W(X) beyond the standard sketch in the note.
- The ratio extremes 0.3597 and 0.4074 by hand. I checked only that they lie in the quoted range and that the test recomputes them.

## Fixes made (integration session, 2026-12-30)

- **1.** Fixed. Q5 now reads "the reach of the whole set is P ∖ Q′, the union of the reaches of its truncations, of density 17/24". Row C70 uses the same wording.
- **2.** Fixed. Q5 now reads "With 1 ∈ E, as in Appendix C, the reach at N = 2^K consists of …".
- **3.** Fixed, with the shorter of the two suggestions: "with equality at every N for the primes and the squares, but not at every N for these two sets".
- **4.** Fixed: "share a class from N = 2¹⁴ on, and are separated at N = 2⁴⁰⁶".
- **5.** Fixed, by a different route from the one suggested. Appendix B now says that E\_K is pinned by (5), and that E\_n is pinned by the induction for the Fibonacci numbers in Natural families, which uses only F\_2, …, F\_n. That induction is already in the note: F\_3 = 2 = F\_2 + F\_1 with F\_1 = F\_2 = 1, then F\_(k+1) = F\_k + F\_(k−1).
- **6.** Fixed. The sentence now reads "on all 118 truncations with K ≥ 1 and n ≥ 3". The cross-check is now part of row C74, and `test_C74_reach_values_quoted_in_note` asserts it truncation by truncation, without relying on the summary flag.
- **7.** Fixed, to "real and distinct". This is needed for u\_n to be defined, and both cases used have distinct roots: 2 and 1, and (1 ± √5)/2. Yabuta's own wording of this hypothesis was not re-read in this session, and row C71 records that.
- **8.** Fixed in part. The renames are recorded in the Where column of C72:
  - In the new section, c\_m is now ν\_m, M = K/(log K)² is K₀, and S(K) and T(K) are B(K) and B₁(K).
  - Yabuta's L, M, z, γ and δ are now A, B, t, θ and η.
  - P(F) is now P(E′).
  - Not changed: h(n), ρ₂ (which follows the older ρ\_E(N)) and K, which is a field only in another section.
- **9.** Fixed.
  - Row C72: item (6) now reads "for every E and every N ≥ 1", and (5) gives the formula for ρ₂(K).
  - The C72 tier reads "PROOF (in the note, Appendix C; …)".
  - In row C71(b), "only if" is marked as stated in the row only.
- **10.** Fixed: the comment in `test_C72_reach_bounds_on_truncations`, and the docstring of `scripts/reach.py`, which now reads "for which no product formula is known to us".
  - The docstring change does not affect the output.
  - `results/reach.json` was not regenerated, and it still records 38f70e7.
  - The C72, C73 and C74 tests still reproduce it exactly.
- **11.** Fixed. "Question 5" is dropped from the Where of the Hasse row in Open checks. On the kind of density, the note keeps "density 17/24":
  - Pappalardi 2015, Theorem 1, was read (reviews/2026-12-05-literature.md). It is an asymptotic count, so it gives a natural density.
  - His formula gives 17/24 for ⟨2⟩ and m = 2: `test_C21_field_degree_count_matches_pappalardi` asserts `pappalardi_rho(2, [2]) == 17/24`, which matches his introduction, p. 385.
  - Row C70 now records this, together with the fact that Hasse's own statement is a Dirichlet density.
  - The point rests on material already in the repository. No source was re-read.
- **Not changed.** The Appendix A entry "Fibonacci numbers | Lemma 5 plus lifting the exponent" predates this integration, which does not contradict it. It is left for another session. *Update, same day:* fixed in a separate commit, at the author's request. The entry now reads "Lemma 5 plus Lengyel's valuation formula (Part A, Natural families)".
- **After the review.** The proofs in Appendix C changed only by the renames (8), the words "and distinct" (7) and the sentence of the Remarks (4). These fixes were not sent back for a second read.
- **Also changed, not reviewed.** In `scripts/note_to_latex.py`, a one-line change lets the reading copy escape α and β in References, for the title of Carmichael 1913. Without it the PDF build stopped. The `.tex` and `.pdf` are git-ignored.
- **Tiers.**
  - C72 is raised from CONJECTURE to PROOF. This review re-derived (1)–(6) from the note alone and found no gap, and its findings are fixed.
  - C74 is a new row at COMPUTED. It holds the exact values on truncations that the note states as facts, with a test named after it.
  - C73 stays EVIDENCE, now for the rate only.
  - C70 and C71 stay LITERATURE.
  - Still open: a human read, a literature search on the rate of reach, and the originals of Bang, Zsigmondy and Carmichael.
- **Checked by the session, by running code, on the final working copy:**
  - The C70, C72, C73 and C74 tests: 4 passed.
  - The fast suite (`-m "not slow"`): 159 passed.
  - The full suite, started before the fixes: 169 passed, none skipped (1317 s by pytest's clock). The fixes after it changed only `test_C74_reach_values_quoted_in_note`, a comment in `test_C72_reach_bounds_on_truncations` and a docstring in `scripts/reach.py`. None of these is in a slow test, and the fast suite above covers all three.
  - The reading copy rebuilds without missing characters.
