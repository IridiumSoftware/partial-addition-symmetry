# Plan: a clean foundational paper from note/partial-addition-symmetry.md

Date: 2026-12-30. Integration session. Starting commit: 0a99c5f. Status: approved on 2026-12-30, with proposals D1 to D5.

Line numbers (L) are those of the note at 0a99c5f. Baseline: `pytest -m "not slow"` gives 170 passed, 10 deselected; `note_to_latex.py` produces the PDF.

## 1. Decisions needed

**D1. "Permutation level" cannot mean "a prescribed subgroup of Sym(P)" for C40, C41 and C69.** Those theorems prescribe the sizes c_k and the action. The primes in the classes C_k (and in Λ) are chosen by the construction, and the note says four times that prescribed classes are open. The brief itself lists the prescribed partition as open in Section 6. Proposal: define the level in two strengths.

- *Permutation level*: the action is prescribed, the primes that carry it are chosen by the construction. C40, C41 and C69 reach this.
- *Permutation level, strong form*: a given subgroup of Sym(P), with its primes. No theorem in the note reaches this. It is the target of Section 6.

**D2. C47 is refuted, not only "fitted to finite data".** Since 0a99c5f its tier reads CONJECTURE, REFUTED by C78. Proposal: Appendix B gives it as a criterion that was fitted to the search over small sets, holds there, and is false in general, with {45, 75} (C78) as the counterexample. |E| ≤ 3 describes the data it was fitted to, not a range where it holds: the counterexample has two elements.

**D3. The Open checks section has no place in the new structure.** Proposal: dissolve it. Each hedge moves to its result and is stated once there (table in section 4). The lines on reviews and pending human reads are cut; the ledger has them per row.

**D4. Some ledger text outside the "where" column will become stale.** It names places that disappear or move: C18, C28 and C69 (Status: "Open checks"), C45 (Claim: "Summary; Q8; Implications"), C72 (Tier: "Appendix C"; Status: "Open checks"), C73 (Status: "Appendix B"). The brief allows no other ledger changes. Proposal: one exception, for these place names only, in these six rows. Otherwise I leave them and list them in the report.

**D5. Cuts the brief does not name.** Proposal: cut

- the two paragraphs on noncommutative geometry (L563–565, 149 words), whose own text calls the link "thematic";
- the term "distinguishing cost" (L49), which nothing uses; one sentence in Related work keeps the fact that the literature on distinguishing numbers and base size was not searched;
- about half of the remark on fractional isomorphism (L540), with its "not checked" kept.

## 2. Where the brief's wording is stronger than the ledger

I would word these as follows.

1. **"Typical sets are rigid in this sense."** Rigid means G_E = 1. No finite set is rigid (C59), and for infinite random sets rigidity is Conjecture C24. What is proved (C67, C68): a random finite set, in two ranges of k, is pinned and separated with probability tending to 1.
2. **"Pinning and valuation profiles deciding the constrained part."** True for pinned E (C7). In general profiles give only the kernel, and H_E is an extension of it by ρ(H_E) (C45).
3. **"Prescribed permutation groups can be realised."** See D1. Proved for products of symmetric groups of prescribed sizes, on primes the construction chooses.
4. **"The known obstruction" to prescribed partitions** (a prescribed class dividing an earlier element of D) is an artifact of the construction: step 1 picks fresh primes. The note proves nothing that excludes any partition of P ∖ {2}. The proved constraints are those in 6.2.
5. **C32 in two stages.** The note does not prove that the finite stage alone has constrained part Γ, and the e_i are not the set E of C18. The two-stage text will say what each stage does, and nothing about the group of the first one.
6. **C50** is open for |E| ≥ 3 only; |E| ≤ 2 is proved (C76, which the brief does not place; I put it in 5.3).
7. **C14** (the first profinite factor) is not placed by the brief either. C40 supersedes it, but its row stays, so it goes to Appendix C before the proof of C40.
8. **C19.** The displayed theorem proves only the divisibility statement, with no citation. "Infinitely many free primes" needs Chebotarev. They get separate labels.
9. "CFS" occurs nowhere in the repository. I read it as the rest of the Implications section (sampling, learning, Rosen's closure), which goes in any case.

Resulting thesis for the introduction:

> Partial addition on the positive integers gives a closed group G_E of prime permutations: a constrained part times the symmetric group on the free primes. For a pinned set, the valuation profiles determine the constrained part. In general it is an extension of a product of symmetric groups by the permutation group it induces on E. Random finite sets, in two ranges of size, are pinned with probability tending to 1, and colour refinement then computes their group. That a typical infinite set is rigid is a conjecture (C24). Designed sets realise every finite group up to isomorphism, and they can defeat refinement. Every countable product of finite symmetric groups is realised with its action, on primes that the construction chooses. This is a first step toward classifying the closed groups that occur.

## 3. New structure and word counts

Before: main text 20,970, appendices 14,662, References 1,182.

| Section | Words, estimated | Of which newly written |
| --- | --- | --- |
| 1 Introduction | 780 | 780 |
| 2 Framework: 2.1 Definitions, 2.2 Basic lemmas, 2.3 Pinning and valuation profiles, 2.4 Additivity on pairs, 2.5 Monotonicity and transfer, 2.6 Levels of realisation | 1,680 | 330 |
| 3 Rigidity: 3.1 Certificates for pinned sets, 3.2 Natural families, 3.3 Finitely generated sets, 3.4 Thin rigid sets, 3.5 Random sets (pointer) | 3,050 | 330 |
| 4 Realisation: 4.1 Every finite group as H_E, 4.2 Every finite group as G_E, 4.3 Products of symmetric groups, 4.4 Free primes | 1,380 | 130 |
| 5 Colour refinement: 5.1 Definition, 5.2 Separating, determining, orbit-exact, 5.3 Certified sets, 5.4 Random finite sets, 5.5 Limits | 2,930 | 210 |
| 6 Toward Question 3: 6.1 The question, 6.2 Necessary conditions, 6.3 What is realised, 6.4 Prescribed partitions, 6.5 Extensions, 6.6 A direction | 870 | 640 (assembled, sources in section 6) |
| 7 Related work (7.1), the logic thread (7.2), open questions (7.3) | 1,560 | 60 |
| Hedges from Open checks, spread over the results | 160 | 0 |
| **Main text** | **12,400** | |
| A Examples | 1,820 | 0 |
| B Computations | 1,010 | 30 |
| C Long proofs | 15,270 | 140 |
| D Reach for sparse sets | 3,030 | 60 |
| **Appendices** | **21,100** | |
| References | 1,100 | 0 |
| **Whole file** | **34,600** | |

The main text loses about 40%. The file loses only about 6%, because the proofs move and are not cut.

Section numbers go into the headings, so that "Section 5" can be cited. `note_to_latex.py` then needs three small changes: strip the number (LaTeX numbers sections itself), treat the D in "Appendix D" as a letter and not as mathematics, and drop the special case for "Implications".

## 4. Map of the note

*Unchanged* means unchanged except for cross-references, the label and level in the heading, and "exact" → "orbit-exact". A dash means that no label or level applies. Section headings are replaced by those of section 3 and are not listed. The map was checked by script: every other line of the note is covered.

### Front matter, Setup, Structure

| Lines | Content | Claims | New place | Treatment | Label | Level |
| --- | --- | --- | --- | --- | --- | --- |
| L1–3 | Title, byline | | Title | unchanged | – | – |
| L5–11 | Summary | many | 1 | rewritten as the introduction | – | – |
| L13–21 | Motivation | | – | deleted | – | – |
| L25–35 | Definitions; Aut(ℕ⁺, ·) ≅ Sym(P); topology | C1 | 2.1 | unchanged | Theorem | – |
| L37–49 | Glossary | | 2.1, 3.1, 5.2 | each term defined once, where first used; "distinguishing cost" cut (D5) | – | – |
| L51–53 | Introduction to Structure | | – | deleted | – | – |
| L57–59 | Lemma 1 | C2 | 2.2 | unchanged | Lemma | – |
| L61–63 | Lemma 2 | C3 | 2.2 | unchanged | Lemma | – |
| L65 | Why the relation, not the equation | | 2.4 | unchanged | – | – |
| L67–69 | Lemma 3 | C4 | 2.2 | unchanged | Lemma | – |
| L71–73 | Lemma 4 | C5 | 2.2, called the structural backbone | unchanged | Lemma | – |
| L75 | Finite E; initial segments | C6 | 2.2 | unchanged | Theorem | – |
| L77–81 | Lemma 5; trichotomy | C7 | 2.2 | unchanged | Lemma | – |
| L83–94 | Proposition (sets that are not pinned) | C45 | 2.3 | unchanged | Proposition | – |
| L96 | Whether ρ splits | C45 | 2.3; cited in 6.5 | unchanged | – | – |
| L100 | Non-monotonicity | C8 | 2.5 | unchanged | Theorem | – |
| L102 | Transfer | C9 | 2.5 | unchanged | Theorem | – |
| L106 | Does refinement find the orbits? | C44, C46 | 5.2 | condensed; C46 given as refuted by C60 | – | – |
| L108–115 | The refinement rule | | 5.1 | unchanged | – | – |
| L117 | Orbits refine the classes | C64 (1) | 5.2 | unchanged | Proposition | – |
| L119 | Separating ⇒ orbit-exact and pinned | C64 (2) | 5.2 | unchanged | Proposition | – |
| L121–123 | Lemma (refinement on pinned sets) | C58 | 5.2 | unchanged | Lemma | – |

### Part A

| Lines | Content | Claims | New place | Treatment | Label | Level |
| --- | --- | --- | --- | --- | --- | --- |
| L125–127 | Introduction to Part A | | 3 | condensed | – | – |
| L131 | When a pair is pinned: statement | C51 | 3.1 | unchanged | Proposition | – |
| L133–143 | its proof | C51 | C | unchanged | – | – |
| L145 | {45, 75} | C78 | 3.1 | unchanged | – | – |
| L147–161 | Sufficient conditions (S1–S5), with proof | C48 | 3.1 | unchanged | Proposition | – |
| L163 | Instances; {45, 147} | C48 | 3.1 | unchanged | – | – |
| L165–191 | S6–S8: definitions; statement | C57 | 3.1 | unchanged | Proposition | – |
| L193–211 | its proof | C57 | C | unchanged | – | – |
| L213–215 | S6 contains S1–S5; not necessary; fitted | C57 | 3.1 | unchanged | – | – |
| new | Table S1–S8; two worked examples | C49 | 3.1 | section 5 below | Computation (counts) | – |
| L217–219 | Introduction to certified sets | | 5.3 | condensed | – | – |
| L221–223 | Refinement isolates 2: statement | C54 | 5.3 | unchanged | Proposition | – |
| L225–239 | its proof, remark | C54 | C | unchanged | – | – |
| L241 | At most two elements: statement | C76 | 5.3 | unchanged | Proposition | – |
| L243–253 | its proof | C76 | C | unchanged | – | – |
| L255–257 | The conditions make refinement separate E | C56 | 5.3 | unchanged | Proposition | – |
| L259, L265 | Random finite sets: statement | C67 | 5.4 | constant left unspecified | Theorem (via Hardy–Ramanujan 1917) | – |
| L260–263, L281 (one sentence), L288 (one sentence), L290 | Explicit constant 66.12 | C67 | 5.4, Remark | moved, not reworded | Remark (via Durkan 2026, a preprint) | – |
| L267–288 | proof of C67 | C67 | C | unchanged, less the two sentences on the explicit constant | – | – |
| L292–298 | Dense end: statement | C68 | 5.4 | unchanged | Theorem | – |
| L300–302 | Corollary, with proof | C68 | 5.4 | unchanged | Corollary | – |
| L304–306 | Outline; what is not covered | C68 | 5.4 | "not covered" merged with L599 and L605, stated once | – | – |
| L308–310 | Introduction to natural families | C11–C13, C29–C31 | 3.2 | becomes the table | – | – |
| L312–314 | Fibonacci numbers | C11 | 3.2 (row); proof C | unchanged | Theorem (via Lengyel 1995) | – |
| L316 | Lucas numbers | C30 | 3.2 (row); proof C | unchanged | Theorem (via Lengyel 1995) | – |
| L318 | Odd primes | C12 | 3.2 (row); proof C | unchanged | Theorem (via Chen–Chen 2010) | – |
| in L310 | Primes; triangular numbers; primes − 1; squares | C13 | 3.2 (rows) | in the table | Theorem (via Spiro 1992; Chung–Phong 1999; Park 2020; Chung 1996) | – |
| L320–332 | Primes up to N | C29, C23 | 3.2 (row); proof C | unchanged | Theorem; C23 Computation | – |
| L334–342 | Squares up to N; all squares | C31, C23 | 3.2 (row); proof C | unchanged | Theorem; C23 Computation | – |
| L344–350 | Bases theorem | C19 | 3.3 | unchanged | Theorem | – |
| L352 | Infinitely many free primes, positive density | C19 | 3.3 | unchanged | Theorem (via Chebotarev) | – |
| L354–356 | Corollary | C20 | 3.3 | unchanged | Corollary (via Chebotarev) | – |
| L358 | Free shares | C21 | 3.3 | trimmed | Computation; densities via Hasse 1966 and Pappalardi 2015 | – |
| L360 | Prior work | C26 | 3.3 | trimmed | – | – |
| L362–366 | Powers of 2 | C10, C70 | 3.3 | unchanged | Theorem; the density 17/24 via Hasse 1966 | – |
| L368–386 | Thin rigid sets | C59 | 3.4 | unchanged | Proposition | – |
| L388 | Remark | C59 | 3.4 | trimmed (repeats L366) | – | – |
| new | Pointer to 5.4 | C67, C68, C24 | 3.5 | one paragraph | – | – |

### Part B

| Lines | Content | Claims | New place | Treatment | Label | Level |
| --- | --- | --- | --- | --- | --- | --- |
| L390–392 | Introduction to Part B | | 4 | condensed | – | – |
| L394–406 | Every finite group occurs, Steps 1–3 | C18 | 4.1 | unchanged | Theorem (via Green–Tao 2008, Frucht 1939) | abstract, for H_E |
| L408 | Second proof: idea | C36 | 4.1 | condensed | Theorem (via Balog 1992) | abstract, for H_E |
| L410–422 | Second proof | C36 | C | unchanged | – | – |
| L424 | Prior work | C18 | 4.1 | unchanged | – | – |
| L426–434 | Every finite group is a whole G_E; black boxes | C32 | 4.2 | unchanged | Theorem (via Frucht 1939; Maynard 2016; Green–Tao 2010 and 2012; Green–Tao–Ziegler 2012) | abstract, for G_E |
| L436 | Idea | C32 | 4.2 | presented as two stages (section 2, item 5) | – | – |
| L438–442 | E infinite; prior work | C32 | 4.2 | unchanged | – | – |
| L446–474 | A profinite factor | C14 | C | unchanged | Theorem | a factor of G_E only: abstract |
| L476 | G_E can be infinite and profinite: statement | C40 | 4.3 | unchanged | Theorem | permutation and topological |
| L478–480 | Pointers | C41, C42, C69 | 4.3, 4.4 | condensed | – | – |
| L484–494 | Counterexample; uniform sums | C60, C46 | 5.5 | unchanged | Computation (one finite set) | – |
| L496 | Uniform graph sets: statement | C62 | 5.5 | unchanged | Proposition | H_E ≅ Aut(X): abstract, with the action on the labels |
| L498–504 | its proof | C62 | C | unchanged | – | – |
| L508 | The open case for pinned E | C50, C49, C53, C75–C77 | 5.5; the counts are in B | condensed; "weak test, none held out" kept | Conjecture | – |
| L510 | A route to a pinned counterexample | C61, C63 | 5.5 | unchanged | Proposition (C61, 4-cycles); Computation (C61, three sets); Conjecture (C63) | – |
| L512 | Doubt | C63, C65 | 5.5 | trimmed | Computation (C65) | – |
| L514 | Conditional counterexample: statement | C66 | 5.5 | unchanged | Theorem (assuming Hypothesis H), with a computed certificate | – |
| L516–536 | its proof | C66 | C | unchanged | – | – |
| L538 | Second route | C18, C50 | 7.3 | trimmed | – | – |
| L540 | Fractional isomorphism | C50 | 7.1 | halved (D5) | – | – |

### Related work to Open checks

| Lines | Content | Claims | New place | Treatment |
| --- | --- | --- | --- | --- |
| L542–561 | Related work, less the next row | C28 | 7.1 | unchanged |
| L563–565 | Noncommutative geometry | | – | deleted (D5) |
| L567–582 | The logic thread | C25 | 7.2 | shortened; Theorem (via Maurin 1997), marked as a direction |
| L586 | The labels Q1 to Q9 | | 7.3 | reworded: Q1, Q3, Q4 and Q6 keep their labels, the others are retired |
| L588 | Q1 | C22, C42 | 7.3 | unchanged |
| L590 | Q2 | C69 | 6.3, 6.4 | answered part is in 4.4 |
| L592–594 | Q3 | C3, C4, C7, C18, C32, C40 | 6; the Galois connection to 2.4 | assembled |
| L596–599 | Q3, refinement on pinned sets | C50, C56, C67, C68, C76 | 7.3 | the counterexample and the gap in k; repeats of 5.4 cut |
| L601 | Q3, product criterion | C45, C47, C78 | B | C47 stated as false (D2) |
| L603 | Q4 | | 7.3 | unchanged |
| L605–609 | Q8 | C24, C55, C75 | 7.3 | trimmed; the counts are in B; Conjecture, with Evidence |
| L613 | Q5 | C23, C70–C74 | – | deleted; its numbers are already in B (now D) |
| L615 | Q6 | | 7.2 | unchanged, as the open question of the logic thread |
| L617 | Q7 | | – | deleted; the clause on units is used in 6.6 |
| L619 | Q9 | | – | deleted |
| L621–639 | Implications | C27 | – | deleted; two facts found only there are kept (below) |
| L641–657 | Open checks | | at each result | dissolved (D3) |

Kept from Implications, because nothing else in the note says it: for {5, 6, 7} and {21, 55} the refinement classes are the orbits, but H_E is not the product of the symmetric groups on them (C43, C44; goes to 5.2); and in the constructions of C18, C32 and C36 a symmetry is determined by how it permutes E, so ker ρ is trivial (read off the proofs; goes to 6.5).

Where each hedge of Open checks goes:

| Hedge | New place |
| --- | --- |
| C28, C18, C32: zbMATH, arXiv and web searched, MathSciNet not | 7.1, 4.1, 4.2 |
| C59, C68, C69: no literature search | 3.4, 5.4, 4.4 |
| C67: constant rests on an unrefereed preprint and on Rosser–Schoenfeld 1962, not read; prior-art search limited | 5.4, Remark |
| C68: two ranges of k not covered; Nair 1982 not read | 5.4; References (already there) |
| C72: search on the rate limited; Bang, Zsigmondy, Carmichael not read | D (second half already there) |
| Hasse 1966, Tinhofer 1986 not read | 3.3; References (already there) |
| Fractional isomorphism not checked for this structure | 7.1 |
| Distinguishing number and base size: literature not searched | 7.1 |

### Appendices

| Lines | Content | Claims | New place | Treatment | Label | Level |
| --- | --- | --- | --- | --- | --- | --- |
| L661–675 | Table of examples | C6, C10–C14, C37, C40, C69 | A | pointers updated; labels as at each result | as there | – |
| L677–691 | Diagonal symmetry | C15, C16, C43 | A | unchanged | Computation | abstract |
| L693–703 | Chiral sets and cyclic groups | C17 | A | L701 trimmed | Computation | abstract |
| L705–730 | Explicit certificates | C16, C33–C36 | A | unchanged | Computation | abstract |
| L732–745 | Even perfect numbers | C37 | A | unchanged | Theorem (via Euclid–Euler) | – |
| L747–749 | The 52 known ones; residue test | C38, C39 | A | unchanged | Computation | – |
| L751–753 | Introduction to Computations | C50, C77 | B | trimmed | – | – |
| L755–761 | Small sets; fitting set; set B; pairs | C43, C44, C49, C52, C53, C77 | B | unchanged | Computation | – |
| L763–767 | Set A | C75, C55 | B | unchanged | Computation (C75); Evidence for C24 (C55) | – |
| L769 | Reach: computation | C73, C74 | D | unchanged | Computation (C74); Evidence for the rate of reach (C73) | – |
| L773–827 | Proof of C32 | C32 | C | unchanged | – | – |
| L829–885 | Proof of C56, Lemma (doubles), Corollary | C56 | C | unchanged | Lemma, Corollary | – |
| L887–946 | Proof of C68, Lemma (least common multiples) | C68 | C | unchanged | Lemma | – |
| L948–984 | Proof of C40 | C40 | C | unchanged | – | – |
| L986–992 | Corollary (finite products), with proof | C41 | 4.3 | unchanged | Corollary | permutation |
| L994 | Covering does not force triviality: statement | C42 | 4.3 | unchanged | Proposition | – |
| L996–1002 | its proof | C42 | C | unchanged | – | – |
| L1004 | Note on placement | | – | deleted | – | – |
| L1006 | Profinite times Sym(ℕ): statement | C69 | 4.4 | unchanged | Theorem | permutation and topological |
| L1008–1066 | its proof | C69 | C | unchanged | – | – |
| L1068–1074 | Reach: notation; primitive divisors | C71 | D | "Question 5" pointers replaced | Theorem (via Bang 1886, Zsigmondy 1892, Carmichael 1913, checked in Yabuta 2001) | – |
| L1076–1127 | Reach for sparse sets | C72 | D | unchanged | Proposition; parts (2) and (3) via the same | – |
| L1129–1186 | References | | References | entries cited only in deleted text go: Abrahão, Beck, Bost–Connes, Connes–Consani, Letelier, Sharma | – | – |

## 5. Newly written text that could assert something

Everything here is a definition, immediate, or a finite check by hand.

**2.4, Galois connection.** For a set Q of pairs let Add(Q) be the set of φ ∈ Aut(ℕ⁺, ·) that are additive on every pair in Q. For a set Φ of automorphisms let Pairs(Φ) be the set of pairs on which every φ ∈ Φ is additive. Then Φ ⊆ Add(Q) if and only if Q ⊆ Pairs(Φ). So both maps reverse inclusion, and their composites are closure operators. S_E = Add(E × E) is Galois-closed, and G_E is the part of it that maps E onto E (Lemma 1). Every Add(Q) is closed in Sym(P), by the argument of Lemma 2, but it need not be a group. Which Galois-closed sets are groups, and whether these match the groups G_E, is left open.

**2.6, levels.** *Abstract*: the group is isomorphic to G_E (or H_E). *Permutation*: for a group acting on a countable set Ω, there is an injection of Ω into P that carries the action to that of G_E (or H_E), which fixes every prime outside the image; the construction chooses the injection. *Strong form*: the injection is given in advance. *Topological*: isomorphic as topological groups. The permutation level implies the topological one, for the topology of pointwise convergence on Ω, and that implies the abstract one.

**3.1, table.** Counts from row C49 (35,020 pinned sets of the fitting set):

| Condition | What it uses | What it captures |
| --- | --- | --- |
| S1 | v_2(a) | 11,215; powers of 2, even perfect numbers |
| S2 | adds the odd exponents of a | 25,496 |
| S3 | v_2(a), and v_2(a + b) for b ∈ F₀ | 13,722; the constructions of C14, C40, C59, C69 |
| S4 | sums and differences inside E, from F₀ | 60; Fibonacci and Lucas numbers |
| S5 | v_2(a), odd exponents of a with deg(p) | 28,678; random k-subsets with k fixed (C67) |
| S6 | iterates S1–S5, and fixes primes | 33,104 |
| S7 | adds the sums of a with all of E | 34,561 |
| S8 | adds deg(p) and membership in E for those sums | 34,988 |

**3.1, examples.** Both are recorded in drafts/2026-12-14-pinning.md (Results, fitting set) and agree with results/pinning.json, so no placeholder is needed. The keys below are worked out by hand from the definitions.

- *S6 fails, S7 succeeds: E = {3, 5, 11}.* F₀ is empty, and each of 3, 5, 11 is an odd prime that divides two elements of D. So all three have the same key K₆, no rule applies, and S6 fails. For S7, the sums with E are 6, 8, 14 for 3; 8, 10, 16 for 5; and 14, 16, 22 for 11. Their values of v_2 are {1, 3, 1}, {3, 1, 4} and {1, 4, 1}, so the three keys differ, and one step marks all of E.
- *S7 fails, S8 succeeds: E = {2, 3, 5}.* F₀ = {2}. The marked sums are 3 + 2 = 5 and 5 + 2 = 7, both odd primes, and the sums with E are 5, 6, 8 for 3 and 7, 8, 10 for 5, with the same data h_M. So 3 and 5 have the same key K₇, R2 and R3 permit nothing, and S7 fails. S8 also records membership in E: 5 ∈ E but 7 ∉ E. So the keys differ, and E passes.

**5.2, three properties.** For finite nonempty E: *separating* (each element of E has its own colour); *determining* (H_E is the product of the symmetric groups on the classes of primes); *orbit-exact* (the classes are the orbits). Separating ⇒ determining, by C64 (2) and Lemma 5. Determining ⇒ orbit-exact, immediately. Neither converse holds: {3, 5} is determining but not separating, and {21, 55} is orbit-exact but not determining. For pinned E the three agree (C58).

## 6. Sources for Section 6

| Part | Source | Content |
| --- | --- | --- |
| 6.1 The question at each level | L592 (sentences 1, 3, 6), L594, 2.6 | Which closed subgroups occur; partial addition tables against arbitrary structures; at which level |
| 6.2 Necessary conditions | Lemmas 2, 3, 4 (L61–73), L75, Proposition L85–90 | G_E is closed; fixes 2 if E is nonempty; splits as H_E × Sym(P ∖ P(E)); H_E is an extension of ∏ Sym(C) by ρ(H_E); a G_E without a copy of Sym(ℕ) needs an infinite E |
| 6.3 What is realised | Statements of C18, C36, C32, C40, C41, C69; L990, L992 | Table: abstract (C18, C36, C32); permutation (C40, C41, C69); topological (C40, C69); strong form: none |
| 6.4 Prescribed partitions | L592 (last three sentences), L590 (last two), step 1 at L956, L990 (last sentence), L1008 (last sentence) | The test case: every partition of P ∖ {2}. *Proved constraints*: those of 6.2. *Artifact of the construction*: step 1 needs primes that divide no earlier element of D, and a prescribed class may contain one that does. No partition of P ∖ {2} is shown to be impossible |
| 6.5 Extensions | L87, L96, L629 (kernel and quotient), L681 and L685–691 ({21, 55}, {17, 29, 48}) | Which extensions of ∏ Sym(C) by a permutation group on E occur. Known: trivial kernel (C18, C32, C36), trivial quotient (pinned sets), both nontrivial (two computed examples). Splitting checked in two examples only |
| 6.6 A direction | L617 (units add symmetry); the definitions L29–35 | Text below |

> *Direction, not a result.* The definition of G_E can be tried in a ring of integers O_K: take the nonzero elements under multiplication, with the addition triples on a set E, and a convention for sums equal to 0. Units then add symmetry, and where elements do not factor uniquely, prime ideals take the place of primes. With full addition the group is the automorphism group of the ring O_K, which is Gal(K/ℚ) when K/ℚ is Galois. None of the results above is claimed in this setting.

## 7. claims.md: "where in the note"

Only place names change. Dependencies, draft paths and "Research question N" stay.

| Rows | New place |
| --- | --- |
| C1 | 2.1 |
| C2, C3, C4, C5, C7 | 2.2; C3 and C4 also 6.2 |
| C45 | 2.3; 6.2, 6.5 |
| C8, C9 | 2.5 |
| C48, C57, C51 | 3.1; proofs of C51 and C57 in C |
| C49 | 3.1 (table); B |
| C11, C12, C30, C29, C31 | 3.2; proofs in C |
| C13, C23 | 3.2; C13 also A |
| C10, C19, C21, C26 | 3.3 |
| C70 | 3.3; D |
| C59 | 3.4 |
| C18, C36 | 4.1; 6.3; proof of C36 in C |
| C32 | 4.2; 6.3; proof in C |
| C40, C41, C42 | 4.3; proofs of C40 and C42 in C; C40, C41 also 6.3 |
| C69 | 4.4; 6.3; proof in C |
| C14 | C |
| C46, C58, C64 | 5.2; C46 also 5.5 |
| C43, C16 | A; 5.2; C43 also B |
| C54, C56, C76 | 5.3; proofs in C |
| C67, C68 | 5.4; proofs in C |
| C60, C61, C62, C63, C65, C66 | 5.5; proofs of C62 and C66 in C |
| C50 | 5.5; 7.3; B |
| C44, C52, C53, C75, C77 | B; 5.5 where cited |
| C24, C55 | 7.3; C55 also B |
| C25 | 7.2 |
| C28 | 7.1 |
| C47, C78 | B; C78 also 3.1 |
| C71, C72, C73, C74 | D |
| C27 | "removed from the note 2026-12-30"; the row stays |

Unchanged: C6, C15, C17, C20, C22, C33, C34, C35, C37, C38, C39. They name a lemma, a claim, Q1, or an Appendix A subsection that keeps its name.

## 8. Noticed, not to be fixed

1. L603 (Q4) writes S_E ∩ Aut, but L35 already defines S_E as a set of automorphisms, so the intersection changes nothing.
2. L348: the heading of the Bases theorem ("never become rigid") says more than its statement, which is about divisibility. The rest needs L352.
3. Row C47 mentions a second kind of counterexample, {143, 1867, 2555, 2671}, that has no row and no test. The note will not cite it.
4. Comments in tests/test_claims.py name "Q5", "Part B" and "Appendix C". I would update those comments, and no code, in the last commit.

## 9. Execution, after approval

1. Work on a branch `clean-note`, not on master.
2. Commits, each ending with "(integration)" and each updating the ledger rows it affects: D; A; B; Section 2; Section 3 with its proofs moved to C; Section 4 likewise; Section 5 likewise; Section 6; Section 7 with the deletions and C27; Section 1; converter and comments. Until the last sections are done, unmoved text stays under its old heading, so nothing is missing at any commit.
3. After each commit, a script compares every block marked *unchanged* with 0a99c5f and lists all differences, and checks that every claim ID cited before is still cited (except C27) and that the ledger changed only where allowed.
4. At the end: the fast tests, split into parts that run at the same time; the PDF.
5. The claim-reviewer agent has only Read, Grep and Glob, so it gets the old note, the old ledger and the diff as files. It checks the five points of the brief. Report in reviews/2026-12-30-clean.md; I fix what it finds and ask it to re-read the fixes.
6. Final message: word counts before and after, deletions, what was flagged and not fixed, the verdict.
