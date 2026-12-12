/-
Lemma 2 of the note: G_E is a closed subgroup of Sym(P).

Sym(P) carries the topology of pointwise convergence for permutation groups: the topology
induced by σ ↦ (σ, σ⁻¹) into (P → P) × (P → P), with P discrete.
-/
import PartialAddition.Structure
import Mathlib.Topology.Order
import Mathlib.Topology.Constructions.SumProd
import Mathlib.Topology.Separation.Hausdorff

namespace PartialAddition

instance : TopologicalSpace Nat.Primes := ⊥
instance : DiscreteTopology Nat.Primes := ⟨rfl⟩

/-- The topology of pointwise convergence on Sym(P). -/
instance permTopology : TopologicalSpace (Equiv.Perm Nat.Primes) :=
  TopologicalSpace.induced
    (fun σ => ((σ : Nat.Primes → Nat.Primes), ((σ⁻¹ : Equiv.Perm Nat.Primes) : Nat.Primes → Nat.Primes)))
    inferInstance

lemma continuous_emb : Continuous fun σ : Equiv.Perm Nat.Primes =>
    ((σ : Nat.Primes → Nat.Primes), ((σ⁻¹ : Equiv.Perm Nat.Primes) : Nat.Primes → Nat.Primes)) :=
  continuous_induced_dom

lemma continuous_eval (p : Nat.Primes) : Continuous fun σ : Equiv.Perm Nat.Primes => σ p :=
  (continuous_apply p).comp (continuous_fst.comp continuous_emb)

lemma continuous_eval_inv (p : Nat.Primes) :
    Continuous fun σ : Equiv.Perm Nat.Primes => σ⁻¹ p :=
  (continuous_apply p).comp (continuous_snd.comp continuous_emb)

/-- Combining two continuous maps into the discrete space ℕ by any binary operation. -/
lemma continuous_binop {X : Type*} [TopologicalSpace X] (op : ℕ → ℕ → ℕ) {f g : X → ℕ}
    (hf : Continuous f) (hg : Continuous g) : Continuous fun x => op (f x) (g x) :=
  (continuous_of_discreteTopology (f := fun y : ℕ × ℕ => op y.1 y.2)).comp (hf.prodMk hg)

lemma continuous_prod_pow {X : Type*} [TopologicalSpace X] (s : Finset ℕ) (k : ℕ → ℕ)
    {f : ℕ → X → ℕ} (hf : ∀ q, Continuous (f q)) :
    Continuous fun x => ∏ q ∈ s, f q x ^ k q := by
  induction s using Finset.induction_on with
  | empty => simp only [Finset.prod_empty]; exact continuous_const
  | insert q s hq ih =>
    simp only [Finset.prod_insert hq]
    exact continuous_binop (fun a b => a ^ k q * b) (hf q) ih

lemma continuous_ext_apply (q : ℕ) : Continuous fun σ : Equiv.Perm Nat.Primes => ext σ q := by
  by_cases hq : q.Prime
  · simp only [ext_of_prime _ hq]
    exact continuous_of_discreteTopology.comp (continuous_eval ⟨q, hq⟩)
  · simp only [ext_of_not_prime _ hq]
    exact continuous_const

lemma continuous_ext_inv_apply (q : ℕ) :
    Continuous fun σ : Equiv.Perm Nat.Primes => ext σ⁻¹ q := by
  by_cases hq : q.Prime
  · simp only [ext_of_prime _ hq]
    exact continuous_of_discreteTopology.comp (continuous_eval_inv ⟨q, hq⟩)
  · simp only [ext_of_not_prime _ hq]
    exact continuous_const

/-- φ_σ(n) depends only on σ at the primes dividing n. -/
lemma ofPerm_eq_prod (σ : Equiv.Perm Nat.Primes) {n : ℕ} (hn : n ≠ 0) :
    ofPerm σ n = ∏ p ∈ n.primeFactors, ext σ p ^ n.factorization p := by
  conv_lhs => rw [← Nat.prod_factorization_pow_eq_self hn]
  rw [Finsupp.prod, Nat.support_factorization, map_prod]
  refine Finset.prod_congr rfl (fun p hp => ?_)
  have hpp : p.Prime := Nat.prime_of_mem_primeFactors hp
  rw [map_pow, ext_of_prime σ hpp]
  exact congrArg (· ^ _) (ofPerm_prime σ ⟨p, hpp⟩)

lemma continuous_ofPerm_apply (n : ℕ) :
    Continuous fun σ : Equiv.Perm Nat.Primes => ofPerm σ n := by
  rcases eq_or_ne n 0 with rfl | hn
  · simp only [map_zero]; exact continuous_const
  simp only [ofPerm_eq_prod _ hn]
  exact continuous_prod_pow _ _ continuous_ext_apply

lemma continuous_ofPerm_inv_apply (n : ℕ) :
    Continuous fun σ : Equiv.Perm Nat.Primes => ofPerm σ⁻¹ n := by
  rcases eq_or_ne n 0 with rfl | hn
  · simp only [map_zero]; exact continuous_const
  simp only [ofPerm_eq_prod _ hn]
  exact continuous_prod_pow _ _ continuous_ext_inv_apply

lemma mem_map_iff (E : Set ℕ) (σ : Equiv.Perm Nat.Primes) :
    σ ∈ (G E).map permEquiv.toMonoidHom ↔ ofPerm σ ∈ G E := by
  constructor
  · rintro ⟨φ, hφ, rfl⟩
    have : ofPerm (permEquiv φ) = φ := ofPerm_toPerm φ
    simpa [this] using hφ
  · intro h; exact ⟨ofPerm σ, h, toPerm_ofPerm σ⟩

lemma ofPerm_inv (σ : Equiv.Perm Nat.Primes) : ofPerm σ⁻¹ = (ofPerm σ)⁻¹ :=
  permEquiv.symm.map_inv σ

/-- **Lemma 2.** `G_E` is a closed subgroup of `Sym(P)`. -/
theorem isClosed_G (E : Set ℕ) : IsClosed ((G E).map permEquiv.toMonoidHom : Set (Equiv.Perm Nat.Primes)) := by
  have hset : ((G E).map permEquiv.toMonoidHom : Set (Equiv.Perm Nat.Primes)) =
      (⋂ a ∈ E, {σ | ofPerm σ a ∈ E}) ∩ (⋂ a ∈ E, {σ | ofPerm σ⁻¹ a ∈ E}) ∩
        (⋂ a ∈ E, ⋂ b ∈ E, {σ | ofPerm σ (a + b) = ofPerm σ a + ofPerm σ b}) := by
    ext σ
    simp only [SetLike.mem_coe, mem_map_iff, mem_G_iff, Set.mem_inter_iff, Set.mem_iInter,
      Set.mem_setOf_eq, S]
    constructor
    · rintro ⟨himg, hadd⟩
      refine ⟨⟨fun a ha => himg ▸ ⟨a, ha, rfl⟩, fun a ha => ?_⟩, hadd⟩
      rw [← himg] at ha
      obtain ⟨b, hb, rfl⟩ := ha
      rw [ofPerm_inv, MulAut.inv_apply_self]; exact hb
    · rintro ⟨⟨hfwd, hbwd⟩, hadd⟩
      refine ⟨Set.Subset.antisymm ?_ (fun a ha => ⟨ofPerm σ⁻¹ a, hbwd a ha, ?_⟩), hadd⟩
      · rintro _ ⟨a, ha, rfl⟩; exact hfwd a ha
      · rw [ofPerm_inv, MulAut.apply_inv_self]
  rw [hset]
  refine ((isClosed_biInter fun a _ => ?_).inter (isClosed_biInter fun a _ => ?_)).inter
    (isClosed_biInter fun a _ => isClosed_biInter fun b _ => ?_)
  · exact (isClosed_discrete E).preimage (continuous_ofPerm_apply a)
  · exact (isClosed_discrete E).preimage (continuous_ofPerm_inv_apply a)
  · exact isClosed_eq (continuous_ofPerm_apply _)
      (continuous_binop (· + ·) (continuous_ofPerm_apply a) (continuous_ofPerm_apply b))

end PartialAddition
