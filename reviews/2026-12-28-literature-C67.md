# Literature review for C67 (T1, weak form) (2026-12-28)

Scope: the sources for step 4 of drafts/2026-12-28-T1-weak.md, the sharpness of the method, and prior art. Written before any edit to the note. Read by the integration session itself, from downloaded PDFs (text extraction; the two key statements also checked by eye on the rendered page), unless marked otherwise.

**Verdict.**

- **Step 4 is supported by the primary source.** Hardy and Ramanujan (1917), Lemma B, is the inequality the draft needs: all integers, all ν ≥ 0, all x ≥ 2, absolute constants. The constants are not given numerically. It gives C67 with an unspecified absolute constant.
- **The explicit constant is supported by Durkan's PDF.** Theorem 1.2 reads as the draft quotes it. Its proof is short; it was read line by line here, and its finite computations were redone. It is an unrefereed preprint, and it quotes Rosser and Schoenfeld (1962), which was not read.
- **Prior art:** no result like C67 was found in a limited search. That is not a novelty verdict.

## What was read, and how

| Source | Status |
| --- | --- |
| Hardy, Ramanujan 1917 | Read: §§1–3.2 and the start of §4, in a retyped copy of *Collected Papers of Srinivasa Ramanujan*, Paper 35 (ramanujan.sirinudi.org, ram35.pdf; page numbers 326 ff. are those of that volume). Not compared with a scan of the journal |
| Durkan, arXiv:2310.14760v2 (8 Jun 2026) | PDF read: §§1–3, the proof of Theorem 1.1, the bibliography. §§4 ff. not read |
| Ford, arXiv:2101.03440v3 | PDF read: introduction and bibliography |
| Robbins 1955 | Read: statement and first part of the proof, in a retyped copy (heuklyd.github.io). Not compared with a scan |
| Babai, Erdős, Selkow 1980 | Read: pp. 628–631, in a scan (old.renyi.hu/~p_erdos/1980-35.pdf) |
| Conlon, Gowers, arXiv:1603.01734v2 | Read: abstract and p. 1 |
| Tao, Teräväinen, arXiv:2512.01739v2 | Read: the introduction around Theorem 1.7, not the proof |
| Andreevski, arXiv:2610.28328v1 | Read: abstract and introduction |
| Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., Ch. II.6 | **Not read.** No accessible copy found; the author's survey "Ramanujan and Probabilistic Number Theory" could not be downloaded (his server did not answer). No theorem number is recorded, because none was seen |
| Sathe 1953; Selberg 1954 | **Not read.** Known here through Ford and Durkan |
| Rosser, Schoenfeld 1962 | **Not read** (Project Euclid refused the download). Its three estimates are quoted through Durkan |
| Babai, Kučera 1979 | **Not read.** Known through Babai–Erdős–Selkow p. 629 and a web-search summary of the abstract |
| Fiz Pontiveros 2013 | **Not read.** Known through Conlon–Gowers p. 1 |

## 1. Sources for step 4

### (a) Hardy and Ramanujan 1917

f(n) is "the number of different prime factors" (§1.2), that is ω(n). ϖ_ν(x) is "the number of numbers, not exceeding x, for which f(n) = ν" (§3.1). Verbatim (§3.1, p. 334 of the *Collected Papers*):

> Lemma B. There are absolute constants D and L such that
>
> (3.11)  ϖ_{ν+1}(x) < (Lx / log x) · (log log x + D)^ν / ν!
>
> for ν = 0, 1, 2, …, x ≥ 2.

- **Which lemma.** Lemma A (§2.2, (2.21)) is the same bound for π_ν(x), which counts only the squarefree ("quadratfrei") numbers. The draft needs all integers, so the lemma to cite is **B**, not A.
- **Range and uniformity.** Every x ≥ 2 and every ν ≥ 0, with the constants absolute. So it is uniform in ν. This removes the assumption that finding M1 of the review of the draft pointed out.
- **Constants.** Not explicit. The proof works for every D > B + H + J (3.12), where B and H are the constants in Σ_{p ≤ x} 1/p < log log x + B and Σ_{p ≤ x} (log p)/p < H log x, and J is a convergent sum (3.13).
- **Proof.** Read, §3.1: induction on ν, from the table of numbers p^a · p₁^{a₁} ⋯ p_ν^{a_ν}. No gap seen.
- **Match with the draft.** With m = ν + 1, A_m = ϖ_m(N) < L · (N/log N) · (log log N + D)^{m−1}/(m − 1)!, the draft's input with 1.95 and 4.096 replaced by L and D. The right side grows with D as long as log log N + D > 0, so D can be increased until log log 2 + D ≥ 1, as the Poisson lemma needs. Steps 1–5 then give P(E fails S5) ≤ C · k²/√(log log N) for all N ≥ 3 and 2 ≤ k ≤ N, with C absolute. No "N ≥ N₀" is needed.

### (b) Durkan's preprint

Verbatim (p. 2; A_k(x) := #{n ≤ x : ω(n) = k}, p. 1):

> Theorem 1.2. For every real x ≥ 2 and every integer k ≥ 1, A_k(x) ≤ 1.95 (x / log x) (log log x + 4.096)^{k−1} / (k − 1)!.  (1.2)

This is what the draft quotes. The proof (Lemma 3.1, Proposition 3.2, Lemmas 3.3 and 3.4, pp. 5–7) makes the argument of Lemma B explicit. Checked:

- **Lemma 3.1** (recurrence ν A_{ν+1}(x) ≤ Σ_{p^{a+1} ≤ x} A_ν(x/p^a)): correct. Deleting any of the ν smaller exact prime powers gives an admissible pair, and different pairs are different deletions.
- **Proposition 3.2** (induction): correct. It needs x/p^a ≥ 2, which follows from p^{a+1} ≤ x, and log log y + B > 0 for y ≥ 2, true for B = 4.096.
- **Lemma 3.3** (the sum is at most (log log x + 4.096)/log x): correct. The paper writes "1.174 + 2.922 < 4.096"; in fact 1.174 + 2.922 = 4.096. This does no harm: 0.867 − log 2 + 1 = 1.17386 and J ≤ 2.921916 are strictly smaller.
- **Lemma 3.4** (A₁(x) ≤ 1.95 x/log x): correct. The tail at e^10 recomputes to 0.1094 < 0.11, and the maximum over 2 ≤ x ≤ e^10 to A₁(32) = 18, 18 · log 32/32 = 1.949476.
- **Lemma 2.1** quotes Rosser and Schoenfeld for Σ (log p)/p < log x, π(x) < 1.25506 x/log x, and Σ 1/p ≤ log log x + 0.26150 + 1/(2 log² x) for x ≥ 286. Not checked at the source. The first two, and Σ 1/p ≤ log log x + 0.867, hold for 2 ≤ x ≤ 10⁶ by computation, which is a consistency check, not a proof.

The recomputation was a scratch script and is not committed.

**Publication.** None found: zbMATH lists only the arXiv version (query au:Durkan ti:Ramanujan, one hit, 2026-12-28), and the arXiv page has no journal reference. A Crossref query returned nothing, which decides nothing. Bibliography: 15 entries, including Hardy–Ramanujan [7], Rosser–Schoenfeld [12], Sathe [13] and Selberg [14].

**Ford** (p. 1, (1.1)) attributes the inequality to Hardy and Ramanujan 1917 with "C₁, C₂ … certain absolute constants" and says that its "chief importance … lies in the uniformity in k". This agrees with Lemma B. With Lemma B read, C67 no longer needs Ford.

### (c) Tenenbaum

Not read; see the table. Nothing in C67 needs it.

### (d) Robbins 1955

Verbatim: "for n = 1, 2, … (1) n! = √(2π) n^{n+1/2} e^{−n} · e^{r_n} where r_n satisfies the double inequality (2) 1/(12n + 1) < r_n < 1/(12n)." Since r_n > 0, n! ≥ √(2πn)(n/e)^n for n ≥ 1, as the Poisson lemma uses it. Robbins calls the weaker 0 < r_n the version of "the usual textbook proofs".

## 2. Sharpness of the method

The question: the order of P(ω(a) = ω(b)) = Σ_m P(ω = m)² for independent uniform a, b ≤ N.

- **No source was found that states this for independent a, b.**
- **Nearest result.** Tao and Teräväinen, Theorem 1.7: for x in a set X of logarithmic density 1 and n uniform in [1, x], P(ω(n) = ω(n + 1)) = (1 + O(log₂^{−c} x))/(2√(π log₂ x)), log₂ x = log log x. It is about consecutive integers, and only for x ∈ X. They say of consecutive values that they "would almost be expected heuristically to behave independently".
- Andreevski's introduction says that results of Erdős, Sathe and Selberg can be read as local limit theorems for ω. From such a theorem the order 1/√(log log N) for independent a, b should follow, but none of those papers was read.

**For the note:** it says nothing about sharpness, since there is no result to cite for the quantity in question.

## 3. Prior art

- **Babai, Erdős, Selkow 1980** (SIAM J. Comput. 9(3), 628–635). Abstract: "A straightforward linear time canonical labeling algorithm is shown to apply to almost all graphs". Theorem 1.2 (p. 629): the probability that a random graph on n vertices belongs to the class the algorithm labels "is greater than 1 − ⁷√(1/n) (for sufficiently large n)" (a seventh root, checked by eye on the scanned page). The algorithm orders vertices by degree, then by adjacency to the r highest. The words "colour refinement" do not appear in the pages read. That their result makes the stable colouring discrete on almost all graphs is how later papers put it (search summary).
- **Babai, Kučera 1979.** Through Babai–Erdős–Selkow p. 629: "Babai and Kucera [1] prove that the standard vertex classification algorithm gives a canonical labeling in O(n²) time with c^{−n} probability of rejection."
- **Relation to C67: an analogue**, neither a special case nor a consequence. Both say that a simple invariant separates the points of a random finite structure with probability → 1. In a random graph the edges are independent; here the structure on E is fixed by the arithmetic of its elements, only E is random, and the invariant is the number of odd prime factors. The rates are far apart: a power of n (or exponential) there, 1/√(log log N) here.
- **Freiman homomorphisms of random sets.** Conlon and Gowers, abstract: for a random subset A of Z_N of density C N^{−2/3}(log N)^{1/3}, with high probability every Freiman homomorphism defined on A extends to the whole of Z_N; "best possible up to the constant factor". This sharpens Fiz Pontiveros. It is a rigidity statement for random sets of residues, but a different one: maps that respect additive quadruples, no multiplicative structure, dense sets rather than k-subsets of slowly growing size. Related in theme only.
- **Not found:** any result on automorphisms of random sets of integers under multiplication with partial addition, or on refinement for such sets. Searched 2026-12-28: five web searches, and zbMATH for "random subset" "automorphism group" integers (no hits), "colour refinement" "random" (8 hits, all about graphs or proceedings volumes) and "random sets of integers" (18 hits, titles only: Sidon sets, Ramsey properties and similar). MathSciNet was not searched.

**Related work section of the note.** It covers additive uniqueness, and cites nothing on random graphs. One short paragraph naming Babai–Erdős–Selkow, and Babai–Kučera through it, is enough. Conlon–Gowers can stay out, as it is related in theme only.

## 4. Consequence for the tier

Condition 1(a) of the task holds for the bound with an absolute constant, and 1(b) for the explicit constant. No split is needed. If the integrated text passes review, C67 can go to PROOF, with a status that names what is unchecked: Durkan is an unrefereed preprint and rests on Rosser and Schoenfeld, not read (this touches only the numerical constant); the 1917 paper and Robbins were read in retyped copies; the human read is pending.
