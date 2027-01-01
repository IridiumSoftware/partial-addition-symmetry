*Report of the `claim-reviewer` agent on the integration of C82–C90 and C24 into the note, 2026-12-31, saved verbatim below this line. It read commit 00bc09f. The run was interrupted once by a network failure and resumed. What was done about each finding is at the end, under "Disposition", which is not part of the report.*

---

# Review of the integration of C82–C90 and C24 into the note

Repository `/Users/aarongreen/partial-addition-symmetry`, branch `integrate-C82`, commit 00bc09f (hash as given to me; I confirmed only the branch). Files reviewed: `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md` ("note"), `/Users/aarongreen/partial-addition-symmetry/claims.md`, `/Users/aarongreen/partial-addition-symmetry/tests/test_claims.py`. Line numbers refer to these files.

**Result.** I found no error in any proof of C82–C90 or C24. PROOF is an honest tier for all ten rows. One proof (C86) needs two words added to a choice of j. The other findings are about surrounding sentences and ledger rows. Findings 1 to 4 should be fixed before or together with the tier change.

**Order followed.** I derived Stage 1 from the note alone. I opened the ledger rows, the draft and the earlier review only afterwards. The stage was not fully blind, because the task text and the commit messages name the results. I am read-only: I ran no code and no tests.

## Verdicts

| Claim | Proof | Row states what the note proves | Honest tier |
| --- | --- | --- | --- |
| C82 | sound | yes; one wrong word in the Check column (finding 7) | PROOF |
| C83 | sound | yes | PROOF (uses the second Borel–Cantelli lemma; C82) |
| C24 | sound; it is condition (2) of the Theorem in 3.6 | yes | PROOF (the same) |
| C84 | sound | yes | PROOF (uses Dirichlet's theorem; C82) |
| C85 | sound | yes | PROOF |
| C86 | sound; say j ≥ 0 (finding 6) | yes | PROOF |
| C87 | sound | yes; polarity of Q4 (finding 4) | PROOF |
| C88 | sound | yes | PROOF |
| C89 | sound | yes | PROOF |
| C90 | sound | claim yes; last sentence of Status no (finding 2) | PROOF |
| C6, C8, C11, C41, C45, C48, C55, C59, C67, C75 | not re-proved, except C59 and the (3 5) example of C8 | consistent with the note | unchanged tiers are honest |
| C12, C13 | now also follow from C84, C86, C31 | yes | "PROOF via …, and also LITERATURE" is honest (Stage 4) |

## Findings

No finding is an error in a proof.

**1. Statement stronger than its proof. C90, Section 1, line 15.**
- *Sentence.* "If there are only finitely many factors, the sets of primes can be prescribed too (C90)."
- *Why.* C90 needs the sets to be finite, disjoint and made of odd primes. The sentence before this one is about products times Sym(ℕ), so "factors" can include an infinite one, which C90 does not cover. Read literally it is false for a set containing 2, which every G\_E with E ≠ ∅ fixes (Lemma 3).
- *Fix.* "If there are only finitely many factors, all of them finite, the sets can be any given disjoint finite sets of odd primes (C90)."

**2. Statement false as written. C90, Appendix C.7, line 1140, and row C90 (Status).**
- *Sentences.* C.7: "For prescribed classes see Section 6.4; with infinitely many classes of more than one element, or an infinite class, they are open." Row C90: "Infinitely many nontrivial classes, or an infinite class, on given primes: open."
- *Why.* Section 6.4 itself answers two cases with an infinite class: Q′ (C10) and the primes > 2N (C6). The case of two infinite classes is settled negatively by the sketch in Section 10 of the draft (finding 3).
- *Fix.* C.7: "For prescribed classes, and what is open about them, see Section 6.4." Row: "Other partitions with infinitely many nontrivial classes, or with an infinite class: not answered in the note, apart from C6 and C10."

**3. Contradicts Section 10 of the draft. Section 6.4, line 622.**
- *Sentence.* "We know only those of Section 6.2."
- *Why.* Section 10 of the draft has a further constraint: two infinite classes are impossible. The earlier review called that sketch correct. I re-derived it, and it holds:
  - Let Sym(C) ⊆ G\_E with C infinite, and let p ∈ C divide a = p^e·n ∈ E.
  - Transpositions give q^e·n and q′^e·n ∈ E for some q, q′ ∈ C. Neither q nor some further q″ ∈ C divides their sum s.
  - (q q″) then fixes s but changes the sum of the images, a contradiction. So no prime of C divides an element of E, and then none divides a sum.
  - Lemma 4 puts all such primes in one class.
- The next sentence, "No partition of P ∖ {2} is shown here to be impossible", is true because of "here". The note claims nothing from Section 10.
- *Fix.* "Proved in this note are only those of Section 6.2."

**4. Leftover, note against ledger. C87.**
- *Sentences.* Row C87: "Q4 has the answer yes". Section 7.3, line 702: "Question Q4, whether S\_E = {id} whenever G\_E is trivial, has the answer no (C87, Section 3.2)."
- *Why.* The draft states Q4 as "is there an E with G\_E trivial but S\_E ≠ {id}?", which has the answer yes. The note asks the opposite question. The mathematics agrees, but the two texts give opposite answers under one label.
- *Fix.* In 7.3: "Question Q4, whether G\_E can be trivial when S\_E is not, has the answer yes (C87, Section 3.2)."

**5. Statement stronger than its proof. C86, C88; opening of Section 3, line 130.**
- *Sentence.* "The later sections apply it to natural families, to thin and dense sets, and to random infinite sets, next to results proved in other ways."
- *Why.* "It" is the condition that E meets every class modulo every prime p ≥ 5. C84, C89 and C24/C83 use that condition. C86 does not: the triangular numbers meet only (p + 1)/2 classes mod p, and the proof uses the Theorem (missed classes). C88 uses only Lemmas R and I.
- *Fix.* "The later sections apply this condition, or the counting argument behind it, to …"

**6. Minor, in a proof. C86, Appendix C.3, line 917.**
- *Sentence.* "Fix such a j, also with j + v ≥ 0."
- *Why.* The later step needs r + p^j Z\_p ⊆ Z\_p, so j ≥ 0, and this is not said. For f(n) = 5n and p = 5: v = 1, ε = 0, and j = −1 meets both stated conditions. The argument would then give Z\_5 as the closure of E, but the closure is 5Z\_5. With "j large" read as intended, nothing is wrong.
- *Fix.* "Fix such a j ≥ 0, also with j + v ≥ 0."

**7. Minor, wrong count. C82, row, Check column.**
- *Sentence.* "ν\_p ≤ σ(p) < p on 685 sets where φ\_σ is additive and the size of E does not give the bound".
- *Why.* `residue.k5` adds one for each pair (E, p) with σ(p) < p and |E| > σ(p). So 685 is a number of cases, out of 3,500 cases on 1,200 sets (`/Users/aarongreen/partial-addition-symmetry/results/residue.json`). The draft says "cases".
- *Fix.* "in 685 cases (E, p)"; "a random set of the same size breaks it in 210 of them".

**8. Minor. C82, Section 3.2, line 251.**
- *Sentence.* "The converse of the first Theorem is false: the squares are rigid (C31)".
- *Why.* The Theorem concludes S\_E = {id}, so a counterexample to the converse needs S\_E = {id}. The Corollary (squares) states only that G\_F is trivial. S\_F = {id} does follow from the same proof, since S\_F ⊆ S\_E for every K, but it is not stated.
- *Fix.* "the squares F have S\_F = {id} (by the proof of C31)", or use the triangular numbers (C86).

**9. Leftover, ambiguous reference. Section 3.1, line 156.**
- *Sentence.* "{1} ∪ {f\_n} of the same section (the Theorem of Section 4.3)".
- *Why.* Section 4.3 now has two Theorems, C40 and C90. C40 is meant.
- *Fix.* "(the Theorem (G\_E can be infinite and profinite) of Section 4.3)".

**10. Minor, attribution. C86, Section 3.3, lines 280 and 285.**
- *Sentence.* "They do not replace the theorems of Spiro, Chen and Chen, Chung and Phong, and Park, which are stronger".
- *Why.* For s = 5 and 6 the stronger theorem is that of Kim, Kim, Lee and Park (2021). Section 7.1 and row C86 say so, but Section 3.3 does not, neither here nor in the table.
- *Fix.* Add them to the sentence, with "(s = 5, 6; cited from the abstract)".

**11. Minor. C86, line 13 (Section 1) and line 729 (Appendix A.1).**
- *Sentences.* "for every s ≠ 4, the s-gonal numbers"; "s-gonal numbers, s ≠ 4".
- *Fix.* "for every s ≥ 3 with s ≠ 4".

**12. Minor leftovers in code comments.**
- `/Users/aarongreen/partial-addition-symmetry/scripts/thin.py`, docstring: presents its construction as that of "claim C59" without saying that the note now uses C89's. `scripts/README.md` and the test comment do say it.
- `tests/test_claims.py` (from line 2437) and `scripts/residue.py` use the draft's labels ("Lemma R (c)", "Theorem 4, 5, 6, 9"). The note has Lemma R (3) and no theorem numbers. The headers point to the draft, so this is only inconvenient.
- `scripts/exp_rate.py` and `scripts/README.md` cite "Q5 and Q8", which the note does not define.

## Stage 1, proof by proof

**Lemmas 1–5 (2.2).**
- *Lemma 1.* E is the set of first coordinates of R\_E; for E = ∅ both sides are empty and G\_∅ = Sym(P). The converse, additivity of φ⁻¹, is correct.
- *Lemma 2.* Each condition involves finitely many values of σ or σ⁻¹.
- *Lemma 3.* Uses the pair (a, a) and E ≠ ∅.
- *Lemma 4.* φ(D) = D, and a σ that fixes P(E) pointwise fixes D. For E = ∅, P(E) = ∅ and H\_E is trivial.
- *Lemma 5.* v\_σ(p)(φ(d)) = v\_p(d) gives both directions.

**Lemma R (C82).**
- (∗) needs φ and φ⁻¹ completely multiplicative, and a, b ∈ E with a = b allowed.
- (1) N\_m(a) depends only on φ(a) mod φ(m).
- (2) φ maps N\_m(a) onto N\_φ(m)(φ(a)). Only this part uses φ(E) = E.
- (3) For c ∈ R′ the sets are nonempty and disjoint; for c ∈ R ∖ R′ they are empty. If ν\_m = m, then |R′| = m, or |R′| = m − 1 and R is strictly larger; both give |R| = m.
- Edge cases: m = 1 gives ν = 1 for E ≠ ∅; E = ∅ gives ν = 0 ≠ m.

**Lemma I (C82).**
- For an integer y ≥ x, σ⁻¹ maps the finite set {p ≤ y} into itself, hence onto itself. Taking y = p and y = p − 1 gives σ(p) = p.
- p − 1 ≥ x needs x to be an integer, and the statement says so. x = 1 covers all primes. Surjectivity is used, and the shift example is right.

**First Theorem (C82).** The hypothesis at p = 5 makes E nonempty and infinite. σ(2) = 2, and injectivity gives σ(3) ≥ 3, so nothing is needed at p = 2 or 3. G\_F ⊆ S\_F ⊆ S\_E holds.

**Large primes (C82).** The same with Lemma I for x. S\_E is finite because σ permutes the primes up to x. Checked for x = 1, 2, 3 as well.

**Example without q (C82).** 3q is invertible mod every p ∉ {3, q}. D lies in the classes 1 and 2 mod 3q, so 3 and q are free, and Lemma 4 gives (3 q).

**C87.**
- p ≥ 7 does not divide 45; x = 5 and Lemma 3 leave only {3, 5} to permute.
- With a = 3u, b = 3v and u ≡ v ≡ 1 mod 15, u + v ≡ 2 mod 15 is prime to 15, so φ(a + b) = 5(u + v) = φ(a) + φ(b).
- φ(3) = 5 ∉ E, so φ ∉ G\_E.
- The scaling remark S\_(c·E) = S\_E is correct.

**Missed classes (C85).** E = ∅ is excluded since ν = 0. σ(p)^k ≥ ν > (p⁻)^k gives σ(p) > p⁻, hence σ(p) ≥ p. For p = 5, p⁻ = 3.

**Two ways (C85).**
- (1) s = 0: ν = p. For s ≥ 1, R′ is the complement of M ∪ (−M). If |M ∪ (−M)| < 2s, |R′| ≥ p − 2s + 1. If it is 2s, M and −M are disjoint, so −c is met and c is not, R′ ≠ R, and ν = p − 2s + 1. Both exceed p − 2s ≥ p⁻. The gap p − p⁻ is at least 2, so s = 1 is always allowed.
- (2) A class that contains a point of X ∩ (−X) lies in R′, because classes are open. There are at least p^k·t of them, and (p/p⁻)^k → ∞.

**C84.** Class 0 contains p, which is odd since p ≥ 5; the class −1 of the primes minus 1 contains p − 1; the other classes follow from Dirichlet. ℓ = 2 gives 1 ∈ ℕ⁺, which is allowed.

**Values of a polynomial (C86).**
- c\_1 = f′(r) ≠ 0. The valuation bound on ε holds, and the difference formula follows, for v negative, zero or positive.
- Onto: for L > j + v, p^(L−v−j) classes have pairwise different values mod p^L inside a set with exactly that many classes. Density and compactness finish the step.
- f is continuous, and the integers n ≥ n₀ are dense in Z\_p. The image is symmetric with positive measure, so C85 (2) applies.
- Only gap: j ≥ 0 (finding 6).

**s-gonal numbers (C86).** The formula equals n + (s − 2)n(n − 1)/2, so it is a positive integer for n ≥ 1. f′(0) = −(s − 4)/2 ≠ 0 for s ≠ 4, also when p divides s − 4. s = 3 gives the triangular numbers.

**C12, second proof.** g₂(1) = g₂(3), so g₂ is not injective. Correct, given Chen–Chen's theorem.

**C89 and C59.** The g\_n exist because h is unbounded and nondecreasing. For g\_n ≤ N < g\_(n+1) the count is n ≤ h(g\_n) ≤ h(N); for N < g\_1 it is 0. Finite E, E = ∅ included, has infinitely many free primes. The Remark on powers of 2 is correct.

**C88.** Lemma I gives a prime with q = σ(p) < p. |R′| ≤ q^k and 2|R| = |R ∪ (−R)| + |R ∩ (−R)| ≤ p^k + q^k, so the upper density is at most (1 + (q/p)^k)/2 → 1/2. E = ∅ is harmless.

**Example near 1/4 (C88).** Sums have residues in \[2, p − 1\] and \[2, q − 1\]; this includes p = 3, where the only residue is 1. The density is (p − 1)(q − 1)/(4pq).

**C24 and C83.**
- (1) Independence, the second Borel–Cantelli lemma and countably many pairs (q, c).
- (2) r runs over 1, …, q, so class 0 is covered. p\_(r+iq) is at least the mean of its block, and the tail from n = r diverges.
- (3) For i ≥ 1, j < q ≤ r + iq gives r + iq + j ≤ 2(r + iq). The excluded i are finitely many.
- "Almost surely" is explained without needing {S\_E = {id}} to be measurable.

**Examples in 3.6 (C83).**
- Powers of 2: C10 covers E with and without 1.
- n ≡ 1 mod 15: p\_1 = 1, so E ≠ ∅. For q ≥ 7 each class mod q contains a progression mod 15q, on which Σ 1/n diverges. So S\_E ⊆ {id, (3 5)} ⊆ G\_E.
- p\_n = 2^(−n) off the powers of 2: the product is positive whether or not 1 counts as a power of 2; if not, there is one more factor, 1/2.
- Divergence is necessary, by the first Borel–Cantelli lemma. Condition (1) is not necessary: for the primes, the class 0 mod q has sum 1.

**C90 (4.3, C.6).**
- The moduli m\_i² and M/m\_i are coprime. v\_p = 1 on A\_i and 0 on the others. The three kinds of sum are ≡ 2m\_i mod m\_i², ≡ 1 mod p and ≡ 2 mod p; p odd is used. So the product lies in G\_E.
- ν\_p = p for odd p outside B, and ν\_p = 2 on B. Lemma R (2) then fixes every prime outside B, since p = 2 is excluded.
- φ maps A\_i onto A\_j, so φ(m\_i) = m\_j. For i ≠ j this gives m\_i ≡ 1 mod m\_j and m\_j ≡ 1 mod m\_i, which is impossible for coprime m\_i, m\_j ≥ 3.
- K = 0: E = ℕ⁺ and G\_E is trivial. K = 1: M/m\_1 = 1 and the last step is empty. One-element classes give trivial factors.

## Stage 2: checked and correct, apart from the findings

- **Prose.** Section 1, 2.5, 2.6, the instances and table in 3.1, the text in 3.3, 3.5, 3.6 and around C90 in 4.3, the end of 5.4, 6.3, 6.4, 7.1, 7.3, A.1, B, C.7.
- **Appendix B against the results files.**
  - Set A, 1/n: fixed 0.34, 0.54, 0.64, 0.75; in reach 0.35, 0.55, 0.66, 0.79; H\_E = 1 for 28, 24, 19, 11 of 30. Also 29 of 30 for 1/n², and all 30 for n^(−0.75). All match `results/pinning.json`.
  - Earlier sample: 0.07 at every N; 0.35, 0.54, 0.65, 0.75, 0.80; 1.00 by 10⁵. All match `results/exp_rate.json`.
- **Literature statements.** They match `reviews/2026-12-31-literature-C82-C90.md`: the two theorems of Bujold and Taylor-Daoust, the "seems" on C87, s = 3, 5, 6 and s = 4, the octagonal numbers through Park 2025, Indlekofer and Phong, and fourteen searches (7 + 7). Nothing is called new.

## Stage 3: leftovers

- No passage in the note, `README.md`, `scripts/README.md` or the tests still calls C24 or finitely many prescribed finite classes open, or says that C59's old construction is in the note. "No general theorem" in the 6.3 table is about "all other cases" and is right. Q4: finding 4.
- Every "Section 3.x" reference in the note, the ledger and the tests has the right target. The scripts have none.
- References by name resolve, apart from finding 9.

## Stage 4: ledger

- **Tests.** Every test named in rows C82–C90 and C24 exists. Each checks the finite consequence that the row describes, and the rows say that this is not evidence for the proofs. `test_C90_prescribed_classes` does not include K = 0.
- **Tiers.** PROOF with the cited theorem named follows the practice of C10 and C14. Suggested: C84 "PROOF (uses Dirichlet's theorem)"; C24 and C83 "PROOF (uses the second Borel–Cantelli lemma)".
- **Order of the change.** C82 and C85 carry the others, so raise all ten together. C55 already says that C24 "is now proved", and C59 (PROOF) rests in the note on C89.
- **C12 and C13.** "PROOF via C84 (C12); via C84, C86 and C31 (C13); and also LITERATURE" is honest, if Dirichlet's theorem is named for the odd primes, the primes and the primes minus 1, and if the claim stays "G\_E trivial". Additive uniqueness for all multiplicative functions remains LITERATURE only.
- **Against the draft.** No statement of Theorems 1–9 was weakened or lost.
  - Changed: R\* became R′; the converse in Lemma R (3) is argued differently, correctly; "exactly s" classes; ε in C86 is written out; E ≠ ∅ is dropped in the large-primes Theorem, where the hypothesis implies it.
  - Left out, as the draft's status note says: the counts for the squares, the powers of 2 and the Fibonacci numbers, and Section 10. The draft's table of missed classes is also not in the note.
- **Against the earlier review.** Its findings 6 (x an integer) and 8 ("either … is enough") are carried over. The passages it listed for this session were all updated; C.7 was updated too broadly (finding 2).

## What I could not check

- I did not run the tests or regenerate any results file.
- I cannot see git diffs, so I judged the changed rows as they now stand, not what was changed in them. I also could not see how the note worded Q4 before.
- I did not read any primary source (Dirichlet, Borel–Cantelli, Chen–Chen, Chung, Chung–Phong, Spiro, Park, Bujold and Taylor-Daoust, Kim et al.). I compared the note only with the repository's literature review.
- In Appendix B, the counts "247 different sets" and "S6 certifies each" were compared with row C75 and its tests, not with the data.
- I did not re-derive the older proofs (C10, C29, C31, C32, C40, C69 and others) in this review.
- This is an agent's review. The human read is still pending.

---

## Disposition (added by the session, not part of the report)

All twelve findings accepted.

1. *Section 1, C90.* Reworded: finitely many factors, all finite, any given disjoint finite sets of odd primes.
2. *C.7 and row C90.* C.7 points to Section 6.4 only. The row names C6 and C10 as the cases with an infinite class that the note answers.
3. *6.4, constraints.* "Proved in this note are only those of Section 6.2." Section 10 of the draft stays out, as planned.
4. *Q4.* The note asked before: "Is there an E with G_E trivial but S_E ≠ {id}?" So the answer is yes, as in row C87. Section 7.3 now says so.
5. *Opening of Section 3.* "apply this condition, or the counting argument behind it".
6. *C86, choice of j.* "Fix such a j ≥ 0". The reviewer's example, f(n) = 5n at p = 5 with j = −1, is right.
7. *Row C82.* "685 cases (E, p)", checked against `residue.k5` and results/residue.json.
8. *No converse.* The triangular numbers (C86) replace the squares, so that the example has S_E = {id} as a stated result. Row C82 follows.
9. *3.1.* The Theorem of Section 4.3 is named.
10. *3.3.* Kim, Kim, Lee and Park (2021) added for s = 5 and 6, cited from the abstract.
11. *s-gonal numbers.* "s ≥ 3 with s ≠ 4" in Section 1, Section 7.1 and Appendix A.1.
12. *Comments.* `scripts/thin.py` and the header of the tests for C82–C90 corrected. The labels Q5 and Q8 in `scripts/exp_rate.py` are older than this session and were left.
