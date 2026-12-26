# Review: C56 in the note (Lemma (doubles) and Proposition (the conditions make refinement separate E))

Scope: the working copy of `note/partial-addition-symmetry.md` on top of 197368a, and row C56 of `claims.md`. The reviewer had no shell and ran nothing. Asked to work the proof through from the note alone before opening the draft or earlier reviews. The session that commissioned the review did not say which step it found delicate, and gave no opinion.

The two reports are given in full; only the heading levels were changed. Their quotations and line numbers are from the text before the fixes each of them led to. The sections "Fixes made" and "After the re-read" are the session's, not the reviewer's.

## Review of the note's proof of C56 (the conditions make refinement separate E)

Reviewer: claim-reviewer agent, 2026-12-26. I had no shell and ran nothing: no test, script or git command. Everything below comes from reading and hand argument.

### Verdicts

| Item | Verdict |
| --- | --- |
| S6 ⇒ refinement separates E | Proved, for every finite nonempty E |
| S7 ⇒ refinement separates E | Proved, for every finite nonempty E |
| S8 ⇒ refinement separates E | Proved, for every finite nonempty E |
| (1)–(5) ⇒ refinement separates E, through S6 | Proved |
| Lemma (doubles) and Corollary | Proved |
| Note against the Claim cell of row C56 | Same statement, no more and no less |
| Can C56 be PROOF? | **Yes.** Nothing in the text stands in the way |

**I found no error and no gap.** There are seven minor findings. None touches the proof. Findings 1 and 2 (stale ledger rows) should go into the same commit as the note, because until then the note and `claims.md` disagree.

### Order of work

**Step A.** I read the note, lines 1–165 and 536–705. Line 705 is the heading after the open questions, so I also saw the other open questions. I worked the proof through from that text alone. My verdict, written before I opened anything else: sound for S6, S7 and S8, and for (1)–(5) through S6, with no error or gap in lines 603–657.

**Step B.** Only then I opened:
- `claims.md`, `scripts/refine.py` and the draft `drafts/2026-12-26-C56-refinement-separates.md`, together with a repository search for "C56" and related terms;
- then `drafts/2026-12-14-pinning.md`, parts of the C54 and C57 drafts, `scripts/pinning.py` (to line 165), `tests/test_claims.py` (lines 1385–1529), `note/README.md`, the `.tex` (lines 985–1144), and note lines 705 to the end;
- last, `reviews/2026-12-26-proof-C56.md` in full, and the start of the C57 draft.

**What I had already seen of earlier verdicts.** During Step A I was not fully blind. The commit titles in my starting context say "C56: proof that S1-S8 make refinement separate E, reviewed". So I knew that a reviewed proof existed, but not its findings. In Step B I saw that the earlier review of the draft found no error or gap. This did not change my view. The note's proof is the draft's proof in other notation.

### The proof, step by step

**Lists.** Each round records the old colour, so the three starting kinds never mix. The last round leaves the partition unchanged, so equal colour gives equal lists in terms of the final classes.

**Lemma (doubles).**
- *Step 1.* s_Z(V) is constant on V by the prime list, and w_Z(V) is constant on Z by the divisibility list. The double count |Z| · w_Z(V) = |V| · s_Z(V) and the product formula are right. If no prime of Z divides an element of V, both numbers are 0. If V = {1}, both sides are 1.
- *Step 2.* This needs {2} to be a whole class, which is the Proposition (refinement isolates 2). It gives J(Y′) = 2 · J(Y).
- *Step 3.* The sums give |W| = t · |Y′|. The summands give 2 · |W| = k · |Y|, because {b, b} gives two entries and also two factors b. The two products then force equality in (b + b′)² ≥ 4bb′ for every pair, so every pair is a double.
- *Step 4.* The entry (colour of a, colour of 2a) must occur in the summand list of a′. By Step 3 it can only come from a′ itself, so 2a′ ∈ Y′.

**Corollary.** Equal multisets stay equal after one equal element is removed from each.

**From passing to the claim.** The induction covers every state of every run, so it covers the complete run that ends with F = E.

**Start.** 1 is the only element of D with an empty prime list. For 2^k, the list has the single entry (colour of the prime 2, k), and the prime 2 is alone.

**(a), (b), (c).**
- (a) is applied only to elements of D: a, a + b and 2a all lie in D. deg(p) is the length of the divisibility list.
- (b) needs b ≠ a and b ≠ a′. Both hold because b is marked and a, a′ are not.
- (c) reads the pair {a, b} off the sum list, and a and b are alone.

**R1.** An a′ of the same colour is in E and unmarked, so it competes for the key. Entries 1 and 3 agree by (a), entry 2 by (b) and (a), and entry 4 by the Corollary and (a).

**R2.** d is alone, so any p′ of the same colour divides d with the same exponent. It is also unmarked, so the rule gives p′ = p.

**R3.** The first case is (c). In the second case, a′ + b = c because b and c are alone, so a′ = a.

**Several marks in one step.** Each argument uses only the state before the step.

**(1)–(5) through S6.** At the start M = {2} and F = F₀.
- K₆ determines the values used in (1), (2), (3) and (5), so one R1 step marks all of E ∖ F₀.
- (4) is R3 repeated from F₀. If F₀ is empty, (4) fails for nonempty E, so nothing is lost.

**Attempts to break it.**

| Case | Outcome |
| --- | --- |
| 1 ∈ E | Alone, by its empty prime list |
| All elements powers of 2 | F₀ = E, done at the start |
| \|E\| = 1 | The conclusion is trivial, and the induction still holds for the primes |
| 2a ∈ E for one of two elements of one colour | Excluded by the Lemma (doubles) |
| Y′ = Y in the Lemma | Would give J(Y) = 2 · J(Y), so it cannot occur, and no step assumes otherwise |
| An element of E that is also a sum | It is one vertex with both lists, and (c) and R3 allow for it |
| A prime that is also in D | Two vertices of different kinds, which never share a colour |

### Answers

**1. Justification.** Every step is justified, for each of S6, S7 and S8, and for (1)–(5) through S6.

**2. Exactness.** The Proposition states the Claim cell exactly: finite nonempty E, all eight conditions, conclusion "refinement separates the elements of E". Row C48 identifies (1)–(5) with S1–S5. The induction proves more (marked primes and elements are alone even if E does not pass), but the note does not claim this separately.

**3. The refinement rule.** It supports every use of "by stability". The four lists agree with the four bullets of the rule:
- the divisibility list and the prime list are bullets 1 and 2;
- the summand list is bullet 3 for a ∈ E, with (a, a, 2a) listed twice;
- the sum list is bullet 4, where {a, a} counts once.

`scripts/refine.py` does the same. For (a, a, 2a) both `append` calls act on `as_summand[a]`, and `as_sum[2a]` gets one entry.

**4. Circularity and dependencies.** There is no circularity. The Proposition (refinement isolates 2) uses only the rule and counting. The paragraph that (1)–(5) pass S6 uses only the definitions of keys and rules. The paragraph on what is used is correct in substance; finding 4 is about its wording.

**5. Notation.** I found no misleading clash.
- J, V, W, Y, Z, s_Z and w_Z are local and defined before use.
- t also occurs in the proof of the Proposition (refinement isolates 2), and M and F are reused in the section on Hypothesis H. Each is redefined there.
- The last sentence of line 112 on "marked" is accurate for the numbered propositions. The other uses of the word (lines 275–303 and 717) are outside its stated scope.
- Two small points of scope and wording are in findings 5 and 6.

**6. Item (b).** It does not overclaim, and it makes no density or probability statement. "32 of the 35,020 pinned sets of the fitting sample fail it" agrees with row C49 and with the assertions in `test_C49_fitting_set_coverage`. The statement about C50 is true. One reason is left unstated (finding 3).

**7. Places now out of date.** They are listed in findings 1, 2 and 7. In the `.tex`, the new passages I compared (from the four lists to the paragraph on what is used, and item (b)) match the `.md`, and so do the last sentence of line 112 and the two explicit references.

### The test

`test_C56_marked_are_singletons` tests the claim itself for each of S1–S8, the stronger induction statement, and the conclusion of the Lemma (doubles). It is a sanity check on finite sets, and both the test and the row say so. The tier rests on the proof, not on the test.

### Findings

**1. Minor. `claims.md`, row C56 is out of date.**
- Tier: "CONJECTURE (a full proof is in a draft and reviewed, no error or gap; not PROOF only because the proof is not in the note)".
- Where: "What is open (b): cited, not proved there".
- Check: "Proof in the draft of 2026-12-26".
- Status: "cited in the note since 2026-12-25, not proved there; integration into the note pending".
- Fix:
  - Tier: "PROOF (uses C54)".
  - Where: Open questions, Question 3, first sub-item: Lemma (doubles), Corollary, and Proposition (the conditions make refinement separate E); cited in What is open (b). Name the draft as the source of the proof. Naming the Lemma here also gives it a place in the ledger, which has no row for it.
  - Check: "Proof in the note", with this report.
  - Status: integrated and reviewed, human read pending.

**2. Minor. `claims.md`, three other rows are out of date.**
- C54, Claim: "With C56 (a conjecture; proof in a draft, reviewed), K3 makes each of S1–S8 imply C46d". Fix: "C56 (PROOF) uses K3 to show that each of S1–S8 implies C46d".
- C54, Where: "used in What is open (b)". Item (b) no longer mentions it. Fix: "used in the Lemma (doubles) and in the Proposition (the conditions make refinement separate E)".
- C57, Where: "cited in Open questions (Question 3, first sub-item, What is open (b))". Item (b) still names S6–S8 but no longer cites C57. Fix: "its definitions are used in the Proposition (the conditions make refinement separate E); C57 is named in the paragraph after its proof".
- C49, Status: "needs claim-reviewer review; not in the note". Item (b) now cites "claim C49, computation". Fix: add What is open (b) to Where, and write "cited in the note (the count for S8); needs claim-reviewer review". The note then rests this one number on a row that has not been reviewed, so a review of C49 is worth scheduling. This does not affect C56.

**3. Minor. Note, line 694, item (b): the nesting of the conditions is used but not stated.**
- At fault: "The conditions also do not reach every pinned set: S8 is not necessary for E to be pinned, since 32 of the 35,020 pinned sets of the fitting sample fail it", and "it says only that a pinned E that refinement does not separate must fail S8".
- Reason: failing S8 shows that a set is missed by all eight conditions only if S8 is the weakest. That is true. K₈ determines K₇, and K₇ determines K₆, so whatever a step may mark for S6 or S7 it may also mark for S8. A passing run for S6 or S7 is therefore a run for S8, and it can be continued until it is complete. (1)–(5) pass S6. The note does not say this.
- Fix: insert "S8 is the weakest of these conditions: K₈ determines K₇ and K₆, so a set that passes S6 or S7 passes S8."

**4. Minor. Note, line 657: "needed" does not match how the proof is written.**
- At fault: "The Lemma is needed only for S8, whose key records whether 2a ∈ E."
- Reason: the proof as written uses the Corollary, and so the Lemma, for S7 as well ("For S7 and S8, … By the Corollary"). The next sentences explain how S7 can avoid it, but leave out the last step.
- Fix: "The proof applies the Lemma, through the Corollary, to S7 and S8, but only S8 needs it, because its key records whether 2a ∈ E. … In S7, h_M(2a) is h_M(a) with v_2 raised by 1, since 2 ∈ M, so the colour of a already determines it, and one copy of it can be removed from the data of the summand list."

**5. Minor. Note, lines 603 and 657: the scope of "colour".**
- At fault: "From here to the end of their proofs, *colour* means stable colour", and then in line 657, after the end of the proofs, "so by (a) the colour of a already determines it".
- Reason: the word is used once outside its stated scope, and "(a)" refers to an item inside the finished proof.
- Fix: in line 603 write "From here to the end of the paragraph after their proofs", and in line 657 "by (a) in the proof".

**6. Minor. Note, line 635: "2" can mean two vertices.**
- At fault: "its prime list has the single entry (colour of 2, k)".
- Reason: if 2 ∈ E, there is a prime 2 and an element 2, with different colours. A prime list contains only colours of primes, so nothing false follows.
- Fix: "(colour of the prime 2, k)", and in the last sentence "Since the prime 2 is alone".

**7. Minor. Drafts that still call C56 a sketch, unproved or not integrated.** Add dated notes and leave the old text as a record.
- `drafts/2026-12-26-C56-refinement-separates.md`:
  - line 3: "C56 stays CONJECTURE until an integration session puts the proof into the note";
  - the section "For the integration session": mark it as done. Note the changed letters: C, C′, X, K, G, N in the draft are Y, Y′, V, Z, J, W in the note, and I, V, L, S are the four named lists.
- `drafts/2026-12-14-pinning.md`:
  - line 3: "C56 is still only cited there";
  - line 92: "C56 is still CONJECTURE until it is integrated into the note";
  - line 175: "C56 is still a sketch";
  - line 182: "S_i ⇒ C46d, C56, is still only a sketch";
  - the last column of the Inventory table (lines 65–73): the pointer in line 92 already replaces it, so no separate edit is needed.
- `drafts/2026-12-25-C54-two-isolated.md`: line 100, "is still only a sketch", and line 103, "still a sketch, still CONJECTURE".
- `drafts/2026-12-25-C57-local-closure.md`: line 190, "C56 is unchanged: still a sketch, still CONJECTURE"; line 198, "These are about C56 and stay true"; line 203, "It is still a sketch and still CONJECTURE".

In the scripts, tests and README files nothing has become false. `scripts/README.md`, line 35, covers "C48–C57" and is still right. The comment at `tests/test_claims.py`, lines 1451–1452, points to the draft, which still holds the proof; adding "and the note, Question 3" is optional. The PDF and the Claude Doc must carry the same text as the `.md`.

### Weakest step

Step 3 of the Lemma (doubles). It is the only step that does more than read data off a colour. It needs two exact counts to agree, the pair {b, b} to count twice both in the summand list and in the product, and Step 2, hence the Proposition (refinement isolates 2). I checked it in detail and regard it as fully proved.

### Not checked

- Whether any test passes, and every computed count (3,663; 35,020; 32; and the rest). I compared them only between files.
- The PDF, the Claude Doc and the hidden index files.
- The `.tex` outside lines 985–1144, except by searches for the passages named above.
- What exactly changed in the note, since I had no `git diff`. I relied on your list of changes.
- Lines 166–535 of the note, which I did not read, apart from searches for single words.
- The proofs of the other results in Question 3 (uniform graph sets, Hypothesis H), which this proof does not use. I did re-read the proof of the Proposition (refinement isolates 2), which it does use, and found it correct.
- Anything about infinite E.

---

## Fixes made (added by the session, not the reviewer)

Each finding was checked against the note, the ledger and the drafts.

| # | Result | Fix | Where |
| --- | --- | --- | --- |
| 1 | Agree | Tier, Where, Check and Status; the Claim cell was not changed | claims.md, row C56 |
| 2 | Agree, except for the wording of C54's Claim cell, which follows the author: "With C56 (PROOF)" | C54: Claim and Where. C57: Where. C49: Where and Status | claims.md |
| 3 | Agree that (b) used the nesting without stating it. The proposed fix was not used: the nesting is side claim B of the C57 draft, which the author wanted left out | (b) reworded so that it does not need the nesting | note, What is open (b) |
| 4 | Agree | As proposed, slightly reworded | note, paragraph after the proof |
| 5 | Agree | As proposed | note, *Lists read off a stable colour*, and the paragraph after the proof |
| 6 | Agree | As proposed | note, *Start* |
| 7 | Agree | Status lines and dated remarks; the older text was left as a record | the four drafts |

The same reviewer then re-read fixes 3–6. Fixes 1, 2 and 7 were made after that and were not re-read.

---

## Re-read of the fixes to findings 3–6 (follow-up to the review of the note's proof of C56)

Reviewer: claim-reviewer agent, 2026-12-26. I had no shell and ran nothing. I re-read `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md`, lines 601–696.

### Verdict

Findings 4, 5 and 6 are settled. Finding 3 is settled in substance: every sentence of item (b) is true. There is **one new minor finding**, because the word "only" in item (b) still leans on the nesting. I found no error and no gap. C56 can still be PROOF.

| Finding | Line | Settled? | Anything new? |
| --- | --- | --- | --- |
| 3. Nesting used but not stated | 694 | In substance | Yes, one minor finding |
| 4. "needed only for S8" | 657 | Yes | No |
| 5. Scope of "colour", and "(a)" | 603, 657 | Yes | No |
| 6. Two vertices called 2 | 635 | Yes | No |

**Finding 4.** The text now says that the proof applies the Lemma to S7 and S8 and that only S8 needs it. The reason for S7 is complete. The colour of a determines h_M(2a), the summand list counts it twice, and removing one copy leaves the last entry of K₇.

**Finding 5.** The scope now covers line 657, the paragraph after the proofs that uses "colour" in this sense. "By (a) in the proof" is unambiguous.

**Finding 6.** "Colour of the prime 2" and "Since the prime 2 is alone, it is the only prime dividing d" are correct, also when 2 ∈ E.

### Item (b), sentence by sentence

| Sentence | Follows from |
| --- | --- |
| "For the conditions (1)–(5) and S6–S8 … this is proved" | The Proposition (the conditions make refinement separate E) |
| "refinement is then exact for these sets" | The second proved part |
| "What is open is whether a typical finite E …" | A statement of what is open, with no claim |
| "No density or probability statement …" | Correct |
| "Nor does C56 settle C50" | True, but the reason given is not quite complete (see below) |
| "a pinned E that refinement does not separate must fail S8" | C56, read backwards |
| "S8 is not necessary for E to be pinned: 32 of the 35,020 …" | Claim C49, cited as computation |

### New finding

**1. Minor. Line 694, item (b): "only" still needs the nesting.**

- At fault: "It gives only that a pinned E that refinement does not separate must fail S8, and S8 is not necessary for E to be pinned".
- Reason: read backwards, C56 gives that such an E fails all of the conditions, not only S8. "Only … S8" is the full content just when failing S8 implies failing the others, and that is the nesting. In the same way, the 32 sets show only that S8 misses some pinned sets. Without the nesting, a reader cannot exclude that each of them passes S6 or S7.
- Fix, without the nesting: "Nor does C56 settle C50. It gives only that a pinned E that refinement does not separate must fail every one of these conditions, and some pinned sets do fail them all, for example {2, 37, 53}."
- If the count is kept, add: "S8 alone fails for 32 of the 35,020 pinned sets of the fitting sample (claim C49, computation)." Better still, to avoid reading "alone" as "only S8": "S8 fails for 32 of the 35,020 pinned sets of the fitting sample (claim C49, computation)."

The example can be checked by hand, so it needs no computation:

- *It is pinned.* Here D = {2, 4, 37, 39, 53, 55, 74, 90, 106}. Any φ = φ_σ ∈ G_E fixes 2, so if it moves an element of E, it swaps 37 and 53. Then it fixes 37 + 53 = 90 = 2 · 3² · 5, so σ fixes 3 and 5 (their exponents in 90 differ, and σ fixes 2). But it also sends 39 = 3 · 13 to 55 = 5 · 11, and 3 does not divide 55. This is a contradiction.
- *It fails S6, S7 and S8.* At the start M = {2} and F = {2}.
  - R1: 37 and 53 have equal keys in all three versions. 39 and 55 both have two odd primes with exponent 1, of degrees 2 and 1. 74 and 106 both have v_2 = 1 and one odd prime with exponent 1 and degree 2. The sum 90 is common to both. 37 and 53 themselves are primes of degree 2. None of these sums lies in E.
  - R2: the only available d are 2 and 4, which have no unmarked prime.
  - R3: it would need 37 or 53 to be 2 + 2 or 2 − 2.
  - So nothing can be marked, and the run is already complete.
- *It fails (1)–(5)*, because a set that satisfies one of them passes S6, as the note shows.

The example also supports the last sentence of line 657, that refinement may separate a set that satisfies none of the conditions. Row C49 records that refinement separates every pinned set of the fitting sample, and it names this set.

This finding does not block the change of tier.

### Not checked

- Whether anything else in the note changed. I had no `git diff` and relied on your statement. In lines 603–657 I noticed no change to the proof beyond the fixes.
- The `.tex`, the PDF and the Claude Doc after these fixes. They must carry the new wording of all four lines.
- The count 32 of 35,020, which I compared only with row C49 and the test's assertions during the first review.
- Findings 1, 2 and 7 (ledger and drafts), as you asked.

## After the re-read (added by the session, not the reviewer)

The new finding is right: "It gives only that …" still leaned on the nesting. Fixed by dropping the word "only". The proposed sentence, and the proof by hand for {2, 37, 53}, were not used: they would add a statement to the note that was outside this session's task. This one-word change was not re-read.

**Tier.** With no error or gap found, C56 was raised from CONJECTURE to PROOF. C50 is unchanged.

**Exports.** After the author had approved the final text, the same changes were made in the Claude Doc, and the two were compared: same text apart from export formatting. The `.tex` and PDF (both untracked) were regenerated with `scripts/note_to_latex.py`.
