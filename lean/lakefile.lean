import Lake
open Lake DSL

/-! Lean formalisation of Lemmas 1–5 and claim C82 of the note (partial addition
and multiplicative symmetry). Build: `lake exe cache get` (first time), then `lake build`. -/

package partial_addition where
  leanOptions := #[⟨`autoImplicit, false⟩, ⟨`relaxedAutoImplicit, false⟩]

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "5d69f04e6539d5394e336e3c5c2b51a1603feebe"

@[default_target]
lean_lib PartialAddition where
