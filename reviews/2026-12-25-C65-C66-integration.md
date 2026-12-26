# Review: integration of C65 and C66 (claims.md and note, uncommitted, 2026-12-25)

**Scope.** I read:
- `claims.md`: the tier legend and all rows, focusing on C46, C50, C54, C56–C58, C62–C66.
- The old C50 row (`/private/tmp/claude-501/s/253821274086/scratchpad/C50-old-row.md`).
- `note/partial-addition-symmetry.md`: Setup, Lemmas 1–5, the Proposition on sets that are not pinned, Open questions, Implications, Open checks, References.
- The drafts `drafts/2026-12-24-hypothesis-H.md`, `drafts/2026-12-24-asymmetric-cubic.md` and `drafts/2026-12-14-pinning.md`.
- The reviews `reviews/2026-12-24-C65-asymmetric-cubic.md`, `reviews/2026-12-24-C66-hypothesis-H.md` and `reviews/2026-12-19-proof-C50.md`.
- The scripts `scripts/hypH.py`, `scripts/cubic.py` and `scripts/refine.py`.
- `tests/test_claims.py` from C60 to C66, the results files `results/cubic.json` and `results/hypH.json`, and `.github/workflows/tests.yml`.

I ran nothing (no shell). I read the code, but I did not reproduce any computation.

**Verdict.** I found no mathematical error in the conditional argument. The note's argument for C66 is complete and matches the draft and `hypH.py`. The C50 statement and tier are unchanged. There are four gaps:
1. The C65 tier was raised before its agreed precondition was met.
2. The new citations have no References entries and are missing from Open checks.
3. The fractional-isomorphism remark is a new statement with no ledger row, and one of its steps is not flagged.
4. Rows C54, C56 and C57 are now stale, because the note cites them.

The rest are minor.

---

## Findings

### Errors

None found.

### Gaps

**G1. C65: raised to COMPUTED although its named minimality test does not run in CI (question 6).**
- At fault (row C65, Status): "open: CI does not install nauty, so it skips the minimality test); raised to COMPUTED and integrated into the note 2026-12-25".
- Why:
  - COMPUTED means "Reproduced by the named test". The parts of C65 that matter are minimality, "exactly 5" and the counts 0, 0, 0, 3, 8, 36. Only `test_C65_minimality_nauty` reproduces them, and it calls `pytest.skip('nauty not installed')`.
  - `.github/workflows/tests.yml` installs only `gap`, so CI is green without checking them. The fast test covers existence and "at least 5" only.
  - Both the draft ("For integration": "To settle before C65 is raised to COMPUTED") and the review (finding 1) made fixing this a precondition for the raise. It was not done.
- Fix, either of:
  - Change the CI line to `sudo apt-get install -y gap nauty`. `cubic.tool` already looks for the Debian `nauty-geng` names. Then confirm in the CI log that the test ran, not skipped, before committing the raise.
  - Or say so in the tier: "COMPUTED (minimality and the count reproduced only where nauty is installed; CI skips them)".

**G2. New citations have no References entries and are missing from Open checks (questions 4 and 7).**
- At fault:
  - "Schinzel's Hypothesis H (Schinzel and Sierpiński 1958; cited from memory, primary source not checked)"
  - "(Tinhofer; Ramana, Scheinerman and Ullman; cited from memory)"
  - Open checks: "As of 7 December 2026, three checks behind statements in this note are still open."
- Why:
  - None of these three works is in References.
  - The exact statement of H is load-bearing for the PROOF (conditional) tier of C66. Its source is unchecked, yet the Open checks table still says only three checks are open.
- Fix:
  - Add reference entries: Schinzel–Sierpiński 1958 (Acta Arith. 4), Tinhofer, and Ramana–Scheinerman–Ullman 1994 (Discrete Math.), all marked "not checked".
  - Add Open checks rows: "Statement of Hypothesis H (primary source not checked)" and "Colour refinement ≡ fractional isomorphism (cited from memory)". Update the count and the date.

**G3. The fractional-isomorphism remark adds a statement with no ledger row, and its last step is not flagged (questions 4 and 7).**
- At fault: "Under that equivalence, C50 would read: no pinned finite E has a fractional automorphism that mixes two elements of E."
- Why:
  - The integration was meant to add no new claims. This remark asserts a literature fact and a reformulation of C50, and no row in `claims.md` covers it.
  - The cited equivalence (Tinhofer; Ramana–Scheinerman–Ullman) is about a pair of graphs: two graphs are fractionally isomorphic iff refinement does not distinguish them.
  - The last sentence needs a different, single-structure form: two vertices share a stable colour iff some fractional automorphism has a positive entry at that pair. I believe that form is also true for plain graphs. But it is a separate step, it is not what the cited sentence says, and the remark does not flag it. The remark flags only the carry-over to the ternary structure.
  - "Fractional automorphism" and "mixes" are not defined for this coloured structure. This includes the vertex types, the exponent labels and the summand/sum roles in the triples, all of which an incidence graph would need as edge colours.
- Fix, either of:
  - Shorten the remark to its first three sentences.
  - Or change the last sentence to: "If both the equivalence and its per-vertex form (two vertices share a stable colour iff some fractional automorphism has a positive entry at that pair, also cited from memory) carried over, C50 would read …". Then add a ledger row, LITERATURE (cited from memory, not checked) or ANALOGY.

**G4. Rows C54, C56 and C57 are now stale, and (b) relies on C57 without saying its status (questions 5 and 7).**
- At fault, in the note's (b): "For S8, an iterated form of the conditions in First observations (claim C57), this is claim C56. It has only a proof sketch, not reviewed, and it assumes Conjecture C54".
- At fault, in the rows: C54, C56 and C57 all say "not in the note". None of their Where cells lists the note.
- Why:
  - The note now cites all three, so the ledger misdescribes where they are stated.
  - S8 is not defined anywhere in the note. Its sufficiency for pinning is C57, a CONJECTURE row ("proof in the draft, reviewed; not PROOF only because it is not in the note"; the S7, S8 step was "not re-read"). A reader of (b) is not told this.
  - (b) does not actually need C57: if S8 implies C46d, then S8 implies pinned by C64 (2).
  - What (b) says about C56 (a sketch, not reviewed) and C54 (a conjecture) is honest. "C54 is not needed for anything else here" is right: C58, C62, C64 and C66 never use the prime 2's colour.
- Fix:
  - In the rows: update the Where cells of C54, C56 and C57 to "Open questions, Question 3, first sub-item, What is open (b)". Change "not in the note" to "cited in the note, not proved there".
  - In the note: "For S8, an iterated sufficient condition for pinning (claim C57, proved in a draft, not in this note), …".

### Minor

**M1. The wording of check (c) admits a reading under which the next inference fails (question 3).**
- At fault: "(c) for every prime r ≤ 392, including 2, every polynomial is ≡ 1 mod r, coefficient by coefficient;"
- Why:
  - "Hypothesis H applies" infers "F(t) ≡ 1 mod r for every t, by (c)". That needs f ≡ 1 in 𝔽_r[t]: constant term ≡ 1, other coefficients ≡ 0. This is what `constant_mod(f, 1, r)` checks.
  - Read as "every coefficient ≡ 1", the inference fails (1 + t is not ≡ 1).
- Fix: "every polynomial is ≡ 1 in 𝔽_r[t] (constant term ≡ 1 and every other coefficient ≡ 0 mod r)".

**M2. "What is open" (a) overstates what an unconditional counterexample would need (question 5).**
- At fault: "Avoiding that takes a new idea, for example sums that are forced to coincide, or that share primes in a uniform way."
- Why:
  - Finding one explicit uniform labelling of one of the five graphs, by a larger search, would refute C50 unconditionally without a new idea. That is the "beyond the present search" of the Doubt paragraph.
  - The C18 route, two paragraphs up, is another candidate.
  - Only a proof avoiding H needs a new idea.
- Fix: "A proof that avoids H needs a new idea, for example …; an explicit labelling found by a larger search, or the second route above, would also settle (a)."

**M3. C46's row and the chemistry paragraph do not mention C66 (question 7).**
- At fault, row C46: "The restriction to pinned E is not refuted: by C58 it is C50".
- At fault, Implications (chemistry): "Exactness is proved when refinement separates the elements of E. Whether that covers every pinned E is open (Conjecture C50)."
- Why: both are literally true, but now incomplete.
- Fix: in both places, append "; assuming Hypothesis H it is false (C66)".

**M4. The note drops "connected" from C65's count.**
- At fault (Doubt paragraph): "The smallest asymmetric cubic graphs without 4-cycles have 14 vertices and 21 edges, and up to isomorphism there are exactly five of them (claim C65, computation)."
- Why:
  - Row C65 claims "exactly 5" only for connected graphs, and extends to disconnected graphs only for the smallest n.
  - The count also holds without "connected": each component is again cubic, 4-cycle-free and asymmetric, and no such graph has fewer than 14 vertices. The C65 review (finding 6) says so. But the row does not.
- Fix: add that sentence to row C65, or write "connected" in the note.

**M5. The tier legend does not anticipate a conditional PROOF (question 6).**
- At fault, the legend: "Its tier reads **CONJECTURE, REFUTED by Cn**, where Cn is the row with the counterexample, at COMPUTED or PROOF."
- Why:
  - Read mechanically, C66, at "PROOF (conditional on Hypothesis H)", could be taken to force C50 to REFUTED. Keeping C50 at CONJECTURE is right.
  - The proof also rests on a certificate that is not written in the note. The precedent for that is "PROOF + COMPUTED" (C8, C61).
- Fix:
  - Add to the legend: "A PROOF conditional on an open hypothesis proves the implication only; it does not refute a conjecture."
  - Optionally relabel C66 "PROOF (conditional on Hypothesis H) + COMPUTED (certificate)".

**M6. The note uses "graph" for the structure that the new remark says is not a graph.**
- At fault ("The open case for pinned E"): "pinning is decided by one refinement run on a graph of size polynomial in |E| and log max E".
- Why: the new remark says "The refinement used here treats the addition triples as ternary relations, not as vertices of a graph". The old C50 row said "structure".
- Fix: write "structure" in the complexity sentence. The Q3 intro and the chemistry paragraph's "coloured graph" could take a parenthetical "(with the addition triples as ternary relations)".

---

## Answers to the seven questions

### 1. Is the trimmed C50 row complete?

Where each sentence of the old row lives now:

| Old sentence | Now |
| --- | --- |
| "K1, the open half: every pinned finite nonempty E satisfies C46d (…)" | New row, word for word. **Statement unchanged.** |
| "The converse holds … C46's proved special case …; the "pinned" part needs only C46's proved half, which holds for all of G_E by Lemma 4." | New row, word for word. The note has it as the two *Proved* paragraphs (C64). |
| "So K1 says: a finite nonempty E is pinned iff C46d holds." | New row, word for word. |
| "E = ∅ satisfies both sides vacuously and is in no sample." | New row, word for word. |
| "By C58, K1 is equivalent to C46 restricted to pinned E." | New row, word for word. The note has it as the Lemma on refinement on pinned sets. |
| "K3 (C54) is not needed for any of this." | **No longer in any row.** The note has a broader, vaguer form in (b): "C54 is not needed for anything else here." Minor. Suggest putting the old sentence back in the row. |
| Complexity: "Under K1, pinning is decided by one refinement run … polynomial in the binary input length only if factoring is." | **Only in the note** ("The open case for pinned E"). All qualifications are kept: factorisations or a factoring oracle, unary input, binary only if factoring is. "structure" became "graph" (M6). The row keeps only a pointer ("the complexity remark … left to the note"). Nothing is lost, but the ledger, which is meant to be the ground truth, no longer holds the statement. Consider putting one line back. |
| "Pinning of finite E is decidable anyway, by search; what K1 adds is the complexity." | Note: "what C50 would add is the cost." Equivalent. |
| "The criterion is post hoc on the fitting set … It was stated before the held-out runs." | New row, moved to the Check cell, word for word. |
| "Doubt: C46 fails for E that is not pinned (C60), and there is a concrete route to a pinned counterexample." | Note: Counterexample and Route paragraphs. The new row's Doubt now cites C66 instead. |
| "By C62, a controlled-sum labelling of one asymmetric d-regular graph (d ≥ 2) gives a pinned E that refinement does not separate; C63 conjectures that such labellings exist." | Note: "A route to a pinned counterexample". Row C63. |
| "The graph can have no 4-cycle (C61), which excludes the Frucht graph" | Note: Route and Doubt paragraphs. Rows C61 and C63. |
| "the smallest cubic case needs at least 153 sums …, so it is out of reach of `controlled.py`" | Deliberately replaced by C65's 210, in row C63 ("out of reach of `controlled.py`") and in the note's Doubt ("beyond the present search"). This is a correction, not a loss. |
| Second route through C18 (midpoint relation, 1-WL may be blind, C61's obstruction not applicable) | Note: "A second route is also untested …", with all three points. In the new row it appears only as a pointer in the Where cell. |

The Check cell is otherwise identical, and the Status cell is extended accurately. **The tier (CONJECTURE) is unchanged.** Nothing else is missing.

### 2. Are the hypotheses of C62 restated and established?

Hypotheses of C62, as in the row and in the note's Proposition with the definition of a uniform labelling:

| Hypothesis | Where the new paragraphs establish it |
| --- | --- |
| Finite, simple | Conclusion. Holds for the C65 graphs; `graph_checks` checks it. |
| d-regular, d ≥ 2 | Conclusion: 3-regular. |
| Two disjoint edges | Asserted in the Conclusion. Trivial with 21 edges; `graph_checks` checks it. |
| No two vertices with two common neighbours (row only; the note derives it from uniformity) | Conclusion. Follows from C65 being 4-cycle-free. |
| Distinct odd prime labels | "A uniform labelling": prime because each label is one of the 224 values, odd and distinct by (e). This answers the C66 review's finding 2. |
| Adjacent sums 2^e·p_v·q, disjoint sums 2^f·q′, q and q′ odd primes, e and f fixed | Prime because they are among the 224 values; > 2 by (e), so odd; e = f = 1. The indexing by (v, {w, x}) is right, with the 42 pairs distinct because X has no 4-cycle. |
| New primes all distinct, none a label | Leaving out the finitely many t at which two of the polynomials agree, using (d). |

All are restated correctly and established. The only small point is the wording of (c) (M1).

### 3. Is the argument complete and correct, and does it match the draft and `hypH.py`?

Yes.
- **Statement of H:** standard. Irreducibility in ℤ[t] comes from (a) and (b) together: content 1 plus irreducible over ℚ.
- **No fixed prime divisor:**
  - r ≤ 392: correct under the reading in M1. The construction does give this: M/2 ≡ 0 mod every r ≤ 392, including 2.
  - r > 392: content 1 makes each factor nonzero in 𝔽_r[t], and the degree stays ≤ 392 < r, so some residue is not a root.
- **Exclusion of finitely many t:** correct.
- **H gives positive t:** so t ≥ 1, which (e) needs.
- **Step to "pinned":** the Proposition gives H_E ≅ Aut(X) = 1. Then Lemma 4 gives G_E = Sym(P ∖ P(E)), which fixes D pointwise, so E is pinned.
- **C46d fails:** all 21 elements of E fall in one of the eight classes.
- **Use of C58:** correct. It is the contrapositive of ⇐, and the direct argument (14 labels in one class, each its own orbit) is right too.
- **The 4-cycle-free condition** is needed only for distinct pairs {w, x}, and (d) covers it.
- **Agreement with the code:** M = 4·∏ odd r ≤ 392, a_v = Mα with α ≥ 1, b_v = 1 + Mβ, checks (a) to (e), and the counts all match `hypH.py` and the draft.
  - (e) "> 2 for all t ≥ 1" holds because all coefficients are ≥ 0 and f(1) > 2.
  - Distinct vertex values for every t ≥ 1 is checked by solving the linear equation.

### 4. Does the fractional-isomorphism remark assert anything unchecked beyond what it flags?

Mostly no, but one step is not flagged. The step from the pairwise equivalence to the per-vertex "mixes two elements of E" is not what the cited result says (G3).

### 5. Are "What is open" (a) and (b) honest?

- (a) is honest about why H is needed, but it overstates "takes a new idea" (M2).
- (b) is honest about C56 (a sketch, not reviewed) and C54 (a conjecture, used nowhere else in Q3). But it does not say that S8's sufficiency (C57) is proved only in a draft, and the rows C54, C56 and C57 are now stale (G4).

### 6. Are the two tier changes honest, and is the C63 row right?

- **C66:** honest as a PROOF of the implication "H ⇒ ¬K1". The proof is in the note, it was reviewed, and the certificate is reproduced by `test_C66_hypothesis_H_certificate`, which rebuilds all 5 families and compares their sha256. Points to fix: the legend (M5), and the fact that the reviewer ran nothing, so the certificate's arithmetic rests on the test alone.
- **C65:** the statement is finite, so COMPUTED is the right kind of tier. But the raise was premature (G1).
- **C63:**
  - The statement is unchanged.
  - "these exist: by C65" is properly cited.
  - "C66 proves this conjecture for those 5 graphs, assuming H; it says nothing about other graphs" is right.
  - The no-local-obstruction remark is right: labels ≡ 1 mod 4·∏ r make every half-sum odd and ≡ 1 mod each small prime r.
  - The Check cell's "No unconditional check" is accurate.

### 7. Is anything elsewhere now wrong or misleading?

- C46's row and the chemistry paragraph (M3).
- The C54, C56 and C57 rows (G4).
- Open checks and References (G2).
- Nothing about C46 for pinned E, C50, C63 or C65 elsewhere in the note is wrong: the Q3 intro, the open case, Route and Doubt paragraphs, and C44, C58, C60, C62 and C64 are all consistent.
- `drafts/2026-12-22-C46-controlled-sums.md` line 108 ("an asymmetric regular graph without 4-cycles is out of reach") is stale, but it is a discovery record.

---

## Checked and found right

- **Proposition (uniform graph sets):** re-read for d = 3. Every edge is paired with itself, 4 adjacent and 16 disjoint edges. The starting colours match `refine.refine` (membership in E; all primes alike), and so does the stopping rule.
- **C62's 8 classes:** an instance check exists only for d = 2 (`test_C62_*`). For d = 3 the proof is what carries it, as the C62 row says.
- **Counts:** 14 + 42 + 168 = 224; 42 + 168 = C(21, 2) = 210; 14 + 42 + 336 = 392; 28 conditions for C3 + C5.
- **C65 numbers:** the row, the note, `results/cubic.json` and the tests agree: 0, 0, 0, 3, 8, 36; smallest group sizes 6 and 2; five graph6 strings; nauty 2.9.3; commit 0275841, not dirty.
- **C66:** `results/hypH.json` records commit e10ec9f, `dirty: false`, every check passing on all 5 graphs, and no failed draws.
- **C66 test:**
  - It covers what the row says: content, irreducibility (discriminant and `factor_list`), ≡ 1 mod every r ≤ 392, mod 4, distinctness, values, and the graph hypotheses.
  - It has negative controls for each branch.
  - It runs the sanity check for one graph only, as the row says.
  - The row correctly calls the sanity check no evidence.
- **C66 dependencies:** C66 does not depend on C65's minimality or on nauty. `graph_checks` recomputes the graph hypotheses in plain Python.
- **Old C50 row:** every sentence is accounted for (table above), and the statement and tier are unchanged.

## Not checked

- I did not run `pytest`, `hypH.py` or `cubic.py`, and I did not do any arithmetic on the actual coefficients. That the certificate passes rests on the results file and on my reading of the code.
- I did not use git, so I did not confirm:
  - that the pre-registration sections are unchanged since their commits;
  - that `results/cubic.json` and `results/hypH.json` are tracked. git status shows them neither untracked nor modified, so they are probably committed.
- I did not check primary sources for Hypothesis H, Tinhofer or Ramana–Scheinerman–Ullman.
- I did not decode the graph6 strings by hand. The C65 review did all five; the C66 review did one.
- Parts of the note outside Setup through First observations, Open questions, Implications, Open checks and References.


---

## Fixes made (added by the session, not the reviewer)

The report above is the reviewer's text, unedited. Its quotations are from the text before these fixes. The old C50 row it cites from a temporary file is the one in `claims.md` at commit 063db7c.

| # | Fix | Where |
| --- | --- | --- |
| M1 | Check (c) now says "≡ 1 in 𝔽_r[t]: its constant term is ≡ 1 mod r, and its other coefficients are ≡ 0 mod r" | note |
| M2 | "A proof that avoids H needs a new idea …"; an explicit labelling from a larger search would also settle (a), and so might the second route | note |
| M3 | "assuming Hypothesis H, it does not (claim C66)"; "which is false assuming Hypothesis H (C66)" | note, chemistry paragraph; C46 row |
| M4 | "The smallest connected asymmetric cubic graphs without 4-cycles" | note |
| M5 | Sentence on conditional proofs added to the legend. The tier label of C66 is as the session's task fixed it; its tier cell names the computed certificate | claims.md |
| M6 | "a structure of size polynomial in …" in the complexity sentence; "coloured graph" elsewhere left as it was | note |
| Question 1, K3 | "C54 is not needed for anything else here" is now "Nothing above needs C54". The sentence was not put back in the C50 row | note |

All note fixes were also made in the Claude Doc. The fixes were not re-read by the reviewer.

## Gaps: G1 and G2 open, G3 and G4 fixed afterwards

- **G1** (C65): CI does not install nauty, so it skips `test_C65_minimality_nauty`. The test was run locally on 2026-12-25 with nauty installed and passed. CI was not changed, and the draft's "to settle before C65 is raised to COMPUTED" is not met.
- **G2**: no References entries for Schinzel–Sierpiński, Tinhofer, or Ramana–Scheinerman–Ullman, and no Open checks rows for them.
- **G3**: the last sentence of the fractional-isomorphism remark also uses a per-vertex form of the equivalence, which the remark does not flag; the remark has no ledger row. *Fixed 2026-12-25 at the user's request:* the note now states the per-vertex form, says it is from memory and not checked, and makes the last sentence conditional on it. No ledger row was added, because the remark is not a claim.
- **G4**: rows C54, C56 and C57 still say "not in the note", although the note now cites them; paragraph (b) does not give C57's status. *Fixed 2026-12-25 at the user's request:* the three rows and the status line of drafts/2026-12-14-pinning.md say that the note cites them, and (b) says that C57 is proved only in a draft. Tiers unchanged. Neither fix was re-read by the reviewer.
