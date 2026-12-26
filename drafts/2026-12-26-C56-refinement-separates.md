# C56: S1–S8 make refinement separate E (discovery notes, 2026-12-26)

Status: discovery draft, reviewed (claim-reviewer, 2026-12-26; reviews/2026-12-26-proof-C56.md: no error or gap, five minor findings, fixed here). Human read pending. Integrated 2026-12-26: the proof is in the note (Open questions, Question 3, first sub-item, Lemma (doubles) and Proposition (the conditions make refinement separate E)), reviewed there (reviews/2026-12-26-C56-integration.md), and C56 is PROOF. This draft replaces, as the place to read the proof, the paragraph *Why "given K3"* and the last column of the Inventory table in drafts/2026-12-14-pinning.md.

## Definitions

E is a finite nonempty set of positive integers, D = E ∪ (E + E), and P(E) is the set of primes dividing some element of D. Square brackets [ … ] denote multisets.

**From the note, First observations** (Proposition, iterated conditions for pinned E, and the definitions before it):

- F₀ is the set of elements of E that are 1 or a power of 2, and deg(p) is the number of d ∈ D that p divides.
- A state (M, F) has a finite set M of marked primes and a set F ⊆ E of marked elements. The start is ({2}, F₀).
- h_M(n) consists of (v_q(n))_{q ∈ M} and the multiset of the exponents v_p(n) over the unmarked primes p ∣ n. g_M(n) is the multiset of the pairs (v_p(n), deg(p)) over the unmarked primes p ∣ n. ε_M(n) consists of (v_q(n))_{q ∈ M}, g_M(n) and the information whether n ∈ E.
- The keys of an unmarked a ∈ E are
  - K₆(a) = ( h_M(a), (h_M(a + b))_{b ∈ F}, g_M(a) );
  - K₇(a) = K₆(a) together with [h_M(a + b) : b ∈ E];
  - K₈(a) = ( h_M(a), (ε_M(a + b))_{b ∈ F}, g_M(a), [ε_M(a + b) : b ∈ E] ).
  
  In the last entry of K₇ and K₈, b = a is included once and contributes the data of 2a.
- R1 permits marking an unmarked a ∈ E if no other unmarked element of E has the same key. R2 permits marking an unmarked prime p if there is a d, in F or of the form a + b with a, b ∈ F (a = b allowed), such that p ∣ d and no other unmarked prime p′ ∣ d has v_p′(d) = v_p(d). R3 permits marking an unmarked a ∈ E if (i) a = b + c with b, c ∈ F, or (ii) a + b = c with b, c ∈ F.
- A step marks one or more things that one rule permits from the current state. A run is a sequence of steps from the start. It is complete if no rule permits anything new from its last state. E passes S6, S7 or S8 if, with the keys of that version, some complete run ends with F = E.
- S1–S5 are the conditions (1)–(5) of the Proposition (sufficient conditions for pinned E).

**From the note, Question 3, first sub-item** (*The refinement rule*): the vertices are the primes in P(E) and the elements of D, with one triple (a, b, a + b) for each unordered pair {a, b} from E, a = b allowed. We write χ for the stable colouring and use two consequences of the rule.

- *Kinds.* A prime and an element of D never share a colour, and neither do an element of E and an element of D outside E.
- *Stability.* Two vertices with the same stable colour have the same data in terms of the stable classes. The data are:
  - for a prime p, I(p) = [(χ(d), v_p(d)) : d ∈ D, p ∣ d];
  - for d ∈ D, V(d) = [(χ(p), v_p(d)) : p ∣ d];
  - for a ∈ E, the summand list L(a), made of (χ(b), χ(a + b)) once for each b ∈ E with b ≠ a, and (χ(a), χ(2a)) twice, because the triple (a, a, 2a) is listed once for each place of a. For d ∈ D ∖ E the list is empty;
  - for d ∈ D, S(d) = the multiset of the unordered pairs {χ(a), χ(b)} over the unordered pairs {a, b} from E, a = b allowed, with a + b = d.

A *class* is a class of χ. A vertex is *alone* if its class has one member. **C46d** is the statement that all elements of E have different stable colours, that is, that each is alone.

## Statement

**Claim C56.** Let E be a finite nonempty set of positive integers. If E satisfies one of S1–S8, then C46d holds.

It follows from a statement that also covers sets that do not pass:

**Invariant.** In every state (M, F) of every run of S6, S7 or S8, every prime in M that lies in P(E) and every element of F is alone in its class of χ.

(Every marked prime does lie in P(E): 2 divides 2a ∈ D for a ∈ E, and R2 only marks primes that divide an element of D.)

*From the invariant to the claim.* If E passes S6, S7 or S8, some run ends with F = E, so every element of E is alone. If E satisfies one of S1–S5, it passes S6; this is proved in the note, after the proof of the Proposition (iterated conditions for pinned E).

## Lemma on doubles

**Lemma D.** If a, a′ ∈ E have the same stable colour, then 2a and 2a′ have the same stable colour. In particular, 2a ∈ E if and only if 2a′ ∈ E.

*Proof.* Let C be the class of a, and C′ the class of 2a. By *kinds*, C ⊆ E and C′ ⊆ D. For a finite nonempty set X of positive integers, let G(X) be its geometric mean.

*Step 1: the geometric mean of a class can be read off V.* Let X ⊆ D be a class. For a class K of primes and d ∈ X, the sum s_K(X) of v_p(d) over p ∈ K does not depend on the choice of d ∈ X, because V(d) does not. For p ∈ K, the sum w_K(X) of v_p(d) over d ∈ X does not depend on the choice of p ∈ K, because I(p) does not. Summing v_p(d) over all p ∈ K and d ∈ X in both orders gives |K| · w_K(X) = |X| · s_K(X). Every prime dividing an element of X lies in P(E), so

∏_{d ∈ X} d = ∏_K ∏_{p ∈ K} p^{w_K(X)} = ∏_K G(K)^{|K| w_K(X)} = ∏_K G(K)^{|X| s_K(X)},

and hence G(X) = ∏_K G(K)^{s_K(X)}, where K runs over the classes of primes.

*Step 2: G(C′) = 2 G(C).* By C54, {2} is a class of primes. The numbers v_p(2a) and v_p(a) agree for p ≠ 2, and v_2(2a) = v_2(a) + 1. Taking a as the representative of C and 2a as that of C′, we get s_K(C′) = s_K(C) for K ≠ {2}, and s_{2}(C′) = s_{2}(C) + 1. Now apply Step 1 to C and to C′.

*Step 3: every sum of two members of C that lies in C′ is a double.* Let N be the set of unordered pairs {b, b′} with b, b′ ∈ C, b = b′ allowed, and b + b′ ∈ C′. It contains {a, a}, so it is not empty. We count N in two ways.

- *By sums.* By stability, S(d) contains the pair {C, C} equally often for every d ∈ C′, say t times. So each d ∈ C′ is the sum of exactly t pairs in N. Hence |N| = t |C′|, and the product of b + b′ over N is (∏_{d ∈ C′} d)^t = G(C′)^{|N|}.
- *By summands.* By stability, L(b) contains the entry (C, C′) equally often for every b ∈ C, say k times. A pair {b, b′} ∈ N with b ≠ b′ gives one such entry to b and one to b′, and a pair {b, b} ∈ N gives two to b. So in the product of b · b′ over N every b ∈ C occurs exactly k times as a factor, and 2|N| = k |C|. Hence this product is (∏_{b ∈ C} b)^k = G(C)^{k |C|} = G(C)^{2|N|}.

For positive numbers, b + b′ ≥ 2 √(b b′), with equality only if b = b′. Multiplying over N gives G(C′)^{|N|} ≥ 2^{|N|} G(C)^{|N|}. By Step 2 the two sides are equal. All factors are positive, so equality holds for each pair in N, and every pair in N has b = b′.

*Step 4: conclusion.* L(a) contains the entry (C, C′), from the triple (a, a, 2a). So L(a′) contains it too: there is a b ∈ C with a′ + b ∈ C′. Then {a′, b} ∈ N, so b = a′ by Step 3, and 2a′ ∈ C′. The last sentence of the Lemma follows by *kinds*. ∎

**Corollary.** If a, a′ ∈ E have the same stable colour, then [(χ(b), χ(a + b)) : b ∈ E] = [(χ(b), χ(a′ + b)) : b ∈ E], where now b = a (on the left) and b = a′ (on the right) are counted once.

*Proof.* These multisets are L(a) and L(a′) with one copy of (χ(a), χ(2a)) and of (χ(a′), χ(2a′)) removed. L(a) = L(a′) by stability, and the removed entries are equal by Lemma D. ∎

## Proof of the invariant

The proof is by induction on the number of steps, for the three versions at the same time.

**Start.** 2 is alone by C54. If 1 ∈ E, it is the only element of D with V(d) empty, so it is alone. If 2^k ∈ E with k ≥ 1, then V(2^k) = [(χ(2), k)]. An element d of the same colour has the same V(d). Since 2 is alone, d is divisible by 2 only, with exponent k, so d = 2^k.

**Induction step.** Assume the invariant for (M, F). We first collect what a stable colour determines.

*(a) For n ∈ D, χ(n) determines h_M(n), g_M(n) and ε_M(n).* That is, elements of D with the same colour have the same data. By stability χ(n) determines V(n). Each q ∈ M is alone, so v_q(n) is the exponent in the entry of V(n) with first coordinate χ(q), and it is 0 if there is no such entry. The other entries are those of the unmarked primes dividing n. Their exponents form the multiset in h_M(n). For every p ∈ P(E), deg(p) is the number of entries of I(p), so χ(p) determines it; replacing χ(p) by deg(p) in these entries gives g_M(n). Whether n ∈ E is determined by *kinds*.

*(b) Sums with a marked summand.* Let a, a′ ∈ E have the same colour, both unmarked, and let b ∈ F. Then χ(a + b) = χ(a′ + b). Indeed b ≠ a and b is alone, so L(a) contains exactly one entry with first coordinate χ(b), namely (χ(b), χ(a + b)). The same holds for a′, and L(a) = L(a′).

*(c) An element that is a sum of two marked elements is alone.* Let d = a + b with a, b ∈ F, a = b allowed, and let d′ ∈ D have the colour of d. S(d) contains {χ(a), χ(b)}, so S(d′) does, and d′ is a sum of two elements of E with the colours χ(a) and χ(b). Since a and b are alone, these are a and b, and d′ = a + b = d.

*Rule R1.* Let R1 permit marking a, and let a′ have the same colour as a. By *kinds*, a′ ∈ E. If a′ ∈ F, then a′ is alone, so a = a′ would be marked, and it is not. So a′ is unmarked and has a key. We show that it is the key of a.

- h_M(a) = h_M(a′) and g_M(a) = g_M(a′), by (a).
- For b ∈ F, the colours of a + b and a′ + b are equal by (b). So h_M(a + b) = h_M(a′ + b) and ε_M(a + b) = ε_M(a′ + b), by (a).
- For S7 and S8: by the Corollary, the multisets [χ(a + b) : b ∈ E] and [χ(a′ + b) : b ∈ E] are equal. By (a), χ(n) determines h_M(n) and ε_M(n) for n ∈ D. So [h_M(a + b) : b ∈ E] = [h_M(a′ + b) : b ∈ E], and the same with ε_M.

No other unmarked element of E has the key of a, so a′ = a. So a is alone.

*Rule R2.* Let R2 permit marking p, with d as in the rule. Then d is alone: by the induction hypothesis if d ∈ F, and by (c) if d = a + b with a, b ∈ F. Let p′ have the colour of p. By *kinds*, p′ is a prime in P(E). It is unmarked, since otherwise it would be alone and equal to p. I(p) contains (χ(d), v_p(d)), so I(p′) does. As d is alone, this means that p′ ∣ d and v_p′(d) = v_p(d). By the condition in R2, p′ = p. So p is alone.

*Rule R3.* In case (i), a = b + c with b, c ∈ F, so a is alone by (c). In case (ii), a + b = c with b, c ∈ F, and b ≠ a because a is unmarked. Let a′ have the colour of a. L(a) contains (χ(b), χ(c)), so L(a′) does. As b and c are alone, a′ + b = c. So a′ = c − b = a.

*Several marks in one step.* A step may mark several things that one rule permits from (M, F). Each argument above uses only the invariant for (M, F), and never that something else marked in the same step is alone. So everything marked in the step is alone, and the invariant holds for the next state. ∎

## Where the hypotheses are used

- **E nonempty.** For C54.
- **E finite.** The refinement rule, deg, the keys and the counting in Lemma D need a finite D.
- **C54.** At the start, and in Step 2 of Lemma D.
- **The elements are positive.** In Step 3 of Lemma D (the inequality b + b′ ≥ 2 √(b b′)).
- **The term b = a.** Only the last entry of K₇ and K₈ contains it, so S6 does not need Lemma D. S7 does not need it either: 2 ∈ M, so h_M(2a) is h_M(a) with the entry v_2 raised by 1. By (a) it is determined by χ(a), and it can be removed from the multiset of the h_M over the entries of L(a). The same argument gives v_q(2a) and g_M(2a) for S8, since 2a and a have the same odd primes with the same exponents. What it does not give is whether 2a ∈ E, and for this the proof uses Lemma D.
- **Not used.** C57, and the side claims A and B of drafts/2026-12-25-C57-local-closure.md; C46, C50, C58 and C64; that E is pinned; Lemmas 1, 3 and 4.
- **No circularity.** The note's proof of C54 uses only the refinement rule. The proof that S6 contains (1)–(5) uses only the definitions of the keys and rules.
- **Not claimed.** No converse: a set may satisfy C46d and fail S8 (the test below finds 11 such sets). Nothing for infinite E.

*Remarks, not used above.* (1) With C64 (2), which says that C46d implies that E is pinned, C56 gives a second proof of C57. (2) Lemma D does not say that a sum in E of two different elements of one class has special data. In {5, 41, 46}, 5 and 41 share a class and 5 + 41 = 46 ∈ E. Neither 10 nor 82 lies in E.

## Comparison with the code

`refine.structure` and `refine.refine` in `scripts/refine.py`:

| Code | Rule |
| --- | --- |
| `D`, `P` in `structure` | D without repeats, and P(E) |
| `triples = [(a, b, a + b) for i, a in enumerate(E) for b in E[i:]]` | one triple per unordered pair, a = b allowed |
| start: `(d in Es,)` and `('prime',)` | three starting colours; *kinds* holds later because every signature contains the old colour |
| third entry of the signature of d, from `as_summand` | L(d). For the triple (a, a, 2a), both `as_summand[a].append((b, c))` and `as_summand[b].append((a, c))` act on the same list, so (χ(a), χ(2a)) is listed twice |
| fourth entry, from `as_sum`, each pair of colours sorted | S(d), unordered pairs; the triple (a, a, 2a) is listed once |
| second entry of the signature of d; signature of p, from `by_prime` | V(d) and I(p) |
| stop when the number of classes is unchanged | the last round leaves the partition unchanged, so stability holds for the classes of the returned colouring. The colour numbers may be permuted in the last round, but only the classes matter |

`relabel` numbers the signatures by their `repr`. Signatures are nested tuples of integers and Booleans (and the string `'prime'`), so different signatures have different `repr`.

`pinning.S6(c, all_sums, rich)`: its executions are complete runs of S6, S7 or S8 in the sense above (drafts/2026-12-25-C57-local-closure.md, Comparison with the code; reviewed in reviews/2026-12-25-proof-C57.md). This was reviewed for C57 and is used here only to compare with the code, not in the proof. `pinning.C46d(c)` tests that the colours `c.col[('n', a)]`, a ∈ E, are pairwise different, where `c.col` is `refine.refine(..., full=True)`. So if one of `S1`–`S8` returns True for a finite nonempty E, `C46d` returns True.

If the triple (a, a, 2a) were listed once, L(a) would be the multiset in the Corollary, and the proof would hold without Lemma D. The proof is for the rule and the code as they are.

## Computational check

`test_C56_marked_are_singletons` in `tests/test_claims.py`. For S6, S7 and S8, every prime and every element marked at the end of the run is alone in its stable class, whether or not E passes. The test also checks C56 for each of S1–S8, and Lemma D.

3,663 distinct sets: the sets of the C57 test; sets B ∪ 2B with |B| = 2 or 3 (B from the odd primes below 100 or from [1, 100]), each also with one double 2a, a ∈ B, left out (500 seeded draws, 476 of them distinct, seed 2026122656; if 2a were itself in B, nothing would be left out, but this happens in none of the draws); and 200 random 5- to 9-subsets of [1, 1000] (seed 2026122657). The kinds that occur, printed by the test:

| Kind | Count |
| --- | --- |
| not pinned | 448 sets |
| of these, something beyond ({2}, F₀) is marked | 58 (S6), 107 (S7), 113 (S8) |
| passes S6 | 2,571 sets |
| passes S7, not S6 | 587 sets |
| passes S8, not S7 | 46 sets |
| fails S8, but C46d holds | 11 sets |
| R3 marks more than R1 and R2 alone | 4 (S6), 4 (S7), 2 (S8) |
| some a and 2a both in E | 1,007 sets |
| pairs a ≠ a′ in E of one colour | 495 pairs |
| of these, 2a and 2a′ both in E | 28 pairs |
| of these, exactly one of 2a and 2a′ in E | 0 pairs |
| a, a′ of one colour in B ∪ 2B that get different colours when 2a is left out | 32 cases (B ∪ 2B, a, a′), from 28 different pairs {a, a′} |

The test asserts that each kind occurs, except the last but one, which it asserts does not. It does not assert the other counts. This is a sanity check on finite sets, not evidence for the tier.

Also run once in this session, not kept in the repository:

- a random search aimed at two elements a, a′ of one colour with 2a ∈ E and 2a′ ∉ E, over 221,977 sets (repeats possible) of the form B with some of its doubles, quadruples or pairwise sums, with 9,703 classes of more than one element of E: none found, and no set that passes S8 without C46d;
- six deliberately wrong versions of `pinning.S6` (R1 also marks keys that occur twice; R2 also marks exponents that occur twice; the last entry of the keys ordered by b instead of a multiset; R3 (i) with only one summand marked; R3 (ii) with b unmarked; a + b used in R2 when only a is marked): the test fails on each.

## Not checked

- No human review, and no Lean version.
- Nothing about infinite E.
- The one-off checks above cannot be repeated from the repository.

## For the integration session

*2026-12-26, integration:* done. The note has the lists read off a stable colour, Lemma D as the Lemma (doubles) with its Corollary, and the invariant with its full induction, inside the proof of the Proposition. The comparison with the code, the test counts and the one-off searches were left out. The note uses other letters: C, C′, X, K, G and N here are Y, Y′, V, Z, J and W there; I, V, L and S here are the divisibility, prime, summand and sum lists there; and it writes "colour of" for χ. The places listed below that are not dated records were updated.

- *What goes into the note.* Lemma D and the invariant with its proof, in Question 3, first sub-item, after the Proposition (refinement isolates 2), which it uses. The definitions of states, keys, rules and runs are already in the note, and so are the data that a round of refinement records. The notation χ, I, V, L, S, the word *alone* and the name C46d for "refinement separates the elements of E" are not.
- *Hypothesis on 2.* Row C56 used to say "whenever the stable colouring gives the prime 2 its own colour". By C54 this always holds for finite nonempty E, so it was dropped from the Claim cell on 2026-12-26, with the author's approval.
- *Places that call C56 a sketch, unreviewed or unproved:*
  - the note, Question 3, first sub-item, What is open (b): "this is claim C56 … C56 has only a proof sketch, not reviewed. It assumes that refinement gives the prime 2 its own colour … it is still unproved, and so (b) is a direction, not a near-theorem. Nothing else above needs the Proposition (refinement isolates 2)" (.md line 638; .tex from line 1036, and the PDF, both generated by `scripts/note_to_latex.py`). The last sentence also changes if the proof is placed above it;
  - the Claude Doc from which the note is exported (note/README.md);
  - claims.md, row C56: Tier, Where ("cited, not proved there"; the note becomes the place of the proof, this draft its source), Check (which then points to the note) and Status;
  - claims.md, row C54, Claim: "With C56 (a conjecture; proof in a draft, reviewed), K3 makes each of S1–S8 imply C46d";
  - drafts/2026-12-14-pinning.md: the Status line ("C56 is still only cited there"); the last column of the Inventory table (sketches; for S7 and S8 it says "this is the summand list of refinement", which passes over the double listing of (a, a, 2a)); *Why "given K3"* ("proof sketches for it, not reviewed", "what is still missing … is a reviewed proof of C56") and the pointer of 2026-12-26 at its end ("C56 is still CONJECTURE until it is integrated into the note"); the K3 bullet under Conjectures ("C56, proof sketch only", "C56 is still a sketch"); and What was not tried ("S_i ⇒ C46d, C56, is still only a sketch");
  - drafts/2026-12-25-C54-two-isolated.md, the last section ("still only a sketch", "still a sketch, still CONJECTURE");
  - drafts/2026-12-25-C57-local-closure.md, For the integration session ("still a sketch, still CONJECTURE", twice; and the entry on row C56, which says that "cited, not proved there" stays true).
  
  The reports in reviews/ also say so. They are dated records and should not be changed.
- *C50.* Its evidence and doubt are unchanged. C56 says that a pinned E that refinement fails to separate must fail S8.
