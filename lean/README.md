# Lean formalisation of Lemmas 1–5 and C82

Machine-checked versions of the setup, Lemmas 1–5 and the counting theorems of Section 3.2
(claim C82) of the note, against Mathlib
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
| Lemma R (counting classes), (1), (2), (3) | C82 | `nu_le`, `nu_map`, `nu_eq_of_sym`, `nu_eq_of_not_sym`, `nu_eq_iff` (`Residues.lean`) |
| Lemma I (primes that do not go down) | C82 | `fixes_of_le` (`Residues.lean`) |
| Theorem (sets that meet every class are rigid) | C82 | `S_eq_one`, `G_eq_bot_of_superset` (`Residues.lean`) |
| Theorem (large primes) | C82 | `fixes_large_primes`, `S_finite` (`Residues.lean`) |
| Example (no prime q ≥ 5 can be left out) | C82 | `example_meets`, `example_swap` (`Residues.lean`) |

Not formalised: the clause "no converse" of C82 (rigid sets can miss classes), which rests on C86.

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
- "E meets every class mod m" (`MeetsEveryClass`) says that for every c ∈ ℕ some a ∈ E has a ≡ c mod m.
- ν_m(E) (`nu`) is the cardinality of the family {N_m(a) : a ∈ E} in ℕ∞, so it needs no proof that the
  family is finite. R_m(E) and R′_m(E) are sets in `ZMod m`.
- S_E is a set of automorphisms, so S_E = {id} reads `S E = {1}`, and "G_F is trivial" reads `G F = ⊥`.
