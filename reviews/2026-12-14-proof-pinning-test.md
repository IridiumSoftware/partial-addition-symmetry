Verdict on the proof: sound. Both directions are correct, and the points below are only about wording.
  Verdict on the code: sound. I found no E for which find_moving returns a wrong answer, in either direction. This is by reading only; I ran nothing.

  Proof

  1. Both directions hold.

  - (⇒) Take ψ = φ restricted to D. By Lemma 1 and additivity, φ maps E onto E and E+E onto E+E. So ψ is a bijection of D given by the formula in (i). From v_σ(p)(φ(d)) = v_p(d), the profile of σ(p) is profile(p)∘ψ⁻¹. Since σ permutes P(E) (Lemma 4), the multiset is unchanged.
  - (⇐) D and P(E) are finite, so ψ is bijective, and equal multisets give a bijection σ of P(E) with profile(σ(p)) = profile(p)∘ψ⁻¹. Extend σ by the identity. Then φ_σ(d) = ψ(d) on D, because every prime of ψ(d) lies in P(E). So φ_σ(E) = E, φ_σ is additive on E, and Lemma 1 applies.

  The cases you named:
  - 1 in E: 1 has valuation 0 at every prime, so (ii) forces ψ(1) = 1.
  - a+b in E: "well-defined" in (i) must include π(a+b) = π(a) + π(b). The draft says this explicitly ("agreeing with π on E ∩ (E + E)").
  - Different pairs with the same sum: this is also part of well-definedness.

  2. Yes, the pinned criterion follows. If φ in G_E moves an element of E, its restriction is a permutation π ≠ id of E (Lemma 1) that satisfies (i) and (ii). Conversely, any such π extends to a φ that moves an element of E.

  Code

  3. All of (i) and (ii) is enforced, and ψ is complete before final_ok.
  - Sums of two initially fixed elements are set at lines 188–192. Every other sum is set when its later summand is assigned (lines 239–241). That loop includes x = a, so 2a is covered.
  - assign rejects a second value for the same x (lines 197–198) and a repeated image (lines 199–200).
  - If a sum in E gets its ψ value before its own turn, the later assign(a, b) must agree with it.
  - Profiles omit zero valuations. This is harmless because ψ is a bijection.

  4. Every skip is valid.
  - Colours: the C46 induction covers elements as well as primes, because it runs over every vertex and the vertices include D.
  - sig: σ fixes 2 (Lemma 3) and permutes the odd primes, keeping exponents.
  - Membership in E: this is Lemma 1.

  5. fixed_now is valid, by induction. If every valid π fixes the earlier elements, then requiring that loses nothing when searching for a π that moves the next a0. If none exists, every valid π fixes a0 too. Elements with a colour of their own are fixed by every valid π from the start.

  6. State is restored correctly. A failing assign writes nothing, and earlier successes in the same branch are in log. undo removes exactly those from psi and inv, then pi[a] is deleted. On success the state is kept on purpose, and pi is returned.

  7. No wrong answer, so no example set. A returned π is a non-identity permutation that passes (i) and (ii). None means a complete search found none. The function can raise an exception instead of answering (gap 1).

  Gaps, most serious first

  None of these affects correctness.

  1. scripts/pinning.py:221–246, recursion depth. rec uses one stack frame per element of free, so about 1,000 such elements would raise RecursionError at Python's default limit. Running the script raises the limit (line 511), but importing is_pinned does not. Fix: document this, or make the search iterative.
  2. drafts/2026-12-14-non-pinned.md:102, H_E versus G_E. The proved half is stated for φ in H_E, but the pinning draft (line 57) uses it for every φ in G_E. This is fine because the other factor in Lemma 4 fixes D pointwise. Fix: add that sentence, and say in the conclusion (line 109) that it covers orbits on D as well as on primes.
  3. drafts/2026-12-14-pinning.md:57, unstated steps. The proof does not say that finiteness makes ψ bijective (so ψ⁻¹ exists), or that φ(D) = D. Fix: one sentence for each.
  4. drafts/2026-12-14-pinning.md:57, citation. Lemma 3 gives only the v_2 part of the signature. The odd pattern also needs the fact that σ permutes the odd primes. Fix: say so.

  Optional cleanup in pinning.py: the checks at lines 203–206 are redundant (colour already records membership in E, and pi[x] being set implies psi[x] is set), and the local D at line 175 is unused.

  What I could not check

  - The reported agreement with refine.solve and brute.py, since I ran nothing and did not open the tests or results.
  - That sympy.factorint is correct, which the code relies on.
  - Running time: the search can be exponential in the worst case.

  Scope: I opened pinning.py, refine.py and both drafts in full, and the note up to line 160, so I saw more than the sections you listed. The verdicts rest only on the listed parts, apart from line 511 in gap 1.
