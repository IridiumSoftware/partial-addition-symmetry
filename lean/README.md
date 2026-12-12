# Lean formalisation of Lemmas 1–5

Machine-checked versions of the setup and Lemmas 1–5 of the note, against Mathlib
(pinned in `lakefile.lean` and `lake-manifest.json`; Lean `v4.30.0-rc2`).

Build: `lake exe cache get` once (downloads compiled Mathlib), then `lake build`.
No `sorry`; every theorem uses only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

| Note | Ledger | Lean |
| --- | --- | --- |
| Aut(ℕ⁺, ·) ≅ Sym(P) | C1 | `permEquiv` (`Primes.lean`) |
| Lemma 1 (characterization); G_∅ = Sym(P) | C2 | `mem_G_iff`, `G_empty` (`Basic.lean`) |
| Lemma 2 (G_E closed in Sym(P)) | C3 | `isClosed_G` (`Closed.lean`) |
| Lemma 3 (2 is always pinned) | C4 | `fix_two` (`Basic.lean`) |
| Lemma 4 (G_E ≅ H_E × Sym(P ∖ P(E))) | C5 | `splitFree` (`Structure.lean`) |
| Lemma 5 (pinned sets give Young subgroups) | C7 | `pinned_iff` (`Structure.lean`) |

Encoding choices:

- Automorphisms are `MulAut ℕ` (multiplicative bijections of ℕ). Each fixes 0, so this is
  Aut(ℕ⁺, ·) with 0 adjoined; E ⊆ ℕ⁺ is a `Set ℕ` with the hypothesis `0 ∉ E` where needed
  (Lemmas 3–5).
- `G E` is defined as the automorphisms preserving the relation R_E (both directions), as in the note.
- Sym(P) has the topology of pointwise convergence for permutation groups: induced by
  σ ↦ (σ, σ⁻¹) into (P → P) × (P → P), P discrete. Lemma 2 is stated for the image of G_E
  under `permEquiv`.
- Lemma 5's "product of Sym(C) over profile classes" is stated as: σ lies in G_E iff it
  preserves every prime's valuation profile on D.
