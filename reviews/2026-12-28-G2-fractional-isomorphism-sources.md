# Source check: colour refinement and fractional isomorphism (2026-12-28)

Done by the working session, not by claim-reviewer. It closes the rest of finding G2 in reviews/2026-12-25-C65-C66-integration.md (the Hypothesis H part: reviews/2026-12-26-C66-hypothesis-H-source.md). Old reviews are unchanged.

**Result:** both statements in the note's Remark (fractional isomorphism) are right for graphs. The remark is not a claim and has no ledger row; no claim or tier changes.

## Read

- M. V. Ramana, E. R. Scheinerman, D. Ullman, *Fractional isomorphism of graphs*, Discrete Math. 132 (1994), 247–265: the abstract and Sections 2.1–2.3, with the proof of Theorem 2.2 (the user supplied the PDF).
- M. Grohe, K. Kersting, M. Mladenov, E. Selman, *Dimension Reduction via Colour Refinement*, arXiv:1307.5697v2: parts of the introduction and Section 2, and Section 4 with the proof of Theorem 4.1.
- Two later papers that state the same results, as a cross-check, not cited in the note: V. Arvind, J. Köbler, G. Rattan, O. Verbitsky, arXiv:1502.01255v3 (introduction, Lemma 15); M. Grohe, M. Otto, arXiv:1204.1990v3 (Theorem 4.3).

**Not read:** G. Tinhofer, Computing 36 (1986), 285–300. Only the bibliographic data were checked (MaRDI record). The note cites it through Ramana, Scheinerman and Ullman and says so in References.

## 1. The form for two graphs

Ramana, Scheinerman and Ullman, Theorem 2.2 (p. 253): for graphs G and H, these are equivalent: (1) G and H are fractionally isomorphic; (2) they have some common equitable partition; (3) they have a common coarsest equitable partition; (4) they have the same iterated degree sequences. Then: "Tinhofer [21] showed the equivalence of (1) and (3)." Their [21] is Tinhofer 1986.

"Fractionally isomorphic" means AS = SB for some doubly stochastic S, where A and B are the adjacency matrices (their "linear" fractional isomorphism). "Common" means with the same parameters: number of classes, class sizes, and numbers of neighbours between classes. Conditions (3) and (4) say that colour refinement does not distinguish G from H.

## 2. The form for two vertices of one graph

Statement: u and v share a stable colour iff some fractional automorphism X (doubly stochastic, XA = AX) has X_uv > 0.

It follows from Theorem 4.1 of Grohe et al., applied to the adjacency matrix A with X = Y:

- ⇒: let P be the stable partition. It is equitable, so by part (1) the matrix with entries 1/|C| inside each class C and 0 elsewhere is a fractional automorphism. It is positive at every pair inside a class.
- ⇐: let X be a fractional automorphism with X_uv > 0. By part (2) the strongly connected components of X form an equitable partition. For a doubly stochastic matrix these are also the connected components, so u and v lie in one class. Every equitable partition refines the stable one, because the stable partition is the coarsest, so u and v share a stable colour.

The direction ⇐ is also Lemma 15 of Arvind et al., credited there to Ramana, Scheinerman and Ullman: every fractional automorphism is block-diagonal with respect to the stable partition. Theorem 2.2 itself is about two graphs and does not state the form for two vertices, so the note cites Grohe et al. for it.

## Not checked

Whether either form carries over to the structure used in the note, with the addition triples. The note already says that this is not checked.
