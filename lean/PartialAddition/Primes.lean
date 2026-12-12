/-
Aut(ℕ, ·) ≅ Sym(P): the setup paragraph of the note.

Every permutation σ of the primes extends to a multiplicative bijection `ofPerm σ` of ℕ,
acting on exponent vectors; every automorphism arises this way (`permEquiv`).
-/
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.Algebra.Group.Subgroup.Basic

namespace PartialAddition

open Finsupp

/-- σ extended to ℕ by the identity off the primes. -/
def ext (σ : Equiv.Perm Nat.Primes) : Equiv.Perm ℕ := Equiv.Perm.ofSubtype (p := Nat.Prime) σ

lemma ext_of_prime (σ : Equiv.Perm Nat.Primes) {p : ℕ} (hp : p.Prime) :
    ext σ p = (σ ⟨p, hp⟩ : ℕ) :=
  Equiv.Perm.ofSubtype_apply_of_mem (p := Nat.Prime) σ hp

lemma ext_of_not_prime (σ : Equiv.Perm Nat.Primes) {p : ℕ} (hp : ¬ p.Prime) : ext σ p = p :=
  Equiv.Perm.ofSubtype_apply_of_not_mem (p := Nat.Prime) σ hp

lemma ext_prime_iff (σ : Equiv.Perm Nat.Primes) (q : ℕ) : (ext σ q).Prime ↔ q.Prime := by
  by_cases hq : q.Prime
  · simp only [hq, iff_true, ext_of_prime σ hq]; exact (σ ⟨q, hq⟩).2
  · simp [ext_of_not_prime σ hq, hq]

lemma ext_symm (σ : Equiv.Perm Nat.Primes) : (ext σ).symm = ext σ⁻¹ := by
  show (ext σ)⁻¹ = ext σ⁻¹
  exact (map_inv (Equiv.Perm.ofSubtype (p := Nat.Prime)) σ).symm

lemma ext_mul (σ τ : Equiv.Perm Nat.Primes) : ext (σ * τ) = ext σ * ext τ :=
  map_mul (Equiv.Perm.ofSubtype (p := Nat.Prime)) σ τ

lemma ext_one : ext 1 = 1 := map_one (Equiv.Perm.ofSubtype (p := Nat.Prime))

/-- σ acting on exponent vectors. -/
def mapF (σ : Equiv.Perm Nat.Primes) (f : ℕ →₀ ℕ) : ℕ →₀ ℕ := equivMapDomain (ext σ) f

lemma mapF_apply (σ : Equiv.Perm Nat.Primes) (f : ℕ →₀ ℕ) (q : ℕ) :
    mapF σ f q = f (ext σ⁻¹ q) := by
  simp [mapF, equivMapDomain_apply, ext_symm]

lemma mapF_apply_ext (σ : Equiv.Perm Nat.Primes) (f : ℕ →₀ ℕ) (p : ℕ) :
    mapF σ f (ext σ p) = f p := by
  simp [mapF, equivMapDomain_apply]

lemma mapF_add (σ : Equiv.Perm Nat.Primes) (f g : ℕ →₀ ℕ) :
    mapF σ (f + g) = mapF σ f + mapF σ g := by
  ext q; simp [mapF_apply]

lemma mapF_mapF (σ τ : Equiv.Perm Nat.Primes) (f : ℕ →₀ ℕ) :
    mapF σ (mapF τ f) = mapF (σ * τ) f := by
  ext q; simp [mapF_apply, mul_inv_rev, ext_mul]

lemma mapF_one (f : ℕ →₀ ℕ) : mapF 1 f = f := by
  ext q; simp [mapF_apply, ext_one]

lemma support_mapF_prime (σ : Equiv.Perm Nat.Primes) (n : ℕ) :
    ∀ q ∈ (mapF σ n.factorization).support, q.Prime := by
  intro q hq
  rw [Finsupp.mem_support_iff, mapF_apply] at hq
  have hp : (ext σ⁻¹ q).Prime := Nat.prime_of_mem_primeFactors (Finsupp.mem_support_iff.2 hq)
  rwa [ext_prime_iff] at hp

/-- The multiplicative map attached to σ. -/
def fwd (σ : Equiv.Perm Nat.Primes) (n : ℕ) : ℕ :=
  if n = 0 then 0 else (mapF σ n.factorization).prod (· ^ ·)

lemma fwd_zero (σ : Equiv.Perm Nat.Primes) : fwd σ 0 = 0 := by simp [fwd]

lemma fwd_ne_zero (σ : Equiv.Perm Nat.Primes) {n : ℕ} (hn : n ≠ 0) : fwd σ n ≠ 0 := by
  simp only [fwd, hn, if_false, Finsupp.prod]
  rw [Finset.prod_ne_zero_iff]
  intro q hq
  exact pow_ne_zero _ (support_mapF_prime σ n q hq).ne_zero

lemma factorization_fwd (σ : Equiv.Perm Nat.Primes) {n : ℕ} (hn : n ≠ 0) :
    (fwd σ n).factorization = mapF σ n.factorization := by
  simp only [fwd, hn, if_false]
  exact Nat.prod_pow_factorization_eq_self (support_mapF_prime σ n)

lemma fwd_eq_iff (σ : Equiv.Perm Nat.Primes) {n m : ℕ} (hn : n ≠ 0) (hm : m ≠ 0) :
    fwd σ n = m ↔ mapF σ n.factorization = m.factorization := by
  constructor
  · rintro rfl; exact (factorization_fwd σ hn).symm
  · intro h
    exact Nat.eq_of_factorization_eq (fwd_ne_zero σ hn) hm
      (fun p => by rw [factorization_fwd σ hn, h])

lemma fwd_mul (σ : Equiv.Perm Nat.Primes) (m n : ℕ) : fwd σ (m * n) = fwd σ m * fwd σ n := by
  rcases eq_or_ne m 0 with rfl | hm; · simp [fwd_zero]
  rcases eq_or_ne n 0 with rfl | hn; · simp [fwd_zero]
  rw [fwd_eq_iff σ (mul_ne_zero hm hn) (mul_ne_zero (fwd_ne_zero σ hm) (fwd_ne_zero σ hn)),
    Nat.factorization_mul hm hn, Nat.factorization_mul (fwd_ne_zero σ hm) (fwd_ne_zero σ hn),
    factorization_fwd σ hm, factorization_fwd σ hn, mapF_add]

lemma fwd_fwd (σ τ : Equiv.Perm Nat.Primes) (n : ℕ) : fwd σ (fwd τ n) = fwd (σ * τ) n := by
  rcases eq_or_ne n 0 with rfl | hn; · simp [fwd_zero]
  rw [fwd_eq_iff σ (fwd_ne_zero τ hn) (fwd_ne_zero _ hn), factorization_fwd τ hn,
    factorization_fwd _ hn, mapF_mapF]

lemma fwd_one (n : ℕ) : fwd 1 n = n := by
  rcases eq_or_ne n 0 with rfl | hn; · simp [fwd_zero]
  rw [fwd_eq_iff 1 hn hn, mapF_one]

/-- **The automorphism φ_σ** attached to a permutation σ of the primes. -/
def ofPerm (σ : Equiv.Perm Nat.Primes) : MulAut ℕ where
  toFun := fwd σ
  invFun := fwd σ⁻¹
  left_inv n := by simp [fwd_fwd, fwd_one]
  right_inv n := by simp [fwd_fwd, fwd_one]
  map_mul' := fwd_mul σ

@[simp] lemma ofPerm_apply (σ : Equiv.Perm Nat.Primes) (n : ℕ) : ofPerm σ n = fwd σ n := rfl

lemma factorization_ofPerm (σ : Equiv.Perm Nat.Primes) {n : ℕ} (hn : n ≠ 0) (p : Nat.Primes) :
    (ofPerm σ n).factorization (σ p) = n.factorization p := by
  have h := mapF_apply_ext σ n.factorization p
  rw [ext_of_prime σ p.2] at h
  rw [ofPerm_apply, factorization_fwd σ hn]
  exact h

lemma ofPerm_prime (σ : Equiv.Perm Nat.Primes) (p : Nat.Primes) : ofPerm σ p = σ p := by
  rw [ofPerm_apply, fwd_eq_iff σ p.2.ne_zero (σ p).2.ne_zero, Nat.Prime.factorization p.2,
    Nat.Prime.factorization (σ p).2, mapF, equivMapDomain_single, ext_of_prime σ p.2]
  rfl

/-- An automorphism maps primes to primes. -/
lemma prime_map (φ : MulAut ℕ) {p : ℕ} : (φ p).Prime ↔ p.Prime := by
  rw [Nat.prime_iff, Nat.prime_iff, MulEquiv.prime_iff]

/-- The permutation of the primes induced by an automorphism. -/
def toPerm : MulAut ℕ →* Equiv.Perm Nat.Primes where
  toFun φ :=
    { toFun := fun p => ⟨φ p, (prime_map φ).2 p.2⟩
      invFun := fun p => ⟨φ⁻¹ p, (prime_map φ⁻¹).2 p.2⟩
      left_inv := fun p => Nat.Primes.coe_nat_injective (by simp)
      right_inv := fun p => Nat.Primes.coe_nat_injective (by simp) }
  map_one' := by ext p; exact Nat.Primes.coe_nat_injective rfl
  map_mul' _ _ := by ext p; rfl

@[simp] lemma toPerm_apply (φ : MulAut ℕ) (p : Nat.Primes) : (toPerm φ p : ℕ) = φ p := rfl

lemma toPerm_ofPerm (σ : Equiv.Perm Nat.Primes) : toPerm (ofPerm σ) = σ := by
  ext p
  exact
    (Nat.Primes.coe_nat_injective (by rw [toPerm_apply, ofPerm_prime]) : toPerm (ofPerm σ) p = σ p)

/-- Two automorphisms that agree on the primes are equal. -/
lemma mulAut_ext_primes {φ ψ : MulAut ℕ} (h : ∀ p : ℕ, p.Prime → φ p = ψ p) : φ = ψ := by
  ext n
  induction n using Nat.recOnMul with
  | zero => rw [map_zero, map_zero]
  | one => rw [map_one, map_one]
  | prime p hp => exact h p hp
  | mul a b ha hb => rw [map_mul, map_mul, ha, hb]

lemma ofPerm_toPerm (φ : MulAut ℕ) : ofPerm (toPerm φ) = φ := by
  apply mulAut_ext_primes
  intro p hp
  have := ofPerm_prime (toPerm φ) ⟨p, hp⟩
  rw [this, toPerm_apply]

/-- **Aut(ℕ, ·) ≅ Sym(P).** -/
def permEquiv : MulAut ℕ ≃* Equiv.Perm Nat.Primes where
  toFun := toPerm
  invFun := ofPerm
  left_inv := ofPerm_toPerm
  right_inv := toPerm_ofPerm
  map_mul' := toPerm.map_mul

end PartialAddition
