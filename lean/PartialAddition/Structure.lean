/-
Lemmas 4 and 5 of the note: free primes split off, and pinned sets give Young subgroups.
-/
import PartialAddition.Basic
import PartialAddition.Primes

namespace PartialAddition

/-- `D = E ∪ (E + E)`. -/
def D (E : Set ℕ) : Set ℕ := E ∪ {c | ∃ a ∈ E, ∃ b ∈ E, a + b = c}

lemma D_ne_zero {E : Set ℕ} (h0 : (0 : ℕ) ∉ E) {d : ℕ} (hd : d ∈ D E) : d ≠ 0 := by
  rcases hd with hd | ⟨a, ha, b, _, rfl⟩
  · exact fun h => h0 (h ▸ hd)
  · have : a ≠ 0 := fun h => h0 (h ▸ ha)
    omega

/-- An automorphism fixes `d ≠ 0` iff its permutation preserves every valuation of `d`. -/
lemma ofPerm_fix_iff (σ : Equiv.Perm Nat.Primes) {d : ℕ} (hd : d ≠ 0) :
    ofPerm σ d = d ↔ ∀ p : Nat.Primes, d.factorization (σ p) = d.factorization p := by
  constructor
  · intro h p
    have := factorization_ofPerm σ hd p
    rwa [h] at this
  · intro h
    have hφd : ofPerm σ d ≠ 0 := fwd_ne_zero σ hd
    refine Nat.eq_of_factorization_eq hφd hd (fun q => ?_)
    by_cases hq : q.Prime
    · obtain ⟨p, hp⟩ : ∃ p : Nat.Primes, σ p = ⟨q, hq⟩ := ⟨σ⁻¹ ⟨q, hq⟩, by simp⟩
      have hq' : q = (σ p : ℕ) := by rw [hp]
      rw [hq', factorization_ofPerm σ hd p, h p]
    · simp [Nat.factorization_eq_zero_of_not_prime _ hq]

/-- An automorphism fixing `D` pointwise lies in `G_E` (the converse half of Lemma 5). -/
lemma mem_G_of_fix_D {E : Set ℕ} {φ : MulAut ℕ} (h : ∀ d ∈ D E, φ d = d) : φ ∈ G E := by
  have hE : ∀ a ∈ E, φ a = a := fun a ha => h a (Or.inl ha)
  rw [mem_G_iff]
  refine ⟨?_, ?_⟩
  · ext x
    constructor
    · rintro ⟨a, ha, rfl⟩; rwa [hE a ha]
    · intro hx; exact ⟨x, hx, hE x hx⟩
  · intro a ha b hb
    rw [h (a + b) (Or.inr ⟨a, ha, b, hb, rfl⟩), hE a ha, hE b hb]

/-- `E` is pinned if every element of `G_E` fixes `E` pointwise. -/
def Pinned (E : Set ℕ) : Prop := ∀ φ ∈ G E, ∀ a ∈ E, φ a = a

/-- The valuation profile of a prime: its exponent in each element of `D`. -/
def profile (E : Set ℕ) (p : Nat.Primes) : D E → ℕ := fun d => (d : ℕ).factorization p

/-- **Lemma 5 (pinned sets give Young subgroups).** If `E` is pinned (and `0 ∉ E`), a
permutation σ of the primes lies in `G_E` exactly when it preserves every profile; that is,
`G_E` is the product of `Sym(C)` over the classes `C` of primes with equal profiles. -/
theorem pinned_iff {E : Set ℕ} (h0 : (0 : ℕ) ∉ E) (hpin : Pinned E) (σ : Equiv.Perm Nat.Primes) :
    σ ∈ (G E).map permEquiv.toMonoidHom ↔ ∀ p, profile E (σ p) = profile E p := by
  have hmap : σ ∈ (G E).map permEquiv.toMonoidHom ↔ ofPerm σ ∈ G E := by
    constructor
    · rintro ⟨φ, hφ, rfl⟩
      have : ofPerm (permEquiv φ) = φ := ofPerm_toPerm φ
      simpa [this] using hφ
    · intro h; exact ⟨ofPerm σ, h, toPerm_ofPerm σ⟩
  rw [hmap]
  constructor
  · intro hG p
    funext ⟨d, hd⟩
    have hfixE := hpin _ hG
    have hfix : ofPerm σ d = d := by
      rcases hd with hd | ⟨a, ha, b, hb, rfl⟩
      · exact hfixE d hd
      · rw [((mem_G_iff E _).1 hG).2 a ha b hb, hfixE a ha, hfixE b hb]
    exact (ofPerm_fix_iff σ (D_ne_zero h0 hd)).1 hfix p
  · intro hprof
    apply mem_G_of_fix_D
    intro d hd
    exact (ofPerm_fix_iff σ (D_ne_zero h0 hd)).2 (fun p => congrFun (hprof p) ⟨d, hd⟩)

/-! ### Lemma 4 -/

lemma ofPerm_mul (σ τ : Equiv.Perm Nat.Primes) : ofPerm (σ * τ) = ofPerm σ * ofPerm τ :=
  permEquiv.symm.map_mul σ τ

lemma toPerm_injective : Function.Injective toPerm := permEquiv.injective

lemma toPerm_inv_apply (φ : MulAut ℕ) (p : Nat.Primes) : toPerm φ⁻¹ (toPerm φ p) = p := by
  rw [← Equiv.Perm.mul_apply, ← map_mul, inv_mul_cancel, map_one, Equiv.Perm.one_apply]

/-- `P(E)`: the primes dividing some element of `D`. -/
def PE (E : Set ℕ) : Set Nat.Primes := {p | ∃ d ∈ D E, (p : ℕ) ∣ d}

lemma G_maps_D {E : Set ℕ} {φ : MulAut ℕ} (hφ : φ ∈ G E) {d : ℕ} (hd : d ∈ D E) : φ d ∈ D E := by
  obtain ⟨himg, hadd⟩ := (mem_G_iff E φ).1 hφ
  have fwd : ∀ x ∈ E, φ x ∈ E := fun x hx => himg ▸ ⟨x, hx, rfl⟩
  rcases hd with hd | ⟨a, ha, b, hb, rfl⟩
  · exact Or.inl (fwd d hd)
  · exact Or.inr ⟨φ a, fwd a ha, φ b, fwd b hb, (hadd a ha b hb).symm⟩

lemma G_maps_PE {E : Set ℕ} {φ : MulAut ℕ} (hφ : φ ∈ G E) {p : Nat.Primes} (hp : p ∈ PE E) :
    toPerm φ p ∈ PE E := by
  obtain ⟨d, hd, c, rfl⟩ := hp
  exact ⟨φ (p * c), G_maps_D hφ hd, ⟨φ c, by rw [map_mul, toPerm_apply]⟩⟩

lemma G_PE_iff {E : Set ℕ} {φ : MulAut ℕ} (hφ : φ ∈ G E) (p : Nat.Primes) :
    toPerm φ p ∈ PE E ↔ p ∈ PE E := by
  constructor
  · intro h
    have := G_maps_PE (inv_mem hφ) h
    rwa [toPerm_inv_apply] at this
  · exact G_maps_PE hφ

/-- A permutation fixing `P(E)` pointwise gives an element of `G_E`. -/
lemma mem_G_of_fix_PE {E : Set ℕ} (h0 : (0 : ℕ) ∉ E) {σ : Equiv.Perm Nat.Primes}
    (hσ : ∀ p ∈ PE E, σ p = p) : ofPerm σ ∈ G E := by
  apply mem_G_of_fix_D
  intro d hd
  rw [ofPerm_fix_iff σ (D_ne_zero h0 hd)]
  intro p
  by_cases hp : p ∈ PE E
  · rw [hσ p hp]
  · have hσp : σ p ∉ PE E := by
      intro h
      have h' : σ p = p := σ.injective (hσ _ h)
      exact hp (h' ▸ h)
    rw [Nat.factorization_eq_zero_of_not_dvd (fun h => hσp ⟨d, hd, h⟩),
      Nat.factorization_eq_zero_of_not_dvd (fun h => hp ⟨d, hd, h⟩)]

/-- The automorphisms fixing every prime outside `P(E)`. -/
def Fix (E : Set ℕ) : Subgroup (MulAut ℕ) where
  carrier := {φ | ∀ p, p ∉ PE E → toPerm φ p = p}
  one_mem' := fun p _ => by simp
  mul_mem' := fun {φ ψ} hφ hψ p hp => by
    simp only [Set.mem_setOf_eq, map_mul, Equiv.Perm.mul_apply] at *
    rw [hψ p hp, hφ p hp]
  inv_mem' := fun {φ} hφ p hp => by
    simp only [Set.mem_setOf_eq, map_inv] at *
    rw [Equiv.Perm.inv_eq_iff_eq]; exact (hφ p hp).symm

/-- `H_E`: the part of `G_E` fixing every prime outside `P(E)`. -/
def H (E : Set ℕ) : Subgroup (MulAut ℕ) := G E ⊓ Fix E

open Classical in
/-- Restriction of `φ ∈ G_E` to the primes in reach. -/
noncomputable def resReach (E : Set ℕ) : G E →* Equiv.Perm {p : Nat.Primes // p ∈ PE E} where
  toFun φ := (toPerm φ.1).subtypePerm (fun p => G_PE_iff φ.2 p)
  map_one' := by ext; rfl
  map_mul' _ _ := by ext; rfl

open Classical in
/-- Restriction of `φ ∈ G_E` to the free primes. -/
noncomputable def resFree (E : Set ℕ) : G E →* Equiv.Perm {p : Nat.Primes // p ∉ PE E} where
  toFun φ := (toPerm φ.1).subtypePerm (fun p => not_congr (G_PE_iff φ.2 p))
  map_one' := by ext; rfl
  map_mul' _ _ := by ext; rfl

open Classical in
lemma decompose {E : Set ℕ} (φ : G E) :
    toPerm φ.1 = Equiv.Perm.ofSubtype (resReach E φ) * Equiv.Perm.ofSubtype (resFree E φ) := by
  ext p
  simp only [Equiv.Perm.mul_apply]
  by_cases hp : p ∈ PE E
  · rw [Equiv.Perm.ofSubtype_apply_of_not_mem (p := fun q => q ∉ PE E) _ (not_not.2 hp),
      Equiv.Perm.ofSubtype_apply_of_mem (p := fun q => q ∈ PE E) _ hp]
    rfl
  · have hq : toPerm φ.1 p ∉ PE E := fun h => hp ((G_PE_iff φ.2 p).1 h)
    rw [Equiv.Perm.ofSubtype_apply_of_mem (p := fun q => q ∉ PE E) _ hp]
    rw [Equiv.Perm.ofSubtype_apply_of_not_mem (p := fun q => q ∈ PE E) _ (by exact hq)]
    rfl

open Classical in
/-- **Lemma 4 (free primes split off).** `G_E ≅ H_E × Sym(P ∖ P(E))`. -/
noncomputable def splitFree {E : Set ℕ} (h0 : (0 : ℕ) ∉ E) :
    G E ≃* H E × Equiv.Perm {p : Nat.Primes // p ∉ PE E} := by
  have freeG : ∀ τ : Equiv.Perm {p : Nat.Primes // p ∉ PE E},
      ofPerm (Equiv.Perm.ofSubtype τ) ∈ G E := fun τ =>
    mem_G_of_fix_PE h0 (fun p hp =>
      Equiv.Perm.ofSubtype_apply_of_not_mem (p := fun q => q ∉ PE E) τ (not_not.2 hp))
  have reachH : ∀ φ : G E, ofPerm (Equiv.Perm.ofSubtype (resReach E φ)) ∈ H E := by
    intro φ
    refine ⟨?_, ?_⟩
    · have e : ofPerm (Equiv.Perm.ofSubtype (resReach E φ)) =
          φ.1 * (ofPerm (Equiv.Perm.ofSubtype (resFree E φ)))⁻¹ := by
        apply toPerm_injective
        rw [map_mul, map_inv, toPerm_ofPerm, toPerm_ofPerm, decompose φ, mul_inv_cancel_right]
      rw [e]
      exact (G E).mul_mem φ.2 ((G E).inv_mem (freeG _))
    · intro p hp
      rw [toPerm_ofPerm]
      exact Equiv.Perm.ofSubtype_apply_of_not_mem (p := fun q => q ∈ PE E) _ hp
  exact
  { toFun := fun φ => (⟨_, reachH φ⟩, resFree E φ)
    invFun := fun x => ⟨x.1.1 * ofPerm (Equiv.Perm.ofSubtype x.2), mul_mem x.1.2.1 (freeG _)⟩
    left_inv := fun φ => by
      apply Subtype.ext
      apply toPerm_injective
      simp only [map_mul, toPerm_ofPerm]
      exact (decompose φ).symm
    right_inv := fun x => by
      obtain ⟨⟨h, hG, hF⟩, τ⟩ := x
      have hφ : h * ofPerm (Equiv.Perm.ofSubtype τ) ∈ G E := mul_mem hG (freeG τ)
      refine Prod.ext (Subtype.ext ?_) ?_
      · apply toPerm_injective
        rw [toPerm_ofPerm]
        ext p
        by_cases hp : p ∈ PE E
        · rw [Equiv.Perm.ofSubtype_apply_of_mem (p := fun q => q ∈ PE E) _ hp]
          show toPerm (h * ofPerm (Equiv.Perm.ofSubtype τ)) p = toPerm h p
          rw [map_mul, toPerm_ofPerm, Equiv.Perm.mul_apply,
            Equiv.Perm.ofSubtype_apply_of_not_mem (p := fun q => q ∉ PE E) _ (not_not.2 hp)]
        · rw [Equiv.Perm.ofSubtype_apply_of_not_mem (p := fun q => q ∈ PE E) _ hp, hF p hp]
      · ext ⟨p, hp⟩
        show toPerm (h * ofPerm (Equiv.Perm.ofSubtype τ)) p = τ ⟨p, hp⟩
        rw [map_mul, toPerm_ofPerm, Equiv.Perm.mul_apply,
          Equiv.Perm.ofSubtype_apply_of_mem (p := fun q => q ∉ PE E) _ hp]
        exact congrArg Subtype.val (hF _ (τ ⟨p, hp⟩).2) |> fun e => by
          exact Nat.Primes.coe_nat_injective e
    map_mul' := fun φ ψ => by
      refine Prod.ext (Subtype.ext ?_) ?_
      · show ofPerm (Equiv.Perm.ofSubtype (resReach E (φ * ψ))) =
          ofPerm (Equiv.Perm.ofSubtype (resReach E φ)) * ofPerm (Equiv.Perm.ofSubtype (resReach E ψ))
        rw [map_mul, map_mul, ofPerm_mul]
      · exact map_mul (resFree E) φ ψ }

end PartialAddition
