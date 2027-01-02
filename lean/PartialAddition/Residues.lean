/-
Section 3.2 of the note, claim C82: counting residue classes.

Lemma R, Lemma I, the Theorem (sets that meet every class are rigid), the Theorem (large
primes), and the Example (no prime q ≥ 5 can be left out).
-/
import Mathlib.Data.Set.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.ChineseRemainder
import Mathlib.Tactic.IntervalCases
import PartialAddition.Basic
import PartialAddition.Primes
import PartialAddition.Structure

namespace PartialAddition

/-! ### Definitions -/

/-- `E` meets every residue class modulo `m`. -/
def MeetsEveryClass (E : Set ℕ) (m : ℕ) : Prop := ∀ c : ℕ, ∃ a ∈ E, a ≡ c [MOD m]

/-- `R_m(E)`: the residue classes mod `m` that `E` meets. -/
def classes (E : Set ℕ) (m : ℕ) : Set (ZMod m) := (fun a : ℕ => (a : ZMod m)) '' E

/-- `R′_m(E)`: the classes `c` in `R_m(E)` with `-c` in `R_m(E)`. -/
def symClasses (E : Set ℕ) (m : ℕ) : Set (ZMod m) := {c ∈ classes E m | -c ∈ classes E m}

/-- `N_m(a) = {b ∈ E : m ∣ a + b}`. -/
def N (E : Set ℕ) (m a : ℕ) : Set ℕ := {b ∈ E | m ∣ a + b}

/-- `ν_m(E)`: the number of different sets `N_m(a)`, `a ∈ E`. -/
noncomputable def nu (E : Set ℕ) (m : ℕ) : ℕ∞ := (N E m '' E).encard

lemma meetsEveryClass_iff (E : Set ℕ) (m : ℕ) [NeZero m] :
    MeetsEveryClass E m ↔ classes E m = Set.univ := by
  constructor
  · intro h
    refine Set.eq_univ_of_forall fun c => ?_
    obtain ⟨a, ha, hac⟩ := h c.val
    exact ⟨a, ha, by simpa using (ZMod.natCast_eq_natCast_iff _ _ _).2 hac⟩
  · intro h c
    obtain ⟨a, ha, hac⟩ : (c : ZMod m) ∈ classes E m := h ▸ Set.mem_univ _
    exact ⟨a, ha, (ZMod.natCast_eq_natCast_iff _ _ _).1 hac⟩

/-! ### Lemma R -/

/-- **Lemma R (1).** `ν_m(E) ≤ φ(m)` for every `φ ∈ S_E`. -/
theorem nu_le {E : Set ℕ} {m : ℕ} (hm : m ≠ 0) {φ : MulAut ℕ} (hφ : φ ∈ S E) :
    nu E m ≤ (φ m : ℕ∞) := by
  have hφm : φ m ≠ 0 := fun h => hm (φ.injective (h.trans (map_zero φ).symm))
  haveI : NeZero (φ m) := ⟨hφm⟩
  -- `N_m(a)` depends only on the class of `φ a` mod `φ m`
  let g : ZMod (φ m) → Set ℕ := fun c => {b ∈ E | c + (φ b : ZMod (φ m)) = 0}
  have hsub : N E m '' E ⊆ g '' Set.univ := by
    rintro _ ⟨a, ha, rfl⟩
    refine ⟨(φ a : ZMod (φ m)), Set.mem_univ _, ?_⟩
    ext b
    simp only [g, N, Set.mem_setOf_eq]
    refine and_congr_right fun hb => ?_
    rw [← map_dvd_iff φ, hφ a ha b hb, ← Nat.cast_add, ZMod.natCast_eq_zero_iff]
  calc nu E m ≤ (g '' Set.univ).encard := Set.encard_le_encard hsub
    _ ≤ (Set.univ : Set (ZMod (φ m))).encard := Set.encard_image_le _ _
    _ = (φ m : ℕ∞) := by
      rw [Set.encard_univ, ENat.card_eq_coe_fintype_card, ZMod.card]

/-- **Lemma R (2).** `ν_(φ(m))(E) = ν_m(E)` for every `φ ∈ G_E`. -/
theorem nu_map {E : Set ℕ} (m : ℕ) {φ : MulAut ℕ} (hφ : φ ∈ G E) : nu E (φ m) = nu E m := by
  obtain ⟨himg, hadd⟩ := (mem_G_iff E φ).1 hφ
  have key : ∀ a ∈ E, N E (φ m) (φ a) = φ '' N E m a := by
    intro a ha
    ext x
    constructor
    · rintro ⟨hx, hdvd⟩
      rw [← himg] at hx
      obtain ⟨b, hb, rfl⟩ := hx
      rw [← hadd a ha b hb, map_dvd_iff] at hdvd
      exact ⟨b, ⟨hb, hdvd⟩, rfl⟩
    · rintro ⟨b, ⟨hb, hdvd⟩, rfl⟩
      refine ⟨himg ▸ ⟨b, hb, rfl⟩, ?_⟩
      rw [← hadd a ha b hb, map_dvd_iff]
      exact hdvd
  have hfam : N E (φ m) '' E = (fun s => φ '' s) '' (N E m '' E) := by
    conv_lhs => rw [← himg]
    rw [Set.image_image, Set.image_image]
    exact Set.image_congr fun a ha => by rw [himg]; exact key a ha
  rw [nu, hfam, (Set.image_injective.2 φ.injective).encard_image, nu]

/-- The set `N_m(a)` in terms of the class `c` of `a`. -/
def classN (E : Set ℕ) (m : ℕ) (c : ZMod m) : Set ℕ := {b ∈ E | (b : ZMod m) = -c}

lemma N_eq_classN (E : Set ℕ) (m a : ℕ) : N E m a = classN E m a := by
  ext b
  simp only [N, classN, Set.mem_setOf_eq]
  refine and_congr_right fun _ => ?_
  rw [← ZMod.natCast_eq_zero_iff, Nat.cast_add, add_comm, add_eq_zero_iff_eq_neg]

lemma family_eq (E : Set ℕ) (m : ℕ) : N E m '' E = classN E m '' classes E m := by
  rw [classes, Set.image_image]
  exact Set.image_congr fun a _ => N_eq_classN E m a

lemma classN_nonempty_iff (E : Set ℕ) (m : ℕ) (c : ZMod m) :
    (classN E m c).Nonempty ↔ -c ∈ classes E m :=
  ⟨fun ⟨b, hb, hbc⟩ => ⟨b, hb, hbc⟩, fun ⟨b, hb, hbc⟩ => ⟨b, hb, hbc⟩⟩

lemma encard_classN_symClasses (E : Set ℕ) (m : ℕ) :
    (classN E m '' symClasses E m).encard = (symClasses E m).encard := by
  refine Set.InjOn.encard_image ?_
  intro c hc d _ hcd
  obtain ⟨b, hb⟩ := (classN_nonempty_iff E m c).2 hc.2
  have hb' : b ∈ classN E m d := by
    have : classN E m c = classN E m d := hcd
    exact this ▸ hb
  exact neg_injective (hb.2.symm.trans hb'.2)

/-- **Lemma R (3), first case.** If `R′_m(E) = R_m(E)`, then `ν_m(E) = |R′_m(E)|`. -/
theorem nu_eq_of_sym {E : Set ℕ} {m : ℕ} (h : symClasses E m = classes E m) :
    nu E m = (symClasses E m).encard := by
  rw [nu, family_eq, ← h, encard_classN_symClasses]

/-- **Lemma R (3), second case.** Otherwise `ν_m(E) = |R′_m(E)| + 1`. -/
theorem nu_eq_of_not_sym {E : Set ℕ} {m : ℕ} (h : symClasses E m ≠ classes E m) :
    nu E m = (symClasses E m).encard + 1 := by
  have hsub : symClasses E m ⊆ classes E m := fun _ hc => hc.1
  obtain ⟨c₀, hc₀, hc₀'⟩ : ∃ c ∈ classes E m, c ∉ symClasses E m := by
    by_contra hcon
    push Not at hcon
    exact h (Set.Subset.antisymm hsub hcon)
  have hempty : ∀ c ∈ classes E m, c ∉ symClasses E m → classN E m c = ∅ := by
    intro c hc hc'
    rw [← Set.not_nonempty_iff_eq_empty, classN_nonempty_iff]
    exact fun hneg => hc' ⟨hc, hneg⟩
  have himg : classN E m '' classes E m = insert ∅ (classN E m '' symClasses E m) := by
    ext s
    constructor
    · rintro ⟨c, hc, rfl⟩
      by_cases hc' : c ∈ symClasses E m
      · exact Or.inr ⟨c, hc', rfl⟩
      · exact Or.inl (hempty c hc hc')
    · rintro (rfl | ⟨c, hc, rfl⟩)
      · exact ⟨c₀, hc₀, hempty c₀ hc₀ hc₀'⟩
      · exact ⟨c, hsub hc, rfl⟩
  have hnot : (∅ : Set ℕ) ∉ classN E m '' symClasses E m := by
    rintro ⟨c, hc, hce⟩
    exact ((classN_nonempty_iff E m c).2 hc.2).ne_empty hce
  rw [nu, family_eq, himg, Set.encard_insert_of_notMem hnot, encard_classN_symClasses]

/-- **Lemma R (3), last statement.** `ν_m(E) = m` if and only if `E` meets every class mod `m`. -/
theorem nu_eq_iff (E : Set ℕ) {m : ℕ} (hm : m ≠ 0) : nu E m = m ↔ MeetsEveryClass E m := by
  haveI : NeZero m := ⟨hm⟩
  have huniv : (Set.univ : Set (ZMod m)).encard = m := by
    rw [Set.encard_univ, ENat.card_eq_coe_fintype_card, ZMod.card]
  have hfin : ∀ s : Set (ZMod m), s.Finite := fun s => Set.toFinite s
  have hfull : ∀ s : Set (ZMod m), (m : ℕ∞) ≤ s.encard → s = Set.univ := by
    intro s hs
    exact (hfin s).eq_of_subset_of_encard_le (Set.subset_univ s) (huniv.le.trans hs)
  rw [meetsEveryClass_iff]
  constructor
  · intro h
    by_cases hsym : symClasses E m = classes E m
    · rw [nu_eq_of_sym hsym, hsym] at h
      exact hfull _ h.ge
    · rw [nu_eq_of_not_sym hsym] at h
      have hss : symClasses E m ⊂ classes E m :=
        lt_of_le_of_ne (fun _ hc => hc.1) hsym
      have hlt := (hfin (symClasses E m)).encard_lt_encard hss
      exact hfull _ (h ▸ Order.add_one_le_of_lt hlt)
  · intro h
    have hsym : symClasses E m = classes E m := by
      ext c; simp [symClasses, h]
    rw [nu_eq_of_sym hsym, hsym, h, huniv]

/-! ### Lemma I -/

/-- **Lemma I (primes that do not go down).** If `σ(p) ≥ p` for every prime `p > x`, then `σ`
fixes every prime `p > x`. -/
theorem fixes_of_le (σ : Equiv.Perm Nat.Primes) (x : ℕ)
    (h : ∀ p : Nat.Primes, x < p → (p : ℕ) ≤ σ p) (p : Nat.Primes) (hp : x < p) : σ p = p := by
  let s : Set Nat.Primes := {q | (q : ℕ) ≤ p}
  have hs : s.Finite := (Set.finite_Iic (p : ℕ)).preimage Nat.Primes.coe_nat_injective.injOn
  have hmaps : Set.MapsTo σ.symm s s := by
    intro q hq
    by_contra hcon
    have hlt : (p : ℕ) < σ.symm q := not_le.1 hcon
    have := h (σ.symm q) (hp.trans hlt)
    rw [Equiv.apply_symm_apply] at this
    exact absurd (this.trans hq) (not_le.2 hlt)
  obtain ⟨q, hq, hqp⟩ :=
    ((hs.injOn_iff_bijOn_of_mapsTo hmaps).1 σ.symm.injective.injOn).surjOn (le_refl (p : ℕ))
  have hle : (σ p : ℕ) ≤ p := by
    have : σ p = q := by rw [← hqp, Equiv.apply_symm_apply]
    exact this ▸ hq
  exact Nat.Primes.coe_nat_injective (le_antisymm hle (h p hp))

/-! ### The Theorems -/

/-- The bound from Lemma R: if `E` meets every class mod `p`, then `φ(p) ≥ p` on `S_E`. -/
lemma le_of_meets {E : Set ℕ} {m : ℕ} (hm : m ≠ 0) (hE : MeetsEveryClass E m) {φ : MulAut ℕ}
    (hφ : φ ∈ S E) : m ≤ φ m := by
  have := nu_le hm hφ
  rw [(nu_eq_iff E hm).2 hE] at this
  exact_mod_cast this

/-- **Theorem (large primes).** If `E` meets every class modulo every prime `p > x`, then every
`φ ∈ S_E` fixes every prime `p > x`. -/
theorem fixes_large_primes {E : Set ℕ} (x : ℕ)
    (hE : ∀ p : ℕ, p.Prime → x < p → MeetsEveryClass E p) {φ : MulAut ℕ} (hφ : φ ∈ S E)
    {p : ℕ} (hp : p.Prime) (hxp : x < p) : φ p = p := by
  have := fixes_of_le (toPerm φ) x
    (fun q hq => le_of_meets q.2.ne_zero (hE q q.2 hq) hφ) ⟨p, hp⟩ hxp
  exact congrArg Subtype.val this

/-- **Theorem (large primes), last statement.** Under the same hypothesis `S_E` is finite. -/
theorem S_finite {E : Set ℕ} (x : ℕ)
    (hE : ∀ p : ℕ, p.Prime → x < p → MeetsEveryClass E p) : (S E).Finite := by
  classical
  have hsmall : Finite {p : Nat.Primes // (p : ℕ) ≤ x} :=
    ((Set.finite_Iic x).preimage Nat.Primes.coe_nat_injective.injOn).to_subtype
  have hperm : Finite {σ : Equiv.Perm Nat.Primes // ∀ p : Nat.Primes, ¬ (p : ℕ) ≤ x → σ p = p} :=
    Finite.of_equiv _ (Equiv.Perm.subtypeEquivSubtypePerm fun p : Nat.Primes => (p : ℕ) ≤ x)
  refine Set.Finite.of_finite_image (f := toPerm) ?_ toPerm_injective.injOn
  refine Set.Finite.subset (Set.finite_coe_iff
    (s := {σ : Equiv.Perm Nat.Primes | ∀ p : Nat.Primes, ¬ (p : ℕ) ≤ x → σ p = p}).1 hperm) ?_
  rintro _ ⟨φ, hφ, rfl⟩ p hp
  exact Nat.Primes.coe_nat_injective (fixes_large_primes x hE hφ p.2 (not_le.1 hp))

/-- `S_E` gets smaller when `E` gets larger. -/
lemma S_anti {E F : Set ℕ} (h : E ⊆ F) : S F ⊆ S E :=
  fun _ hφ a ha b hb => hφ a (h ha) b (h hb)

/-- **Theorem (sets that meet every class are rigid).** If `E ⊆ ℕ⁺` meets every residue class
modulo every prime `p ≥ 5`, then `S_E = {id}`. -/
theorem S_eq_one {E : Set ℕ} (h0 : (0 : ℕ) ∉ E)
    (hE : ∀ p : ℕ, p.Prime → 5 ≤ p → MeetsEveryClass E p) : S E = {1} := by
  refine Set.Subset.antisymm (fun φ hφ => ?_) ?_
  · have hne : E.Nonempty := by
      obtain ⟨a, ha, _⟩ := hE 5 Nat.prime_five le_rfl 0
      exact ⟨a, ha⟩
    have h2 : φ 2 = 2 := fix_two hne h0 hφ
    have hup : ∀ p : Nat.Primes, 0 < (p : ℕ) → (p : ℕ) ≤ toPerm φ p := by
      rintro ⟨p, hp⟩ _
      show p ≤ φ p
      rcases Nat.lt_or_ge p 5 with hlt | hge
      · have hφp : (φ p).Prime := (prime_map φ).2 hp
        have hp2 := hp.two_le
        interval_cases p
        · exact h2.ge
        · have : φ 3 ≠ 2 := fun h => by
            have := φ.injective (h.trans h2.symm)
            omega
          have := hφp.two_le
          omega
        · exact absurd hp (by decide)
      · exact le_of_meets hp.ne_zero (hE p hp hge) hφ
    refine mulAut_ext_primes fun p hp => ?_
    exact congrArg Subtype.val (fixes_of_le (toPerm φ) 0 hup ⟨p, hp⟩ hp.pos)
  · rintro _ rfl a _ b _
    rfl

/-- **Theorem (sets that meet every class are rigid), last statement.** `G_F` is trivial for
every `F ⊇ E`. -/
theorem G_eq_bot_of_superset {E F : Set ℕ} (h0 : (0 : ℕ) ∉ E)
    (hE : ∀ p : ℕ, p.Prime → 5 ≤ p → MeetsEveryClass E p) (hF : E ⊆ F) : G F = ⊥ := by
  refine (Subgroup.eq_bot_iff_forall _).2 fun φ hφ => ?_
  have : φ ∈ S E := S_anti hF ((mem_G_iff F φ).1 hφ).2
  rw [S_eq_one h0 hE] at this
  exact this

/-! ### The Example: no prime `q ≥ 5` can be left out -/

/-- **Example, first half.** `{n : n ≡ 1 mod 3q}` meets every class modulo every prime other
than 3 and `q`. -/
theorem example_meets {q : ℕ} (hq : q.Prime) {p : ℕ} (hp : p.Prime) (hp3 : p ≠ 3) (hpq : p ≠ q) :
    MeetsEveryClass {n | n ≡ 1 [MOD 3 * q]} p := by
  intro c
  have hco : Nat.Coprime (3 * q) p :=
    Nat.Coprime.mul_left ((Nat.coprime_primes Nat.prime_three hp).2 hp3.symm)
      ((Nat.coprime_primes hq hp).2 hpq.symm)
  obtain ⟨n, h1, h2⟩ := Nat.chineseRemainder hco 1 c
  exact ⟨n, h1, h2⟩

/-- **Example, second half.** The transposition `(3 q)` lies in `G_E` for
`E = {n : n ≡ 1 mod 3q}`, and it is not the identity. -/
theorem example_swap {q : ℕ} (hq : q.Prime) (hq5 : 5 ≤ q) :
    ofPerm (Equiv.swap ⟨3, Nat.prime_three⟩ ⟨q, hq⟩) ∈ G {n | n ≡ 1 [MOD 3 * q]} ∧
      ofPerm (Equiv.swap ⟨3, Nat.prime_three⟩ ⟨q, hq⟩) ≠ 1 := by
  constructor
  · -- an odd prime dividing `3q` divides no element of `D`
    have hnot : ∀ r : ℕ, r.Prime → 3 ≤ r → r ∣ 3 * q →
        ∀ d ∈ D {n | n ≡ 1 [MOD 3 * q]}, d.factorization r = 0 := by
      intro r _ hr3 hrq d hd
      refine Nat.factorization_eq_zero_of_not_dvd fun hrd => ?_
      have h0 : d ≡ 0 [MOD r] := (Nat.modEq_zero_iff_dvd).2 hrd
      rcases hd with hd | ⟨a, ha, b, hb, rfl⟩
      · have h1 : d ≡ 1 [MOD r] := Nat.ModEq.of_dvd hrq hd
        have := (Nat.modEq_zero_iff_dvd).1 (h1.symm.trans h0)
        have := Nat.le_of_dvd one_pos this
        omega
      · have h2 : a + b ≡ 1 + 1 [MOD r] :=
          (Nat.ModEq.of_dvd hrq ha).add (Nat.ModEq.of_dvd hrq hb)
        have := (Nat.modEq_zero_iff_dvd).1 (h2.symm.trans h0)
        have := Nat.le_of_dvd two_pos this
        omega
    have h0 : (0 : ℕ) ∉ {n | n ≡ 1 [MOD 3 * q]} := by
      intro h
      have := Nat.le_of_dvd one_pos ((Nat.modEq_zero_iff_dvd).1 (Nat.ModEq.symm h))
      omega
    refine mem_G_of_fix_D fun d hd => (ofPerm_fix_iff _ (D_ne_zero h0 hd)).2 fun p => ?_
    have h3 := hnot 3 Nat.prime_three le_rfl (dvd_mul_right 3 q) d hd
    have hq0 := hnot q hq (by omega) (dvd_mul_left q 3) d hd
    by_cases hp3 : p = ⟨3, Nat.prime_three⟩
    · subst hp3; rw [Equiv.swap_apply_left]; exact hq0.trans h3.symm
    · by_cases hpq : p = ⟨q, hq⟩
      · subst hpq; rw [Equiv.swap_apply_right]; exact h3.trans hq0.symm
      · rw [Equiv.swap_apply_of_ne_of_ne hp3 hpq]
  · intro h
    have h3 := ofPerm_prime (Equiv.swap ⟨3, Nat.prime_three⟩ ⟨q, hq⟩) ⟨3, Nat.prime_three⟩
    rw [h, Equiv.swap_apply_left] at h3
    have : 3 = q := h3
    omega

end PartialAddition
