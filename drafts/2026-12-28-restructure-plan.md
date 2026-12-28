# Plan: restructure of note/partial-addition-symmetry.md

Date: 2026-12-28. Integration session. Starting commit: d3200f2. Status: approved 2026-12-28.

Decisions of the author (2026-12-28): D1, Option A, with no hard cap on length. D2, approved: C39, C52, C53 and C55 are added, with the one status exception. D3, no: the Claude Doc is deprecated and is not updated; note/partial-addition-symmetry.md is now the source.

Line numbers (L) are those of the note at d3200f2. Baseline: `wc -w` gives 24,179 words; `pytest -m "not slow"` gives 142 passed, 9 deselected.

## 1. Decisions needed

**D1. The length target cannot be met by deleting repetition.** Approximate count by block:

| Part of the note | Words |
| --- | --- |
| Definitions, statements and proofs, with the short remarks attached to them | 16,400 |
| Related work and The logic thread ("light edits only") | 900 |
| References ("unchanged") | 900 |
| Everything else: Summary, Motivation, examples, prior work, open questions, Implications, Open checks | 5,900 |

The first three rows are already about 18,200. Deleting repetition and status chatter should save 1,300 to 1,800 words, and the glossary and section introductions add about 500, so the whole file would end near 23,000.

- **Option A (recommended).** Count the target on the main text, without appendices and References. Examples become Appendix A, the computations Appendix B, and the two longest proofs, C32 (Steps 1–5) and C56 (lists, Lemma (doubles), Corollary, proof), move unchanged to Appendix C. Their statements, and the *Idea* paragraph of C32, stay in the main text. Estimate: main text about 16,000, whole file about 23,000. No content is cut.
- **Option B.** Keep all proofs in place and accept about 20,000 words of main text.
- **Option C.** Cut content to reach 18,000 in total. Candidates: the first profinite construction C14 (L415–443, about 580 words; the Theorem C40 supersedes its result, but C14 has its own ledger row) and the second proof C36 (L202–216, about 600). Even both together are not enough.

**D2. C39, C52, C53 and C55 are not in the note now.** The outline puts C39 in Examples and C52, C53, C55 in the computational appendix. The ledger says C52, C53 and C55 are "not in the note" and still need a claim-reviewer review. Adding them makes that status text false, but the rules forbid status changes. Proposal: add one or two sentences for each, at its ledger tier, and allow one exception: "not in the note" becomes "in the note (Appendix B) since 2026-12-28". "Needs claim-reviewer review" stays. Otherwise I leave all four out.

**D3. The Claude Doc.** note/README.md says the .md is an export of the Claude Doc, so a later export would overwrite this work. Proposal: update the Doc once, after the review and after you have seen the final text. I have not checked whether the Doc still matches the .md; I will do that first.

## 2. Points in the brief that the ledger does not support as worded

I would word these as follows.

1. **C10 is not a rigid family.** The powers of 2 have G_E = Sym(Q′), an infinite group. C10 goes with the finitely generated sets (C19–C21), as the contrast to the rigid families C11–C13, C30 and C31. C29 concerns primes up to N: every prime in reach is fixed, but G_E is not trivial.
2. **C61 is not a failure of refinement.** It proves that a 4-cycle rules out a uniform labelling, and in its three computed sets the classes are the orbits. The failures are C60 (computed) and C62 (for X not vertex-transitive).
3. **"Generically rigid" is not proved.** C24 is a CONJECTURE and C55 is EVIDENCE. The Summary says "we expect" for the generic half.
4. **No finite E is rigid** (Lemma 4, C59). So "generic theorem for random finite E" must be about E being pinned, or separated by refinement. This is the wording of the present *What is open* (b).
5. **"Refinement decides pinning for sets certified by S1–S8"** is proved for finite nonempty E only (C56).
6. **K1 is not a name used in the note.** The note says Conjecture C50. I would write "Conjecture C50 (K1)" once, in the glossary.
7. **"Distinguishing cost" may clash with an existing term.** From memory, unchecked: the literature has a "cost of 2-distinguishing", meaning the smallest size of a colour class. The glossary would define our use as informal, and Open checks would list the clash.
8. **1-WL.** The refinement here runs on a structure with ternary addition triples, not on a plain graph. The glossary says so, since the note's own remark (L696) leaves the transfer to a graph unchecked.

## 3. New structure

1. Summary
2. Motivation
3. Setup and vocabulary (3.1 Definitions, 3.2 Glossary)
4. Structure (4.1 Basic lemmas, 4.2 Sets that are not pinned, 4.3 Monotonicity and transfer, 4.4 Colour refinement)
5. Part A: generic rigidity (5.1 Certificates for pinned sets, 5.2 Refinement on certified sets, 5.3 Natural families, 5.4 Finitely generated sets, 5.5 Thin rigid sets)
6. Part B: universal expressiveness (6.1 Every finite group as H_E, 6.2 Every finite group as G_E, 6.3 Profinite products, 6.4 Where refinement fails, 6.5 Conjecture C50 under Hypothesis H)
7. Related work
8. The logic thread
9. Open questions (with Further directions)
10. Implications
11. Open checks
- Appendix A: Examples (A.1 Table, A.2 Diagonal symmetry, A.3 Chiral sets, A.4 Explicit certificates, A.5 Even perfect numbers)
- Appendix B: Computations
- Appendix C: Long proofs (C.1 proof of C32, C.2 proof of C56) [Option A only]
- References

The question labels Q1–Q9 stay as they are, also in Further directions. The ledger refers to them, partly in columns I may not edit.

## 4. Map of the note

"Verbatim" means the text moves unchanged except for cross-references, section names, and list indentation (the Question 3 material is now nested inside a list item).

| Lines | Content | Claims | New place | Treatment |
| --- | --- | --- | --- | --- |
| L1–4 | Title, byline | | Title | keep |
| L5–12 | Summary | | 1 | rewrite (draft in section 6) |
| L13–22 | Motivation | | 2 | trim |
| L23–34 | Definitions, Aut(ℕ⁺, ·) ≅ Sym(P) | C1 | 3.1 | verbatim; glossary added after it |
| L35–42 | Lemmas 1 and 2 | C2, C3 | 4.1 | verbatim |
| L43–44 | Why the relation, not the equation | | 3.1 | verbatim |
| L45–48 | Introduction to First observations | | 4, 6 | split between the section introductions |
| L49–64 | Lemmas 3, 4, 5; initial segments; trichotomy | C4, C5, C6, C7 | 4.1 | verbatim |
| L65–77 | Proposition (sets that are not pinned); splitting remark | C45 | 4.2 | verbatim |
| L78–93 | Proposition (when a pair is pinned) | C51 | 5.1 | verbatim |
| L94–111 | Proposition (sufficient conditions for pinned E); instances | C48 | 5.1 | verbatim |
| L112–163 | Definitions of S6–S8; Proposition (iterated conditions); remarks | C57 | 5.1 | verbatim |
| L164–165 | Non-monotonicity | C8 | 4.3 | verbatim |
| L166–179 | Diagonal symmetry; table of examples; search sentence | C15, C16, C43, C44 | A.2; the search sentence to B | verbatim |
| L180–189 | Chiral sets and cyclic groups | C17 | A.3 | keep; drop the lead-ins to the theorem that 6.1 repeats |
| L190–201 | Theorem (every finite group occurs) | C18 | 6.1 | verbatim |
| L202–217 | A second proof, without Green and Tao | C36 | 6.1 | verbatim |
| L218–219 | Prior work on the theorem | C18 | 6.1 | verbatim |
| L220–244 | Explicit certificates | C16, C33, C34, C35, C36 | A.4 | verbatim |
| L245–308 | Theorem (every finite group is a whole G_E) | C32 | 6.2; Steps 1–5 to C.1 | verbatim |
| L309–310 | Prior work on this theorem | C32 | 6.2 | verbatim |
| L311–322 | Finitely generated sets never become rigid; Corollary; free shares | C19, C20, C21 | 5.4 | verbatim |
| L323–324 | Prior work | C26 | 5.4 | verbatim |
| L325–344 | Proposition (rigid sets can be arbitrarily thin); Remark | C59 | 5.5 | verbatim |
| L345–346 | Transfer | C9 | 4.3 | verbatim |
| L347–361 | Table of examples | C6, C10–C14, C37, C40 | A.1 | verbatim, pointers updated |
| L362–365 | Powers of 2 | C10 | 5.4 | verbatim |
| L366–369 | Fibonacci numbers | C11 | 5.3 | verbatim |
| L370–373 | Lucas numbers; contrast with the powers of 2 | C30 | 5.3; the contrast to 5.4 | verbatim; the contrast is merged with L343, which repeats it |
| L374–388 | Even perfect numbers | C37, C38, (C39: D2) | A.5 | verbatim |
| L389–390 | Odd primes | C12 | 5.3 | verbatim |
| L391–404 | Primes up to N | C29 | 5.3 | verbatim |
| L405–414 | Squares up to N; all squares | C31 | 5.3 | verbatim |
| L415–444 | A profinite factor; construction details; case check | C14 | 6.3 | verbatim |
| L445–480 | Theorem (G_E can be infinite and profinite) | C40 | 6.3 | verbatim |
| L481–488 | Corollary (finite products); remarks | C41 | 6.3 | verbatim |
| L489–498 | Proposition (covering does not force triviality) | C42 | 6.3 | verbatim |
| L499–521 | Related work | C28 | 7 | light edits |
| L522–538 | The logic thread | C25 | 8 | light edits |
| L539–541 | Q1 Triviality criterion | C22, C42 | 9 | open part kept; the answered part is in 6.3 |
| L542 | Q2 The profinite regime | C40 | 9 | open part kept; the answered part is in 6.3 |
| L543 | Q3 lead: the dictionary | C18, C32, C40 | 9 | open part kept; repeated results dropped |
| L544–545 | Does colour refinement find the orbits? | C44, C46, C60 | 4.4 and 6.4 | question to 4.4, answer to 6.4 |
| L546–554 | The refinement rule | C54 | 4.4 | verbatim |
| L555–558 | The two parts marked *Proved* | C64 | 4.4 | verbatim |
| L559–562 | Lemma (refinement on pinned sets) | C58 | 4.4 | verbatim |
| L563–564 | Counterexample | C60 | 6.4 | verbatim |
| L565–582 | Uniform sums; Proposition (uniform graph sets) | C62 | 6.4 | verbatim |
| L583–602 | Proposition (refinement isolates 2); remarks | C54 | 5.2 | verbatim |
| L603–658 | Lists; Lemma (doubles); Corollary; Proposition (the conditions make refinement separate E); remarks | C56 | 5.2; lists, Lemma, Corollary and proof to C.2 | verbatim |
| L659–660 | The open case for pinned E | C50 | 6.5; the sample counts also in B | keep |
| L661–662 | A route to a pinned counterexample | C61, C63 | 6.5 | verbatim |
| L663–664 | Doubt | C63, C65 | 6.5 | verbatim |
| L665–688 | Conditional counterexample (Hypothesis H) | C66 | 6.5 | verbatim |
| L689–690 | Second route | C18 | 6.5 | verbatim |
| L691–695 | What is open (a), (b) | C49, C50, C56 | 9; the count for S8 also in B | keep, trim repetition |
| L696 | Remark (fractional isomorphism) | C50 | 6.5 | verbatim |
| L697 | When is H_E a product of symmetric groups? | C47 | 9, under Q3 | keep, called an observation fitted to data |
| L698 | Q4 Group versus equation | | 9 | keep |
| L699 | Q5 Rate of collapse | C23, C29, C31 | 9, Further directions | condense |
| L700 | Q6 Definability and decidability | | 9, Further directions | condense |
| L701 | Q7 Variants | | 9, Further directions | condense |
| L702 | Q8 Random sets | C24, C45, C59 | 9 | keep, trim |
| L703–704 | Q9 Construction history and rigidity | C19 | 9, Further directions | condense, keep the disputed-claims hedge |
| L705–724 | Implications | C27, C44, C60, C66 | 10 | trim; every label kept |
| L725–734 | Open checks | C18, C28, C32 | 11 | rewrite (section 7) |
| L735–783 | References | | References | unchanged |

## 5. claims.md: "Where / depends on" column

Only the words that name a place in the note change. Dependencies, draft paths and "Research question 2" (an item of the session-summary Doc, not of the note) stay.

| Rows | New place in the note |
| --- | --- |
| C1 | Setup and vocabulary |
| C2, C3, C4, C5, C7 | Structure (Basic lemmas) |
| C45 | Structure (Sets that are not pinned); Summary; Q8; Implications |
| C8, C9 | Structure (Monotonicity and transfer) |
| C64, C58 | Structure (Colour refinement) |
| C48, C51, C57 | Part A (Certificates for pinned sets) |
| C54, C56 | Part A (Refinement on certified sets); C56 also Appendix C |
| C11, C12, C13, C29, C30, C31 | Part A (Natural families) |
| C10, C19, C21, C26 | Part A (Finitely generated sets) |
| C59 | Part A (Thin rigid sets); its pointers in the Summary, Part A and Q8 |
| C18, C36 | Part B (Every finite group as H_E); C36 also Appendix A |
| C32 | Part B (Every finite group as G_E); Appendix C |
| C14, C40, C41, C42 | Part B (Profinite products) |
| C46, C60, C62 | Part B (Where refinement fails); C46 and C60 also Implications |
| C50, C61, C63, C65, C66 | Part B (Conjecture C50 under Hypothesis H) |
| C47 | Open questions (Q3, product criterion) |
| C15, C16, C17, C33, C34, C35, C37, C38, C43 | Appendix A (Examples) |
| C44, C49 | Appendix B (Computations); their other pointers updated |
| C39, C52, C53, C55 | only if D2 is approved: C39 Appendix A, the others Appendix B |

Unchanged: C6, C20, C22, C23, C24, C25, C27, C28. They name a lemma, a claim, a question label or a section that keeps its name.

## 6. Draft Summary

> Allow addition only on a set E of positive integers, and let G_E be the group of prime permutations that survive. It lies between Sym(P), with no addition, and the trivial group, with full addition. The thesis of this note has two halves: partial addition can express every finite symmetry, and we expect that a typical infinite E leaves none. The first half is proved. The second is proved here only for particular sets and families; for random sets it is a conjecture (C24). Colour refinement (1-WL) runs through both halves. It is exact on every finite set that our certificates cover, but not on every finite set.
>
> *Rigidity.* G_E is trivial exactly when E is pinned, meaning that no symmetry moves an element of E, and the valuation profiles separate the primes (C7, C45). Eight conditions, S1 to S8, each force a finite nonempty E to be pinned (C48, C57). For such E refinement isolates the prime 2 (C54) and separates the elements of E (C56), so its classes on primes are exactly the orbits (C64). G_E is trivial for the primes, the odd primes, the squares, the triangular numbers, and the Fibonacci and Lucas numbers (C11–C13, C30, C31). No finite E is rigid, but rigid sets can be arbitrarily thin (C59).
>
> *Expressiveness.* Every finite group is the constrained part H_E of G_E for some finite set E of primes (C18, C36), and the whole of G_E for some infinite E (C32). Every countable product of finite symmetric groups occurs as well, for instance (Z/2)^ℕ (C40, C41). Refinement can fail: for one explicit set of eight products it merges two orbits (C60, computed), and the reason is general (C62). Whether it can fail for a pinned finite E is open. Assuming Schinzel's Hypothesis H, it does (C66), and Conjecture C50 (K1) is then false.

## 7. Open checks: proposed contents

Dated 28 December 2026. Kept: the three novelty checks (C28, C18, C32: MathSciNet not searched), and the human read of every main proof. Added from the ledger or the note:

- no literature search was made for C59;
- Maurin 1997: only the abstract was seen (C25);
- Hasse 1966 and Tinhofer 1986 are cited through other papers and were not read;
- the transfer of fractional isomorphism to this structure is not checked (L696);
- C49 still needs a claim-reviewer review (with D2, also C52, C53 and C55);
- to be checked: the literature on distinguishing numbers and base size, and the term "distinguishing cost". No result from it is used.

## 8. Noticed, not to be fixed in this session

1. L717 (Implications) says that for pinned E "exactness is observed, not proved". Since C56 this is too weak: for pinned sets that satisfy S1–S8 it is proved. The same paragraph does say that exactness is proved when refinement separates E.
2. L319 and L703 cite "the bases theorem", but no statement in the note has that name. It means *Finitely generated sets never become rigid*.
3. L659 cites "held-out set A" and "held-out sets B", which the note never defines. Appendix B would define them if D2 is approved.

## 9. Execution, after approval

1. Work on a branch `restructure-note`, not on master.
2. Commits, each a coherent state whose subject ends with "(integration)": (i) Setup and Structure; (ii) Part A; (iii) Part B; (iv) Examples and appendices; (v) Open questions, Implications, Open checks; (vi) Summary and Motivation. Each commit updates the ledger rows of the parts it moves.
3. After each commit, a script compares every block marked "verbatim" with d3200f2 and lists all differences; only cross-references may differ. It also checks that every claim ID cited before is still cited, and that only the Where column of claims.md changed (plus the exception in D2).
4. Run the fast tests, and regenerate the .tex and PDF with `scripts/note_to_latex.py` (both are ignored by git).
5. Run the claim-reviewer agent. It has only Read, Grep and Glob, so it cannot run `git diff`: I give it the old note, the old ledger and the diff as files. I write its report to reviews/2026-12-28-restructure.md, fix what it finds, and ask it to re-read the fixes.
6. Final message: word counts, what was flagged and not fixed, and the reviewer's verdict.
