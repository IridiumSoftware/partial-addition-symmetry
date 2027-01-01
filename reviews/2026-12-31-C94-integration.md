*Report of a `claim-reviewer` agent, new to these claims, on the integration of C93, C94, C95 and C96 into the note, 2026-12-31. It read commit 5d6c596, and derived the statements from the note's definitions and lemmas before it read the proofs in the note. Saved verbatim below this line. What was done about each finding is at the end, under "Disposition", which is not part of the report.*

---

# Review: integration of C93, C94, C95, C96 into the note (commit 5d6c596)

Files reviewed:
- `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md` ("the note")
- `/Users/aarongreen/partial-addition-symmetry/claims.md`
- `/Users/aarongreen/partial-addition-symmetry/tests/test_claims.py`
- `/Users/aarongreen/partial-addition-symmetry/scripts/partitions.py`
- `/Users/aarongreen/partial-addition-symmetry/results/partitions.json`
- the draft `/Users/aarongreen/partial-addition-symmetry/drafts/2026-12-31-prescribed-partitions.md`
- the earlier review `/Users/aarongreen/partial-addition-symmetry/reviews/2026-12-31-proof-C94-C96.md`

## Summary

- **Statements.** S1 to S8 are all true. I have a proof of each, made before I read the note's proofs.
- **Proofs.** I found no error in any displayed proof of C93, C94, C95 or C96, and no circularity. The new direct proof that ρ(H_E) is closed in Sym(E) is correct and complete.
- **Tier.** PROOF is honest for all four rows. Wordings are in the table below.
- **Findings.** There are seven, none in a displayed theorem, proposition or corollary.
  - One sentence in Section 6.5 is false as written (finding 1).
  - One conditional about Tijdeman has a hypothesis that fails if read literally (finding 2).
  - One sentence on the literature search now covers C94 by accident (finding 3).
  - One small step is missing in the running text of Section 6.5 (finding 4).
  - Findings 5 to 7 are wording or ledger points.
- **Recommendation.** Fix findings 1 to 4 before the tiers are raised. None of them affects the truth of a row.

**Order of reading.** I kept to it. Two remarks:
- Lines 655–657, inside the permitted range, already state C94 and C96 in one line each and say that the classes in P(E) are finite.
- In Stage 2 I read in larger blocks than the list. So I saw Sections 6.3 and 6.4 and the tables of 3.3 and 7.1 before the rows, tests, draft and earlier review.

## Stage 1: own derivations (short form)

**S1, true.**
- D = {x, 2x}. By Lemma 1, φ_σ ∈ G_E iff φ(x) = x and φ(2)φ(x) = 2φ(x). That is, σ(2) = 2 and v_σ(p)(x) = v_p(x) for all p.
- The set with e = 0 is P ∖ P(E), so the product must start at e = 1.
- K = 0 gives x = 1 and Sym(P ∖ {2}). For even x, v_2(x) plays no role.

**S2, true.**
- *Classes.* A class in P(E) has a d ∈ D that all its primes divide, so it is finite. From v_σ(p)(φ(d)) = v_p(d) and φ(D) = D, H_E permutes these classes.
- *Splitting.* For σ ∈ H_E let τ be the increasing bijection C → σ(C) on each class. Then σ and τ differ by an element of K ⊆ H_E, so τ ∈ Q. An increasing bijection of a finite set onto itself is the identity, so K ∩ Q = 1 and Q is faithful on the classes. ker ρ = K gives Q ≅ ρ(H_E).
- *Topology.* τ on C depends only on σ on the finite set C, which gives K × Q ≅ H_E as spaces. For p ∈ P(E), take d with p ∣ d and a separating element of D for each other prime of d outside the class of p. This gives a finite subset of E that controls τ(p), so ρ⁻¹ is continuous on ρ(Q).
- *Closedness.* If ρ(q_n) → π, then q_m⁻¹q_n → 1 and q_m q_n⁻¹ → 1. So q_n and q_n⁻¹ converge pointwise to inverse maps, and the limit lies in the closed group Q.
- E = ∅ is trivial. The zero class, possibly infinite, is fixed pointwise.

**S3, true.** If K ≠ 1 it contains a transposition, and by uniqueness exactly one. So |K| = 2, K is central, H_E = K × Q, and Q has no involution. For Z/4 and Q_8, Q would have order 2 or 4 without an involution.

**S4, true.** The increasing labelling of each class identifies P(E) with {(C, k) : k ≤ |C|}. Then K is the full product and Q acts by (C, k) ↦ (qC, k). T is homeomorphic to the group of size-preserving permutations of the set of classes. That group is closed in the full symmetric group of the set, so Q is closed there too.

**S5, true.**
- Scale to g = 1. Additivity on (u, u + 2m) and (u + m, u + m) makes φ affine on E, with nonzero slope.
- Comparing φ(uw) = φ(u)φ(w) for w ≡ 1 mod m gives φ(w) = w. Since p^n ≡ 1 mod m for some n, σ(p) = p for p ∤ m. Lemma 3 covers p = 2.
- Conversely, no prime of B divides an element of D. For general g, φ(E) = φ(g)·E₀, and comparing least elements gives φ(g) = g.
- Cases a ≡ 0 mod m, m = 1 and m even cause no problem.

**S6, true.**
- Dirichlet and Lemma R give σ(p) ≥ p − 1 for odd p ∤ m, hence σ(p) ≥ p. Lemma I then fixes every prime above the largest prime x of B ∪ {2}.
- For a smaller odd p ∤ m, take large primes r, s ∈ E with r ≡ 1, s ≡ −1 mod p and r ≡ s ≡ 1 modulo every other odd prime ≤ x not dividing m. Then p is the only odd prime ≤ x that divides r + s = φ(r + s), so σ(p) = p.

**S7, true.** S_E ⊆ Sym(B) by S5. For c ∈ X, c + 1 is prime to B, so φ(c) + 1 = c + 1. So φ fixes E pointwise. A, A + A and A + X are ≡ 1, 2 and c + 1 mod q, so only X ∪ (X + X) gives conditions. X empty, X infinite and M = 1 are fine.

**S8, true, with another set than the note's.**
- Take 2 and primes s_i ≡ 13 mod 24 with s_i ≡ 1 mod s_j for j < i. Let a + b = c be pairwise coprime with all prime factors in this set.
- All odd parts are ≡ 1 mod 3, so a + 2^k·b = c with k ≥ 1 would give 1 + 2^k ≡ 1 mod 3, impossible.
- If a + b = 2^k·c with a, b, c odd, then k = 1 mod-4-wise. A prime q ∣ a would make 2 a square mod q, but q ≡ 5 mod 8. So a = b = 1.
- With C91, Sym(Λ) ⊆ G_E forces |E| ≤ 1. Then P ∖ P(E) is cofinite, or E = ∅ and G_E moves 2. Either way Λ is not a class.

## Verdicts

| Claim | Proof in the note correct? | Row states what is proved? | Honest tier and wording |
| --- | --- | --- | --- |
| C93 | Yes (lines 486–488) | Yes | PROOF (uses Lemma 1) |
| C94 | Yes: parts 1–3 (lines 96–109), part 4 (lines 1531–1541), Corollary (lines 714–716) | Yes, but see finding 6 | PROOF (uses C45 (1), Lemmas 1, 2, 4) |
| C95 | Yes: lines 268–276, 1000–1006, 462–470 | Yes | PROOF (uses Lemmas 1, 3, 4 and the scaling remark of Section 3.2; Lemma 5 for {n ≡ 1 mod M} ∪ X; C82 (Lemmas R and I) and Dirichlet's theorem for the primes only) |
| C96 | Yes: lines 671, 1543–1559 | Yes, but see finding 2 for its Status column | PROOF (uses C91, quadratic reciprocity, Dirichlet's theorem) |

In all four rows the tests must stay "sanity checks only", as they are now called. The locations and dependencies are complete. The Chinese remainder theorem is also used for C96 and for the primes in C95. Naming it is optional.

## Stage 2: points checked in the proofs

- **C94 (1)–(3).** N is a group, because the images of the classes partition P(E). H_E ⊆ N and K ⊆ H_E are used correctly.
- **C94 (4).**
  - The set W(p) works: τ(p) divides d and is none of the primes q, so it lies in C. Then τ(C) = C, and τ is increasing on C.
  - Checking continuity at the identity is enough for a homomorphism.
  - Sequences suffice because E is countable.
  - The argument for τ_n⁻¹ is needed and is given.
  - No fact on Polish groups is used.
- **C94 Corollary.** Correct. I checked {147, 207, 2527, 10051} by hand: the 4-cycle acts, and all profiles in P(E) differ.
- **C95, progressions.** E is infinite, so comparing coefficients is allowed. m = 1 and p = 2 are covered.
- **C95, primes.** Lemma I is used with its hypothesis satisfied. The moduli m, p, q are pairwise coprime when q ∤ m. The case p = 3, σ(3) = 2 is excluded.
- **C95, further numbers.** 1 ∈ A and c + 1 ≢ 0 mod q are what is needed. The remark that E is not a finite union of residue classes (line 472) is right.
- **C96.**
  - The reciprocity sign, the supplementary laws for s ≡ 3 mod 8, the sign ε and the final step 3 ∣ z are right.
  - I checked by hand that 2, 11, 59, 163, 331, 619 satisfy the conditions.
  - The use of the last part of C91 is right, also for E = ∅.

## Findings

**1. C94, line 712. False as written (not in a displayed result).**
- Sentence: "H\_E can still be a group, such as Z/4, that is an extension of other groups and does not split. For such groups the Theorem forces the kernel to be trivial."
- Problem: the note's own example {21, 55} refutes this. There H_E is dihedral of order 8. It is an extension of (Z/2)² by its centre, and this extension does not split. Yet K = Sym{3, 7} × Sym{5, 11} ≠ 1. The sentence is true only for groups in which no nontrivial extension splits.
- Fix: "H\_E can still be a group, such as Z/4, that is an extension of other groups which does not split. For some groups, among them Z/4, the Theorem forces the kernel to be trivial."

**2. C96, line 753, and the Status column of row C96. The condition is not stated correctly (wording, but it affects the logic).**
- Sentences: "If it can start with 2, which we did not check, then the gaps tend to infinity for an infinite set of primes that contains 2." Row: "if his sequence of primes can start with 2 (not checked)".
- Problem: the inequality quoted just before is n_(i+1) − n_i > n_i^(1−θ). With 1 counted as composed of the primes, as Appendix C.16 does, a sequence containing 2 has n_1 = 1, n_2 = 2, and 1 > 1 is false. So the quoted statement cannot hold for a sequence that starts with 2. The draft (Section 5) has this caveat; it was lost in the integration.
- The conclusion "This would give an infinite set Λ that is a class of no realised partition" is right, but no reason is given.
- Fix: "If his construction also works for a sequence that starts with 2, with the inequality for all large i, which we did not check, then the gaps tend to infinity for an infinite set of primes that contains 2. Then no infinite E has all primes in reach in this set, since for different a, b ∈ E the integers e + a and e + b, e ∈ E, differ by |a − b|. This would give …". Change the row in the same way.
- The rest of the bullet, that only the second statement would follow and not the first, is correct. Nothing is called new.

**3. C94, line 746. Outdated by the integration (honesty of the search record).**
- Sentence: "Nor did it turn up Lemmas 1 to 5 and the results of Section 2.3 and Section 2.5, which are mostly elementary."
- Problem: "it" is the zbMATH search of C28, dated 2026-12-06. Section 2.3 now contains C94, so the sentence says that this search covered C94. Line 748 says that the search for C94 was seven web searches without zbMATH, and line 754 says that its group theory is standard. By the dates in the ledger, C45 (2026-12-14) is later than that search too.
- Fix: name what was searched, for example "Nor did it turn up Lemmas 1 to 5 and the results of Section 2.5, which are mostly elementary." If C45 is to stay in the sentence, its search needs a record.

**4. C94 (statement used in Section 6.5), line 707. One step missing (small gap in running text; the statement is true).**
- Sentence: "Since the classes are finite, this is an isomorphism of topological groups, and it makes Q, which is closed (Appendix C.15), a closed permutation group on the set of these classes."
- Problem: Q is closed in T, so its image is closed in the group of size-preserving permutations of the set of classes. To be a closed permutation group on that set, this group must itself be closed in the full symmetric group. It is, because each size condition concerns one class, but the text does not say so. The topology on the permutations of the classes is not named either.
- Fix: "…this is an isomorphism of topological groups, for the topology of pointwise convergence on the set of classes. The permutations that preserve the sizes form a closed subgroup of the symmetric group on this set. So Q, which is closed (Appendix C.15), becomes a closed permutation group on it."

**5. C94, lines 707 and 111. Two sentences say slightly too much (wording).**
- Line 707: "Two kinds occur in this paper." The list has trivial kernel, and both nontrivial. The triples with Q = 1, that is, pinned sets, occur too (C40, C90, C93, C95). Fix: "Besides the pinned sets, where Q = 1, two kinds occur in this paper."
- Line 111: "The order on the classes is a choice, and another choice gives another complement Q." For a pinned set Q = 1 for every order, and if K = 1 then Q = H_E for every order. Fix: "another choice can give another complement". The example {33, 35} is right.

**6. Row C94. A statement of the note is missing from the ledger (completeness).**
- Note, line 707: "So H\_E, as a permutation group on P(E), is determined up to a renaming of the primes by three things: …"
- Problem: the ledger says that it has every statement the note makes. Row C94 names only the open question about triples, in its "Where" column. The statement is true (S4).
- Fix: add to the claim, "As a permutation group on P(E), H_E is determined up to renaming the primes by the set of classes, the closed permutation group Q on it, and the class sizes, which are constant on the orbits of Q."
- In the same row, "T consists of the permutations that map profile classes onto profile classes and are increasing on each" leaves out "the identity off P(E)". Q = H_E ∩ T is the same either way, so this is only a mismatch with the note.

**7. Row C93 and `test_C93_one_element_sets`. The check of the partition statement is weaker than it sounds (wording).**
- Row: "the number of the partition for four families".
- Problem: for these families the test only asserts that the group predicted by the formula has order ∏ |C_j|!. It computes no H_E, so it compares the formula with itself. The 200 random x and x ≤ 60 do compare with `brute.H` and `wide.search`.
- Fix: say "for four families only the order of the predicted group, without computing H_E", or compare with `brute.H({x})` there too.

## Stage 3: the remaining questions

- **Changed passages.** Apart from the findings, I found no sentence that claims more than its proof. I read Section 1, 2.3, 2.6, the openings of 3 and 3.2, 3.3, 4.3, 4.4, 6.2 to 6.5, 7.1, A.1, C.3, C.15, C.16 and the Tijdeman reference.
- **Levels.** Right everywhere I looked. C93, C90 and the C95 Corollary are strong form. C96 is marked as a statement about the strong form only. The remark that Sym(ℕ) does occur at the abstract and topological levels (E = ∅) is right.
- **Sections 6.3 and 6.4.** The table rows are consistent with C90, C91, C93, C95 and C96. The two open cases are described correctly. The plan in 6.4 does not conflict with C96, since Λ contains every prime ≡ 1 mod 4.
- **Rest of the note.** I searched it for splitting, extensions, infinite classes, strong form, prescribed classes, one-element sets, progressions and "open". Line 746 is the only sentence that the new results make outdated. The examples with progressions in Sections 3.2 and 3.6 agree with C95.
- **Bujold and Taylor-Daoust.** The wording is honest: "seems", negative terms named, "close to known". Their theorems are quoted in the table for a, d > 1, and the bullet at line 750 drops this condition. That does no harm: a = 1 can be replaced by 1 + d, and m = 1 is trivial.
- **Rows C43, C45, C82, C84, C87, C90, C91.** The changed pointers are correct.
- **Tests.**
  - The comment on `test_C95_proof_step_2` and row C95 both say that it checks only the longer proof in the draft.
  - The comments on the second proof of C91 and on the second set S also say "not in the note".
  - The counts in the rows agree with `partitions.json` (24,340 permutations, 1,300 of them from Sym(B); 2,590 and 379 sets).
  - No test touches the topological statements of C94 or the case Q_8. None could for the topology, since finite sets make it trivial. The row could say so.

## Not checked

- I had read-only tools. I ran no test and no script, and I did not reproduce the stored results.
- I did not read the sources: Tijdeman 1973, Bujold and Taylor-Daoust 2026, and the C28 search report. I judged the logic of what the note says about them, not its accuracy.
- I did not compute H_E for the Z/6 set or the other C43 examples. I checked {21, 55}, {33, 35}, {17, 29, 48} and the Z/4 set by hand, for the symmetries named and the profile classes.
- I did not review again the proofs of C10, C40, C69 and C90, which are context here. I read the proofs of C90 and C40, and for C32 only whether the kernel is trivial, as line 709 says. It is, by Step 5 of its proof.
- I did not compare the note with its state before this commit, so "changed passages" means the list in the task.

---

## Disposition (added by the session, not part of the report)

No finding is about a proof. All seven are accepted and fixed.

1. Section 6.5: "For some groups, Z/4 among them, the Theorem forces the kernel to be trivial."
2. Section 7.1 and row C96: the condition is now that his construction works for a sequence that starts with 2, with the inequality for all large i, which was not checked. The step from the gaps to the impossible class is given.
3. Section 7.1: the sentence on the search of C28 names Lemmas 1 to 5 and Section 2.5 only, and says that the search did not cover the results of Section 2.3, which were found later (C45 on 2026-12-14, C94 on 2026-12-31; the search is of 2026-12-06).
4. Section 6.5: the topology on the permutations of the classes is named, and the text says that those preserving the sizes form a closed subgroup.
5. Section 6.5: the pinned sets, where Q = 1, are named as a further kind. Section 2.3: "can give another complement".
6. Row C94: the statement on what determines H_E is added to the claim, and T is described as in the note. The draft has this statement (end of its Section 1), so it is not new.
7. Row C93: for the four families, the row now says that only the order of the predicted group is checked. The test has a comment that says the same; it is not changed otherwise.

From the remark on the tests: row C94 now says that no test touches the topological statements or the case Q_8.

---

*Second report of the same agent, after a re-read of the fixes at commit ec69ba8. Saved verbatim up to the next line.*

# Re-read of the fixes (C93, C94, C95, C96), commit ec69ba8

I read the current text of the named passages in `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md`, rows C93 to C96 in `/Users/aarongreen/partial-addition-symmetry/claims.md`, the C93–C96 tests in `/Users/aarongreen/partial-addition-symmetry/tests/test_claims.py`, and the disposition in `/Users/aarongreen/partial-addition-symmetry/reviews/2026-12-31-C94-integration.md`. I also read again the proofs in Section 2.3, Section 6.2, Section 6.5, Appendix C.15 and Appendix C.16. The branch file points to ec69ba8. I ran nothing.

## Result

- All seven findings are resolved, and every new sentence is correct.
- The Tijdeman argument reaches a true conclusion, but leaves two short steps unstated (finding 1 below, wording). My own proposed text in the first report left them out too.
- No fix introduced an error or a contradiction.
- No finding on a proof of C93, C94, C95 or C96 is open.
- I agree with PROOF for all four rows, with the tiers as you give them.

## 1. Finding by finding

| First report | Place | Resolved? | New text correct? |
| --- | --- | --- | --- |
| 1, kernel of Z/4 and "such groups" | note, line 712 | Yes | Yes. The Corollary proves it for Z/4, and {21, 55} no longer contradicts it |
| 2, Tijdeman | note, line 753; row C96 | Yes | Yes; see below and finding 1 |
| 3, search of C28 | note, line 746 | Yes | Yes. The search report is dated 2026-12-06; C45 and C94 are later. This now agrees with lines 748 and 754 |
| 4, Q closed on the set of classes | note, line 707 | Yes | Yes. Q is closed in Sym(P), so in T. T is homeomorphic to the group of size-preserving permutations, and that group is closed in the symmetric group on the set of classes |
| 5, "two kinds" and "another choice" | note, lines 707 and 111 | Yes | Yes. E is pinned exactly when ρ is trivial, that is, when Q = 1 |
| 6, row C94 | claims.md | Yes | Yes. T is described as in the note, and the added sentence states what Section 6.5 proves |
| 7, row C93 and its test | claims.md; `test_C93_one_element_sets` | Yes | Yes. Row and comment both say that no H_E is computed for the four families |

The added remark in row C94, that no test touches the topological statements or Q_8, is also right.

**The Tijdeman argument, step by step (line 753).**

1. *Hypothesis.* The construction works for a sequence that starts with 2, with the inequality for all large i. This is stated as not checked. It no longer fails at n_1 = 1, n_2 = 2.
2. *The gaps tend to infinity.* Correct, since n_i^(1−θ) → ∞.
3. *No infinite E has all its primes in reach in S.* Correct. For different a, b ∈ E, the integers e + a and e + b lie in E + E, so they are composed of primes in S. They differ by |a − b| and are arbitrarily large, which contradicts step 2.
4. *Λ, the complement of S, is infinite.* True, but no reason is given. If only finitely many primes were missing from S, every n ≡ 1 modulo their product would be composed of primes in S, and the gaps would be bounded.
5. *Λ is a class of no realised partition.* True, but the link to step 3 is not stated. By C91, a realised partition with Λ as a class has Λ = P ∖ P(E). So P(E) = S is infinite, hence E is infinite, and step 3 excludes this.
6. *Only the second statement of the Theorem would follow, not the first.* Correct.

So the implication holds. Steps 4 and 5 need one clause each to be complete as written.

## 2. New errors or contradictions

None found.

- Line 707 agrees with Appendix C.15, with row C94 and with Section 6.2.
- Line 746 agrees with row C28, which does not mention Section 2.3.
- The condition in row C96 is the same as in line 753.
- The letter S in line 753 is a hypothetical set, not the set S of Appendix C.16. The text introduces it as "an infinite set S of primes that contains 2", so this is not an error.

## Remaining findings

**1. C96, line 753. Two steps not stated (wording; does not affect C96 or its tier).**
- Sentence: "This would give an infinite set Λ, the complement of S, that is a class of no realised partition, which is the second statement of the Theorem (an infinite class can be impossible; C96)."
- Reason: the sentence before it excludes only infinite sets E. Why a realised partition needs an infinite E, and why Λ is infinite, is left to the reader.
- Fix: "The complement Λ of S is infinite, since otherwise the gaps would be bounded. If Λ were a class of a realised partition, P(E) would be S (C91), and E would be infinite. So Λ would be a class of no realised partition, which is the second statement of the Theorem (an infinite class can be impossible; C96)."

This can be done with the tier change or after it. If you use the text above without changes, I see no need for another re-read.

## 3. Open findings on proofs

None, for C93, C94, C95 or C96.

## 4. Tiers

I agree with raising the four rows from CONJECTURE to PROOF, each with "human read pending":

- C93: PROOF (uses Lemma 1)
- C94: PROOF (uses C45 (1), Lemmas 1, 2, 4)
- C95: PROOF (uses Lemmas 1, 3, 4 and the scaling remark of Section 3.2; Lemma 5 for {n ≡ 1 mod M} ∪ X; C82 (Lemmas R and I) and Dirichlet's theorem for the primes only)
- C96: PROOF (uses C91, quadratic reciprocity, Dirichlet's theorem)

At ec69ba8 the rows still read CONJECTURE, so I have not seen the change itself. When it is made:

- The Status column of all four rows must lose "review of the note version pending, tier unchanged until then" and name this review.
- The Check column mentions only the review of the draft. The review of the note version should be added there or in Status.
- The project rule asks for the reason in the commit message.

My agreement is a reviewer's judgement on the proofs. It is not the human read, which stays pending.

## Correction to my first report

In Stage 1, S8, I wrote "then k = 1 mod-4-wise". It should read: "then k = 1, by reduction mod 4, since all odd primes of the set are ≡ 1 mod 4". The argument is unchanged.

## Not checked

- I ran no test. The only change I saw in the test file is a comment, but I could not compare the file with its earlier state.
- I could not see the diff between 5d6c596 and ec69ba8. I read the passages you named and those listed at the top, not the whole note again.
- Tijdeman 1973 was not read. I judged only the logic of what the note says about it.

---

## Second disposition (added by the session, not part of the report)

- *Finding 1 (Section 7.1, Tijdeman).* Accepted, with the proposed text unchanged. It was not read again, as the report allows.
- *Tiers.* C93 to C96 are raised to PROOF in the next commit, with the wordings above. In each row the Status column names this review, and the Check column names the review of the note version next to that of the draft.
