# Proposed note text: the Proposition (C45) seen from the motivation (2026-12-14)

Status: integrated into the note on 2026-12-14 (items 1–3, all three), in the same session as the C43–C47 integration, at the user's request. The Summary sentence was tightened on integration: "so rigidity needs E to be pinned, and for pinned E the profiles decide it". No new claims: everything below follows from Lemma 4, Lemma 5, the Proposition (sets that are not pinned, C45) and the proofs of the two "every finite group occurs" theorems (C18, C36). The trivial-kernel remark (item 2, last sentence) is checked against the wording of those proofs in the note (see the checks under item 2), but no reviewer has read it.

## 1. Summary, third paragraph

Current:

> Three structural points come out. The automorphism version is strictly more rigid than additive uniqueness: odd primes and Fibonacci numbers fail as uniqueness sets, yet both give a trivial G\_E. The map E ↦ G\_E is not monotone. And rigidity and decidability come apart: multiplication plus the order on primes is rigid, yet its theory is decidable (Maurin 1997).

Proposed:

> Four structural points come out. The automorphism version is strictly more rigid than additive uniqueness: odd primes and Fibonacci numbers fail as uniqueness sets, yet both give a trivial G\_E. The map E ↦ G\_E is not monotone. For every E, G\_E is built from two kinds of freedom: free swaps of primes that E cannot tell apart, which form a product of symmetric groups, and symmetries that move E itself. Every group that is not such a product comes from the second kind, so rigidity needs E to be pinned, and for pinned E the profiles decide it. And rigidity and decidability come apart: multiplication plus the order on primes is rigid, yet its theory is decidable (Maurin 1997).

Why: the Summary does not mention the Proposition, which is now the note's general structure statement. The added sentences rest on:

- Lemma 5: pinned E gives a product of symmetric groups.
- The Proposition, parts (1) and (4): the kernel is ∏ Sym(C), and a set that is not pinned is never rigid.
- Lemma 5 again, for pinned E: G\_E is trivial exactly when profiles separate the primes and at most one prime is free.

## 2. Implications, after "Physics: diagonal breaking"

Proposed new paragraph:

> **Physics: the two patterns together** *(precise correspondence).* Degeneracy and diagonal breaking are the two halves of the Proposition (sets that are not pinned). Degeneracy is the kernel: the product of Sym(C) over the profile classes, the symmetries that fix E. Diagonal breaking is the quotient: the permutation group that H\_E induces on E. In {5, 6, 7} the kernel is trivial, so all the symmetry is of the second kind. In {21, 55} both occur: the kernel Sym{3, 7} × Sym{5, 11} is extended by the swap of 21 and 55, giving the dihedral group of order 8. The constructions behind "every finite group occurs" use only the second kind: there a symmetry is determined by how it permutes E, so the kernel is trivial.

Checks:

- {21, 55}: H\_E is D₄, of order 8. Its image on E is Z/2. The profile classes are {3, 7} and {5, 11}, so the kernel has order 4 = 2! · 2!. This is C43, `test_C43_non_pinned_examples`.
- {5, 6, 7}: H\_E is Z/2, with image Z/2 and no nontrivial profile class (C43).
- Trivial kernel in the constructions:
  - Step 1 of the first Theorem says "This formula also shows that π determines φ".
  - The second proof says "This h determines φ", where h = π(1) is read off from the action on E.
  - In both, ρ is injective.

## 3. Optional: Open question 8

Current: "The hardest step is pinning: ruling out symmetries that move E itself."

Proposed: "The hardest step is pinning: ruling out symmetries that move E itself. By the Proposition (sets that are not pinned), this is the only step that is not bookkeeping: once E is pinned, Lemma 5 decides rigidity from the profiles."

## Not proposed

- Nothing on decidability. These results do not bear on Th(ℕ, ·, R\_E).
- No change to the Motivation section. Its two-thresholds framing stands, and the Summary sentence carries the update.
