# C32 (draft; reviewed 2026-12-06, corrections applied 2026-12-07; the note now holds the proof): every finite group is a whole G_E

**Theorem.** For every finite group Γ there is an infinite set E with G_E ≅ Γ.

Uses, as black boxes:

- **Frucht (1939).** Γ ≅ Aut(X) for a finite simple graph X, on vertices 1, …, m (m ≥ 1).
- **Maynard (2016), "Dense clusters of primes in subsets", Theorem 3.4.** For each m there is a k such that, for any admissible set of k linear forms a_i n + b_i (a_i, b_i ≥ 1), infinitely many n make at least m of the forms prime. (The theorem counts n in [x, x + y]; fix ε ≤ 5/12 and the forms, take y = x and let x → ∞.)
- **Green–Tao, "Linear equations in primes" (2010), Corollary 1.9**, stated there conditionally on the conjectures GI(s) and MN(s), which Green–Tao–Ziegler (2012) and Green–Tao (2012) proved. Integer affine-linear forms, no two affinely dependent, with no local obstruction, are simultaneously prime at infinitely many integer points of an open convex cone on which their linear parts can all be positive.

## Idea

E = {e_1, …, e_m} ∪ {f_1, f_2, …}. The e_i are primes that Γ permutes. The f_n are composite and fixed, and they reach every prime. The danger is the mixed sums: φ must send f_n + e_i to f_n + e_π(i). We arrange f_n + e_i = d · r_(n,i), with d fixed and r_(n,i) a new prime, so φ can permute the r_(n,i) along with the e_i. Needing m primes r_(n,1), …, r_(n,m) in a fixed pattern, infinitely often, is a Dickson-type demand. Maynard's theorem supplies it, at the price of not choosing the pattern.

## Step 1: a pattern that survives every congruence

Let k be as in Maynard's theorem, and T = {2·k!·4^j : 1 ≤ j ≤ k}. Then the sums t + t′ (t ≤ t′ in T) are distinct; in particular no t ∈ T is the midpoint of two other elements of T.

A *state* is a pair (u, W) with W ≥ 1, u ≥ 0 and gcd(u + t, W) = 1 for all t ∈ T. It *extends* (u₀, W₀) if W₀ ∣ W and u ≡ u₀ mod W₀. An m-subset I of T is *dead* at (u, W) if only finitely many g ≡ u mod W have g + t prime for all t ∈ I, and *alive* otherwise. A dead set stays dead at every extension. There are finitely many m-subsets, so some state (u, W) has the most dead ones. Fix it. Every extension of it has the same dead sets.

Some m-subset I is alive at (u, W). The forms Wn + u + t (t ∈ T) are admissible: at p ∣ W none vanishes, and at p ∤ W they have at most k roots mod p, and only one if p ≤ k, since then p ∣ t. Maynard gives infinitely many n with at least m of them prime, and some m-subset recurs. So:

> (∗) For every extension (u′, W′) of (u, W), there are infinitely many g ≡ u′ mod W′ with g + t prime for all t ∈ I.

Write I = {t_1, …, t_m}.

## Step 2: the primes e_i

Choose B such that W ∣ B, every prime p ≤ 4k² + max T divides B, and the valuations v_p(B), for p ∣ B, are distinct and at least 2. Let X₀ consist of the (t_i + t_j)/2 for i ≤ j, all positive integers. Apply Green–Tao to the forms z and a + Bxz (x ∈ X₀) in the variables (a, z), on the cone 0 < a < z. No two are affinely dependent. There is no local obstruction: for p ∣ B take a = z = 1; for p ∤ B take z = 1 and a avoiding |X₀| ≤ m² < p residues. So there are solutions with z > B. Fix one, and put

- d = Bz, so the primes dividing d have distinct valuations;
- q_x = a + dx for integers x ≥ 0, prime when x ∈ X₀;
- e_i = q_(t_i), and q_ij = q_((t_i+t_j)/2) for i < j.

The e_i and q_ij are distinct primes, they exceed z, so they do not divide d, and e_i + e_j = 2q_ij.

**Dictionary.** For g large put f = dg − a. Then f + q_t = d(g + t) for t ∈ T. Let p ∤ d be prime, so p > 4k² + max T and p ∤ W. Call a residue c mod p *allowed* if c ≢ −q_t for all t ∈ T. Prescribing f mod a power of p, with an allowed residue mod p, amounts to prescribing g there with g + t ≢ 0 mod p. So finitely many such prescriptions, together with g ≡ u mod W, form an extension of (u, W), and (∗) applies. At most k residues mod p are not allowed. The residue 0 is allowed if p divides no q_t (t ∈ T). It is also allowed at p = q_ij: q_t − q_ij = d(t − (t_i+t_j)/2) is not divisible by p, since p ∤ d and 0 < |t − (t_i+t_j)/2| < p.

## Step 3: the elements f_n

Choose f_n = d·g_n − a inductively by (∗), with r_(n,i) = g_n + t_i prime. The *marked* primes are the e_i, the q_ij, and the r_(n,i). List all ordered pairs of distinct primes as (p_j, p′_j), j ≥ 1. At stage n impose the following, at primes not dividing d.

- **(a) Tag.** For a new prime s_n, unmarked so far, unequal to any prime used below at this stage, and dividing no q_t (t ∈ T): s_n^(b_n) ∣ f_n, with b_1 = 2 and 2^(b_n) > f_(n−1) for n ≥ 2.
- **(b) Old marked primes.** For each p among the e_i, q_ij fix once an allowed c_p ≢ 0, and impose f_n ≡ c_p mod p. For each p = r_(l,i) with l < n fix once an allowed c_p ∉ {0, e_i, −f_1, …, −f_(l−1)} mod p, and impose f_n ≡ c_p mod p.
- **(c) Edges.** One exception to (b): for n = 1 and each edge ij of X, q_ij divides f_1 exactly once.
- **(d) Separation.** For n = 2j or 2j + 1, let (p, p′) = (p_j, p′_j). If neither divides d nor is marked before stage 2j, impose f_(2j) ≡ c and f_(2j+1) ≡ −c mod p, with c and −c allowed, and f_(2j) ≡ f_(2j+1) ≡ c′ mod p′, with c′ ≢ 0 allowed.
- **(e) Size.** g_n is so large that each r_(n,i) exceeds 2f_1, …, 2f_(n−1), d, 2e_i for all i, k + n + 2, every prime named in (a)–(d) at stages up to n, and every r_(l,i) with l < n; also f_n > f_(n−1), and f_n exceeds every e_i.

The choices in (b) and (d) exist: p > 4k² leaves enough residues, and for r_(l,i) the bound k + l + 2 in (e) does.

Let E = {e_i} ∪ {f_n}. Then

D = {e_i} ∪ {2q_ij} ∪ {2e_i} ∪ {f_n} ∪ {2f_n} ∪ {d·r_(n,i)} ∪ {f_l + f_n : l < n}.

**Claim.** No marked prime divides any f_n or f_l + f_n (l ≤ n), except that q_ij divides f_1 and 2f_1 exactly once for each edge ij.

*Proof.* Marked primes are odd, as they do not divide d. Let p be an e_i or q_ij. Each f_n is ≡ c_p mod p, apart from f_1 at edges, which is ≡ 0. So f_l + f_n is ≡ 2c_p or c_p, except for 2f_1 at edges. Now let p = r_(l,i). For n > l, f_n ≡ c_p. For n < l, 0 < f_n < p. And f_l = d·r_(l,i) − e_i ≡ −e_i. All are nonzero mod p. For sums of two:

- both indices > l: 2c_p ≢ 0;
- both < l: the sum is at most 2f_(l−1) < p by (e);
- one > l, one < l: c_p + f_n ≢ 0 by the choice of c_p;
- one > l, one = l: c_p − e_i ≢ 0;
- one < l, one = l: f_n − e_i, which is nonzero (f_n > e_i) and smaller than p;
- both = l: −2e_i ≢ 0, as 0 < 2e_i < p. ∎

## Step 4: Aut(X) acts

For π ∈ Aut(X), let σ_π send e_i → e_π(i), q_ij → q_π(i)π(j), r_(n,i) → r_(n,π(i)), and fix every other prime. The marked primes are distinct, so this is a permutation. By the Claim, and since π preserves edges, φ fixes every f_n and every f_l + f_n. It fixes 2 and d. So it maps E onto E, and it is additive on E:

- φ(e_i + e_j) = 2q_π(i)π(j) = e_π(i) + e_π(j), and likewise for i = j;
- φ(f_n + e_i) = d·r_(n,π(i)) = f_n + e_π(i);
- φ(f_l + f_n) = f_l + f_n.

So π ↦ φ embeds Aut(X) in G_E.

## Step 5: nothing else acts

Let φ ∈ G_E, with prime permutation σ.

1. **φ fixes each f_n.** φ maps primes to primes and composites to composites. By (a) the f_n are composite, so φ permutes {f_n}, and {e_i}, say φ(e_i) = e_π(i). φ preserves the largest exponent in a factorization. That exponent is at least b_n for f_n, and at most log₂ f_(n−1) < b_n for f_(n−1). So it increases strictly with n, and φ(f_n) = f_n.
2. **φ fixes d and its prime factors, and acts on the r's by π.** Apply φ to f_n + e_i: φ(d)·σ(r_(n,i)) = f_n + e_π(i) = d·r_(n,π(i)). For n large, r_(n,π(i)) does not divide φ(d), so σ(r_(n,i)) = r_(n,π(i)) and φ(d) = d. Then σ(r_(n,i)) = r_(n,π(i)) for all n. Since the primes dividing d have distinct valuations, σ fixes each.
3. **π ∈ Aut(X).** φ fixes 2 (Lemma 3), so e_i + e_j = 2q_ij gives σ(q_ij) = q_π(i)π(j). By the Claim, q_ij ∣ f_1 exactly when ij is an edge, and φ(f_1) = f_1.
4. **π determines φ.** Composing with the inverse of σ_π, assume π = id. Then σ fixes every marked prime and every prime dividing d. Let p be any other prime, and suppose p′ = σ(p) ≠ p. Then p′ is also unmarked and does not divide d. Say (p, p′) = (p_j, p′_j). By (d), p ∣ f_(2j) + f_(2j+1), while f_(2j) + f_(2j+1) ≡ 2c′ ≢ 0 mod p′. But φ fixes f_(2j) + f_(2j+1), so p and p′ have the same valuation there: a contradiction.

So G_E ≅ Aut(X) ≅ Γ. ∎

## Remarks

- E must be infinite, by Lemma 4.
- Every nontrivial φ in G_E moves infinitely many primes, the r_(n,i).
- Under Dickson's conjecture Step 1 is unnecessary.
- Step 4 and Step 5.3 were tested on finite stages (two f's, no tags, graphs on at most 4 vertices) with the exact extender in `scripts/fastH.py` (`test_C32_finite_stages`): with the f's fixed, exactly Aut(X) survived in every case that finished; one run timed out. This does not test Step 1 or the separation argument.
