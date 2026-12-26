# C57 (S6, S7, S8): the local closure pins E (discovery notes, 2026-12-25)

Status: discovery draft, reviewed (claim-reviewer, 2026-12-25; reviews/2026-12-25-proof-C57.md: sound, no error or gap; seven minor findings, handled as described there). Human read pending. It replaces, as the place to read the proof, the paragraphs *S6, the induction*, *S7 and S8* and *S8, draft and code* of drafts/2026-12-14-pinning.md. Integrated 2026-12-26: the definitions and the proof are in the note (First observations, Proposition (iterated conditions for pinned E)), reviewed there (reviews/2026-12-26-C57-integration.md), and C57 is PROOF.

## Definitions

E is a finite nonempty set of positive integers, D = E ∪ (E + E), and P is the set of all primes. For a permutation σ of P, φ_σ is the completely multiplicative bijection of ℕ⁺ that extends it. By Lemma 1, φ ∈ G_E iff φ(E) = E and φ(a + b) = φ(a) + φ(b) for all a, b ∈ E (a = b allowed). E is *pinned* if every φ ∈ G_E fixes every element of E. Square brackets [ … ] denote multisets.

**F₀** is the set of elements of E that are 1 or a power of 2. **deg(p)** is the number of d ∈ D with p ∣ d.

**States.** A state is a pair (M, F) with M ⊆ P finite and F ⊆ E. The primes in M and the elements in F are called *marked*, all others *unmarked*. The start is ({2}, F₀).

**Data of an integer n ≥ 1**, relative to M:

- for S6 and S7: δ_M(n) = ( [v_p(n) : p ∣ n, p ∉ M], (v_q(n))_{q ∈ M} );
- for S8: ε_M(n) = ( [(v_p(n), deg p) : p ∣ n, p ∉ M], (v_q(n))_{q ∈ M}, whether n ∈ E ).

**Keys of an unmarked a ∈ E**, relative to (M, F). Put g_M(a) = [(v_p(a), deg p) : p ∣ a, p ∉ M].

- S6: K₆(a) = ( δ_M(a), (δ_M(a + b))_{b ∈ F}, g_M(a) );
- S7: K₇(a) = ( δ_M(a), (δ_M(a + b))_{b ∈ F}, g_M(a), [δ_M(a + b) : b ∈ E] );
- S8: K₈(a) = ( δ_M(a), (ε_M(a + b))_{b ∈ F}, g_M(a), [ε_M(a + b) : b ∈ E] ).

In the last entry of K₇ and K₈, b runs over all of E, marked or not, and b = a is included: it contributes the data of 2a. In the second entry b is marked and a is not, so b ≠ a.

**Rules.** From the state (M, F):

- **R1** permits marking a ∈ E ∖ F if no other element of E ∖ F has the same key (K₆, K₇ or K₈, according to the condition).
- **R2** permits marking p ∉ M if there is a d, either in F or of the form a + b with a, b ∈ F (a = b allowed), such that p ∣ d and no other unmarked prime p′ ∣ d has v_p′(d) = v_p(d).
- **R3** permits marking a ∈ E ∖ F if (i) a = b + c with b, c ∈ F, or (ii) a + b = c with b, c ∈ F.

**Runs, closure, passing.** A *step* chooses one rule and marks one or more things that this rule permits from the current state. A *run* is a sequence of steps from the start. Only elements of E and primes dividing some element of D are ever marked, so a run in which every step marks something new is finite. A run is *complete* if in its last state no rule permits anything new. That last state is a *closure* of E. E *passes* if some complete run ends with F = E. By side claim A the closure does not depend on the run, so then every complete run ends with F = E. The main proof does not use this.

**Where the definitions come from.** All in drafts/2026-12-14-pinning.md.

| Item | Origin |
| --- | --- |
| F₀, deg, S6 with R1 (key K₆) and R2 | pre-registered |
| R3 | in the pre-registered text only as "all of the above, iterated"; as a rule, added after the first fitting pass (Addendum) |
| S7, S8 (K₇, K₈) | post hoc: added after fitting, before any held-out run (Addendum) |
| The start, and passing | pre-registered |
| Steps and runs in any order | this draft. They generalise the pre-registered loop ("Repeat until nothing changes"), with the same closure by side claim A |
| The words state and marked, the letters δ, ε, g, K | this draft (*marked* is from the old induction paragraph); notation only |

## Statement

**Claim C57.** Let E be a finite nonempty set of positive integers. If E passes S6, S7 or S8, then E is pinned.

This follows from a statement that also covers sets that do not pass:

**Invariant.** In every state (M, F) of every run of S6, S7 or S8, every φ = φ_σ ∈ G_E satisfies σ(q) = q for all q ∈ M and φ(a) = a for all a ∈ F.

If E passes, some run ends with F = E, and the invariant says that every φ ∈ G_E fixes E pointwise. So the claim follows from the invariant.

## Proof of the invariant

Fix φ = φ_σ ∈ G_E. For every prime p and every n ≥ 1,

(∗) v_σ(p)(φ(n)) = v_p(n).

The proof is by induction on the number of steps of the run.

**Start.** σ(2) = 2 by Lemma 3, which needs E ≠ ∅. Also φ(1) = 1 and φ(2^k) = σ(2)^k = 2^k, so φ fixes F₀ pointwise.

**Induction step.** Assume the invariant for (M, F), and let one rule be applied. We first collect what the assumption gives.

*(a) φ permutes the unmarked things.* σ is a bijection of P that fixes M pointwise, so it maps P ∖ M onto itself. φ is injective and φ(E) = E, so φ restricts to a bijection of E. It fixes F pointwise, so it maps E ∖ F onto itself.

*(b) φ preserves deg and membership in E.* φ(E) = E, and φ is additive on E, so φ(E + E) = φ(E) + φ(E) = E + E. Hence φ(D) = D, and φ restricts to a bijection of D. By (∗), p ∣ d iff σ(p) ∣ φ(d). So φ maps {d ∈ D : p ∣ d} bijectively onto {d ∈ D : σ(p) ∣ d}, and deg(σ(p)) = deg(p) for every prime p. For every n ≥ 1, n ∈ E iff φ(n) ∈ E, because φ is a bijection of ℕ⁺ with φ(E) = E.

*(c) φ preserves the data: δ_M(φ(n)) = δ_M(n), ε_M(φ(n)) = ε_M(n) and g_M(φ(n)) = g_M(n), for every n ≥ 1.* For q ∈ M, σ(q) = q, so v_q(φ(n)) = v_q(n) by (∗). By (a) and (∗), σ maps {p ∉ M : p ∣ n} bijectively onto {p ∉ M : p ∣ φ(n)}, with v_σ(p)(φ(n)) = v_p(n), and deg(σ(p)) = deg(p) by (b). So the multisets of the v_p, and those of the pairs (v_p, deg p), are the same for n and φ(n). Membership in E is (b).

In (c), n need not be fixed by φ, and it need not lie in E or D.

*R1 for S6.* Let a ∈ E ∖ F. Then φ(a) ∈ E ∖ F by (a), so φ(a) has a key. The three entries agree with those of a:

- δ_M(φ(a)) = δ_M(a) and g_M(φ(a)) = g_M(a), by (c).
- For b ∈ F, φ(b) = b, so φ(a) + b = φ(a) + φ(b) = φ(a + b), and δ_M(φ(a) + b) = δ_M(φ(a + b)) = δ_M(a + b) by (c).

So K₆(φ(a)) = K₆(a). If no other element of E ∖ F has the key of a, then φ(a) = a.

*R1 for S7 and S8.* The first three entries agree as before; for K₈, use ε_M in place of δ_M in the second entry, which (c) also allows. For the last entry, let b be any element of E, not necessarily marked. Now φ(b) may differ from b, but φ(a) + φ(b) = φ(a + b) still holds, so (c) gives

δ_M(φ(a) + φ(b)) = δ_M(a + b) and ε_M(φ(a) + φ(b)) = ε_M(a + b).

By (a), b ↦ φ(b) is a bijection of E, so the sums over all c ∈ E can be reindexed by c = φ(b):

[δ_M(φ(a) + c) : c ∈ E] = [δ_M(φ(a) + φ(b)) : b ∈ E] = [δ_M(a + b) : b ∈ E],

and the same with ε_M. The term b = a on the right corresponds to c = φ(a) on the left: the data of 2φ(a) = φ(2a) and of 2a agree. So K₇(φ(a)) = K₇(a) and K₈(φ(a)) = K₈(a), and again a unique key gives φ(a) = a. Only the multiset is preserved, not the function b ↦ δ_M(a + b); this is why the last entry must be a multiset.

*Several elements at once.* R1 may mark a set A of elements in one step, all with keys computed from the same (M, F). For each a ∈ A, the argument above uses the invariant for (M, F) only. It does not use that any other element of A is fixed. So φ fixes every a ∈ A, and the invariant holds for (M, F ∪ A). The same remark applies to R2 and R3 below.

*R2.* Let d ∈ F, or d = a + b with a, b ∈ F. Then φ(d) = d; in the second case because φ(a + b) = φ(a) + φ(b) = a + b. By (a) and (∗) with φ(d) = d, σ permutes the finite set {p ∉ M : p ∣ d}, and v_σ(p)(d) = v_p(d). If no other prime in this set has the exponent of p, then σ(p) = p.

*R3.* (i) If a = b + c with b, c ∈ F, then φ(a) = φ(b) + φ(c) = b + c = a. (ii) If a ∈ E, b, c ∈ F and a + b = c, then c = φ(c) = φ(a) + φ(b) = φ(a) + b, so φ(a) = c − b = a. Additivity is used for the pair (a, b), which lies in E.

So the invariant holds after the step. ∎

## Where the hypotheses are used

- **E nonempty.** Lemma 3, for the start. For E = ∅ the invariant fails: G_∅ = Sym(P) does not fix 2. (E = ∅ is pinned, vacuously, but it is not covered here.)
- **E finite.** Then D is finite, so deg(p) is a natural number, the keys are finite objects, and a run that marks something new in every step stops; so a closure exists. The code needs this too.
- **Lemmas used:** 1 and 3. The proof does not use C54, C56 or refinement.
- **Not claimed.** The conditions are not claimed to be necessary, and they are not: {2, 37, 53} is pinned and fails S6, S7 and S8 (computed; one of the 32 such sets in results/pinning.json). Nothing is claimed for infinite E.

## Side claims

The claim above does not depend on this section.

**A. The closure does not depend on the run.** For each of S6, S7 and S8, all complete runs end in the same state.

*Proof.* Write (M, F) ⊆ (M′, F′) if M ⊆ M′ and F ⊆ F′.

*Monotonicity: if (M, F) ⊆ (M′, F′) and a rule permits marking x from (M, F), then x is marked in (M′, F′) or the same rule permits it from (M′, F′).* Suppose x is not marked in (M′, F′).

- *R3:* b, c ∈ F ⊆ F′.
- *R2:* the same d is available, since F ⊆ F′. The unmarked primes of d for M′ are among those for M, so the exponent of x is still unique.
- *R1:* first, the data for M′ determine the data for M. (v_q(n))_{q ∈ M} is a restriction of (v_q(n))_{q ∈ M′}. The multiset [v_p(n) : p ∣ n, p ∉ M] is [v_p(n) : p ∣ n, p ∉ M′] together with the v_q(n) > 0 for q ∈ M′ ∖ M. The multiset of pairs (v_p(n), deg p) is likewise obtained by adding the pairs (v_q(n), deg q) for q ∈ M′ ∖ M with v_q(n) > 0; here deg q does not depend on n. Membership in E does not depend on M. So there are maps r with δ_M(n) = r(δ_M′(n)), ε_M(n) = r(ε_M′(n)) and g_M(n) = r(δ_M′(n), g_M′(n)), each the same map for all n. (g_M′(n) alone does not suffice: it does not record v_q(n) for q ∈ M′ ∖ M.) Consequently the key of a for (M′, F′) determines its key for (M, F), for each of the three keys: the first and third entries by these maps; the second by restricting from F′ to F and applying r; the last, for K₇ and K₈, by applying r to every member of the multiset over b ∈ E, whose index set is E in both states. Now let y ∈ E ∖ F′ have the same key as x for (M′, F′). Then y ∈ E ∖ F and y has the same key as x for (M, F), so y = x.

*Conclusion.* Let C be the last state of a complete run, and take any other run. Its start is contained in C. If one of its states is contained in C, then so is the next: everything the step marks is, by monotonicity, marked in C or permitted from C, and C permits nothing new. So every state of every run is contained in C. For two complete runs, each last state contains the other. ∎

**B. Passing S6 implies passing S7, and passing S7 implies passing S8.** More precisely, the closures are nested in this order.

*Proof.* In a fixed state, K₇(a) determines K₆(a), which is its first three entries. K₈(a) determines K₇(a), because ε_M(n) determines δ_M(n): drop deg and membership. So whatever R1 permits for S6 it permits for S7, and whatever it permits for S7 it permits for S8, from the same state. R2 and R3 are the same for all three. So a run of S6 is a run of S7, and a run of S7 is a run of S8. By the proof of A, every state of a run is contained in the closure, so the S6 closure is contained in the S7 closure, and that one in the S8 closure. ∎

## Comparison with the code

`pinning.S6(c, chain, all_sums, rich)` in `scripts/pinning.py`, with `Fp` for M, `Fe` for F, `rest` for E ∖ F. S6 is the default (`chain=True`), S7 is `all_sums=True`, and S8 is `all_sums=True, rich=True`. (`chain=False` is `S6_first`, without R3. Its executions are also runs of S6, so the invariant covers it. The flags also allow `rich=True` without `all_sums`, which is none of the three conditions and has no caller. Its key is determined by K₈, so its executions are runs of S8, and the invariant covers it too. `trace` changes only what is returned.) The context gives `c.E` = E without repeats, `c.Es` = E, `c.D` = D without repeats (`refine.structure`), and `c.deg` = deg, since each d adds 1 for each of its primes.

| Code | Definition | Difference |
| --- | --- | --- |
| `Fp = {2}`, `Fe = set(F0(c))` | start | none: `a & (a - 1) == 0` holds exactly for 1 and the powers of 2 |
| `unf(n)`, `rich=False` | δ_M(n) | 1 |
| `unf(n)`, `rich=True` | ε_M(n) | 1 |
| `key[a]`, first entry `unf(a)` | δ_M(a) | 1; for S8 also 2 |
| second entry, over `fixed_E = sorted(Fe)` | sums with marked b | 1; the tuple is in the order of b, so it is a function on F |
| third entry | g_M(a) | none |
| fourth entry, over `b in c.E` | sums with all b ∈ E | 1; for S6 it is the constant `()`. The term b = a is included in the code and in the definition: 3 |
| `Fe \|= {a … cnt[key[a]] == 1}` | R1, all permitted elements at once | 4 |
| `chain`: `b in Fe and (a - b in Fe or a + b in Fe)` | R3 (i), (ii) | 4; it also lists elements already marked, which changes nothing |
| loop over `fixed_d` | R2, for all d ∈ F ∪ (F + F) | 4, 5 |
| `if (len(Fp), len(Fe)) == before: break` | complete run | 6 |

1. *v_q is recorded only for marked q that divide n.* `unf` lists the pairs (q, v_q(n)) with q ∈ M and q ∣ n. Two integers have the same list iff they have the same (v_q(n))_{q ∈ M}: a marked q that is not listed has v_q = 0. Keys are only compared within one state, so with one M. So equality of data is the same relation in both versions.
2. *S8's data also used for a itself.* With `rich=True` the first entry is ε_M(a), not δ_M(a). ε_M(a) consists of g_M(a), (v_q(a))_{q ∈ M} and "a ∈ E", which is always true. K₈(a) already contains (v_q(a))_{q ∈ M} in δ_M(a), and g_M(a). Conversely ε_M(a) determines δ_M(a). So two elements have equal keys in the code iff they have equal K₈. For the sums with marked b, the code uses ε_M, as does K₈: the Addendum says "every sum". The pre-registered text of S6 and S7 uses δ_M there, and so does the code.
3. *The term b = a.* No difference: the Addendum says "over all b ∈ E", and `for b in c.E` includes a. The proof of the invariant treats this term.
4. *Rule order.* The code's round is R1, then R3 with the updated F, then R2 with the updated F. Each of these marks only things that the rule permits from the state in which it is applied: `key` and `cnt` are computed before `Fe` changes, and the set comprehension for R3 is evaluated before `Fe` changes.
5. *Immediate updates in R2.* Within one round, `fixed_d` is computed once, from the current F, and the d are taken in some order. For each d, `f` is computed from the current `Fp`, all primes with a unique exponent in `f` are marked, and the next d sees them. This is one R2 step per d.
6. *Stopping.* The loop stops after a round that marks nothing. In such a round every rule was applied to the same, final state, so no rule permits anything new.

So, by 1 and 2, R1 permits the same elements in the code as in the definition, and by 4–6 every execution of the code is a complete run in the sense above. Therefore:

- the invariant and C57 apply to the code directly, without side claim A;
- by side claim A, the code ends in the closure of the definition, whatever the order of the rules and of the d.

The code's correctness also rests on `sympy.factorint`.

## Computational check

`test_C57_marked_are_fixed` in `tests/test_claims.py`. It checks the invariant itself, whether or not E passes: for S6, S7 and S8, every marked prime and every marked element at the end of the run is fixed by all of H_E, with H_E computed by `brute.py`, which uses neither refinement nor `pinning.py`. H_E is enough, because G_E = H_E × Sym(P ∖ P(E)) (Lemma 4) and the second factor fixes P(E), hence D, pointwise.

2,528 distinct sets: 18 chosen by hand, the others 2- and 3-subsets of [1, 60] and of the odd primes below 100, and 4- and 5-subsets of [1, 120] (seed 2026122557). The kinds that occur, printed by the test:

| Kind | Sets |
| --- | --- |
| not pinned | 420 |
| of these, something beyond ({2}, F₀) is marked | 58 (S6), 107 (S7), 113 (S8) |
| passes S6 | 1,608 |
| passes S7, not S6 | 449 |
| passes S8, not S7 | 40 |
| pinned, fails S8 | 11 |
| R3 marks more than R1 and R2 alone, pinned | 2 (S6), 2 (S7), 1 (S8) |
| R3 marks more than R1 and R2 alone, not pinned | 2 (S6), 2 (S7), 1 (S8) |

The test asserts that each kind occurs, not the counts. R3 is rarely needed: it makes no difference on any of the random sets, so the sets for it were built by hand: {1, 32, 33, 145} and {1, 32, 33, 145, 334, 2734} for case (i), {1, 29, 30, 41} and {1, 29, 30, 41, 73, 613} for case (ii). Case (ii) makes a difference there only for S6 and S7; no set in the test needs it for S8. This is a check of the invariant on finite sets, not evidence for the tier.

Also run once in this session, not kept in the repository:

- the closures computed from the definitions above by a separate implementation, one mark at a time in random order (three orders each), against `pinning.S6`, on the 2,528 sets and 150 random 5- to 9-subsets of [1, 1000]: all equal, and nested as in side claim B;
- six deliberately wrong versions of `pinning.S6` (R1 also marks keys that occur twice; R2 also marks exponents that occur twice; the last entry of the S7 and S8 keys ordered by b instead of a multiset; a + b treated as fixed when only a is marked; R3 (i) with only one summand marked; R3 (ii) with b unmarked): the test fails on each. For R3 (i) this needed {8, 13, 21, 823, 831}, where only 8 is fixed.

## Not checked

- No human review, and no Lean version.
- Nothing about infinite E. A possible follow-up: the invariance arguments (a)–(c) do not obviously need E finite, but deg, the multisets and the closure would have to be redefined. Not done here.

## For the integration session

*2026-12-26, integration:* done, in the .md and in the Claude Doc. The note has the definitions, the statement for S6, S7 and S8, the proof of the invariant, and "S6 contains S1–S5" with its short proof. It writes h_M for δ_M, because the PDF font has no δ. The comparison with the code, the test counts and side claims A and B were left out. C56 is unchanged: still a sketch, still CONJECTURE.

*Later on 2026-12-26:* C56 is now proved in the note too, and PROOF (drafts/2026-12-26-C56-refinement-separates.md; reviews/2026-12-26-C56-integration.md). So what this section says about C56 and its row (a sketch, CONJECTURE, "cited, not proved there") is out of date. The proof of C56 uses the definitions here, not C57.

- *Where the proof goes.* In the note, First observations, directly after the Proposition (sufficient conditions for pinned E) and the paragraph on its instances: a new Proposition (iterated conditions), with the definitions, the statement and the proof of the invariant. Its conditions (1)–(5) are S1–S5. Lemmas 1 and 3, which are all it uses, come before.
- *Definitions the note lacks.* Marked and unmarked primes and elements; the data δ_M, ε_M and g_M; the three keys; the rules R1–R3; runs and passing; the names S6, S7, S8. The note has F₀, deg and D. If only S8 is wanted, K₈ alone is enough, but the row states all three.
- *Side claims.* If the note calls the closure "the" closure, it needs side claim A, or it can say "some run ends with F = E", as here. Side claim B is needed only if the note derives S6 and S7 from S8.
- *Places that say C57 is proved only in a draft, or not in the note:*
  - the note, Question 3, first sub-item, What is open (b): "That S8 is sufficient for E to be pinned is claim C57, proved only in a draft, not in this note" (.md line 586, .tex line 958, and the PDF; the last two are generated by `scripts/note_to_latex.py`); "an iterated form of the conditions in First observations" could then point to the new Proposition;
  - claims.md, row C57: Tier ("not PROOF only because the proof is not in the note"), Where ("cited, not proved there") and Status ("cited in the note since 2026-12-25, not proved there"). The Claim cell says "rules R1–R3 in the draft", and the Check cell begins "Proof in the draft of 2026-12-25"; both should then point to the note;
  - claims.md, row C56: Where ("What is open (b): cited, not proved there") and Status ("cited in the note since 2026-12-25, not proved there"). These are about C56 and stay true, but the row cites C57 for S6–S8, so its reference should then name the note;
  - drafts/2026-12-14-pinning.md, the Status line at the top ("proved only here", and "C56 and C57 are still only cited there"). "Proved only here" is already out of date, since the proof is now also in this draft.
- *The Claude Doc.* note/partial-addition-symmetry.md is an export of a Claude Doc (note/README.md), so the change has to be made there too.
- *Wording of row C57.* Proposed by the review and applied with the author's approval: "finite nonempty E" instead of "finite E"; and for S8, that deg and membership in E are recorded for every sum, including those with marked elements. The note should say the same.
- *S1–S5 inside S6.* If the note says that S6 contains S1–S5, it needs a line that this draft does not have: at the start, K₆ determines the keys of S1, S2, S3 and S5, so one R1 step marks all of E ∖ F₀; and S4 is R3 iterated from F₀.
- *C56 is unchanged by this draft.* It is still a sketch and still CONJECTURE.
