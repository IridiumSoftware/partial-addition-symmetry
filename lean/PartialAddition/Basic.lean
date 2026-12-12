/-
Lemmas 1 and 3 of the note, and the definitions.

Encoding. The note works in (ℕ⁺, ·). Here an automorphism is a multiplicative
bijection of ℕ, `MulAut ℕ = ℕ ≃* ℕ`; such a map fixes 0 (`map_zero`) and so restricts to
an automorphism of (ℕ⁺, ·), and every automorphism of (ℕ⁺, ·) extends this way.
A set E ⊆ ℕ⁺ is a `Set ℕ` together with the hypothesis `0 ∉ E` where it is needed.
-/
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Algebra.Group.Subgroup.Basic

namespace PartialAddition

/-- The partial addition table on `E`: the triples `(a, b, a + b)` with `a, b ∈ E`. -/
def R (E : Set ℕ) : Set (ℕ × ℕ × ℕ) := {t | t.1 ∈ E ∧ t.2.1 ∈ E ∧ t.2.2 = t.1 + t.2.1}

/-- An automorphism acting on triples, coordinatewise. -/
def act (φ : MulAut ℕ) (t : ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ := (φ t.1, φ t.2.1, φ t.2.2)

@[simp] lemma act_one (t : ℕ × ℕ × ℕ) : act 1 t = t := rfl

@[simp] lemma act_mul (φ ψ : MulAut ℕ) (t : ℕ × ℕ × ℕ) : act (φ * ψ) t = act φ (act ψ t) := rfl

@[simp] lemma act_inv_act (φ : MulAut ℕ) (t : ℕ × ℕ × ℕ) : act φ (act φ⁻¹ t) = t := by
  simp [act]

/-- `G E = Aut(ℕ, ·, R_E)`: the automorphisms of `(ℕ, ·)` that preserve the relation `R_E`. -/
def G (E : Set ℕ) : Subgroup (MulAut ℕ) where
  carrier := {φ | ∀ t, act φ t ∈ R E ↔ t ∈ R E}
  one_mem' := fun t => Iff.rfl
  mul_mem' := fun {φ ψ} hφ hψ t => by rw [act_mul, hφ, hψ]
  inv_mem' := fun {φ} hφ t => by
    have := hφ (act φ⁻¹ t)
    rw [act_inv_act] at this
    exact this.symm

/-- `S E`: the automorphisms additive on `E` (the functional equation alone). -/
def S (E : Set ℕ) : Set (MulAut ℕ) := {φ | ∀ a ∈ E, ∀ b ∈ E, φ (a + b) = φ a + φ b}

/-- **Lemma 1 (characterization).** `φ ∈ G_E` iff `φ(E) = E` and `φ` is additive on `E`. -/
theorem mem_G_iff (E : Set ℕ) (φ : MulAut ℕ) : φ ∈ G E ↔ φ '' E = E ∧ φ ∈ S E := by
  constructor
  · intro h
    have h' : ∀ t, act φ t ∈ R E ↔ t ∈ R E := h
    refine ⟨Set.Subset.antisymm ?_ ?_, ?_⟩
    · rintro _ ⟨a, ha, rfl⟩
      exact ((h' (a, a, a + a)).2 ⟨ha, ha, rfl⟩).1
    · intro a ha
      have key := (h' (φ⁻¹ a, φ⁻¹ a, φ⁻¹ (a + a))).1
      have hR : act φ (φ⁻¹ a, φ⁻¹ a, φ⁻¹ (a + a)) ∈ R E := by
        simp only [act, MulAut.apply_inv_self]
        exact ⟨ha, ha, rfl⟩
      exact ⟨φ⁻¹ a, (key hR).1, by simp⟩
    · intro a ha b hb
      exact ((h' (a, b, a + b)).2 ⟨ha, hb, rfl⟩).2.2
  · rintro ⟨himg, hadd⟩ ⟨a, b, c⟩
    have inj : Function.Injective φ := φ.injective
    have back : ∀ x, φ x ∈ E → x ∈ E := by
      intro x hx
      rw [← himg] at hx
      obtain ⟨y, hy, hyx⟩ := hx
      exact inj hyx ▸ hy
    constructor
    · rintro ⟨ha, hb, hc⟩
      simp only [act] at ha hb hc
      have ha' := back a ha
      have hb' := back b hb
      refine ⟨ha', hb', inj ?_⟩
      rw [hc, hadd a ha' b hb']
    · rintro ⟨ha, hb, hc⟩
      simp only at ha hb hc
      subst hc
      have fwd : ∀ x ∈ E, φ x ∈ E := fun x hx => himg ▸ ⟨x, hx, rfl⟩
      exact ⟨fwd a ha, fwd b hb, hadd a ha b hb⟩

/-- `G_∅` is everything. -/
theorem G_empty : G ∅ = ⊤ := by
  ext φ
  simp [mem_G_iff, S]

/-- **Lemma 3 (2 is always pinned).** If `E` is nonempty and `0 ∉ E`, every `φ ∈ S_E` fixes 2. -/
theorem fix_two {E : Set ℕ} (hne : E.Nonempty) (h0 : (0 : ℕ) ∉ E) {φ : MulAut ℕ}
    (hφ : φ ∈ S E) : φ 2 = 2 := by
  obtain ⟨a, ha⟩ := hne
  have ha0 : a ≠ 0 := fun h => h0 (h ▸ ha)
  have hφa : φ a ≠ 0 := by
    intro h
    exact ha0 (φ.injective (h.trans (map_zero φ).symm))
  have key : φ 2 * φ a = 2 * φ a := by
    rw [← map_mul, two_mul, hφ a ha a ha, two_mul]
  exact Nat.eq_of_mul_eq_mul_right (Nat.pos_of_ne_zero hφa) key

end PartialAddition
