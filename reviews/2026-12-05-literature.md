# Literature check, 2026-12-05

Scope: the LITERATURE rows of `claims.md` (C1, C11, C12, C13, C21). Each source was read at the URL given, or as text extracted locally from the PDF downloaded from that URL. "Primary" means the cited paper itself. "Secondary" means a later paper or survey that describes it.

## Summary

| ID | What was checked | Source read | Result |
| --- | --- | --- | --- |
| C1 | Aut(ℕ⁺, ·) ≅ Sym(P) | none | Not checked: no citation found yet |
| C11 | Lengyel's valuation formula | Primary | Confirmed; one small gap in the note |
| C12 | Chen–Chen, odd primes | Primary | Confirmed |
| C13 | Primes − 1 | Primary (Park 2020) | Confirmed |
| C13 | Primes (Spiro 1992) | Secondary (Chen–Chen; Park 2020) | Consistent; primary not read |
| C13 | Triangular numbers (Chung–Phong 1999) | Secondary (Park 2017) | Consistent; primary not read |
| C13 | Squares (Chung 1996) | Secondary (Park 2016) | Consistent, and a two-term result; primary not read |
| C21 | Base 2: 7/24 | Secondary (Moree survey, citing Hasse 1966) | Confirmed |
| C21 | Base 10: 1/3 | Secondary (Moree survey) | Confirmed |
| C21 | Bases 3, 5, 6 and several generators | Own field-degree count; Pappalardi not reached | Numerics match the count; literature comparison still open |

## C11: Lengyel (1995)

Source: [Fibonacci Quarterly 33(3), 234–239](https://www.fq.math.ca/Scanned/33-3/lengyel.pdf). This is a scan, and the text was extracted with `pdftotext`. The display formulas came out partly garbled, so the statement below was read from the garbled formula together with the proof text.

- **§3, Theorem (p. 236).** For p ≠ 2, 5: v_p(F_n) = v_p(n) + e(p) if n(p) divides n, and 0 otherwise. Here n(p) is the rank of apparition and e(p) = v_p(F_{n(p)}). The proof ends with v_p(F_{c·n(p)·p^a}) = e(p) + a for p not dividing c.
- **Lemma 1 (p. 235).** v_5(F_n) = v_5(n).
- **Comparison with the note.** The note's formula v_p(F_(zk)) = v_p(F_z) + v_p(k) for odd p ≠ 5 agrees, since p does not divide z(p).
- **Small gap in the note (Fibonacci paragraph).** The separation argument covers only odd p ≠ 5. It never says that 2 and 5 are each alone in their rank class (rank 3 with F_3 = 2, and rank 5 with F_5 = 5).
- **Advice.** A human should glance at the scanned p. 236 to confirm the formula, because of the garbled extraction.

## C12: Chen and Chen (2010)

Source: [Publ. Math. Debrecen 76(4), 425–430](https://publi.math.unideb.hu/paper/1460/download/10_5486_PMD_2010_4417.pdf), read in full.

- **Theorem 1 (p. 426), verbatim.** "Let f be a multiplicative function such that there exists an odd prime p0 at which f does not vanish. If f(p) + f(q) = f(p + q) for all odd primes p, q, then either f = g1 or f = g2."
- **Definitions (p. 425).** g1(n) = n; g2(n) = 1 for odd n and g2(n) = 2 for even n.
- **Why this gives a trivial G_E for the odd primes:**
  - every φ_σ is multiplicative and nonzero at every prime;
  - p = q is not excluded;
  - g2 is not a φ_σ, since g2(3) = 1 is not a prime.
- **Comparison with the note.** The note's table row and its related-work row match this.

## C13: transfer rows

The binary equation is f(a + b) = f(a) + f(b) for a, b ∈ E. The 2026-12-05 Transfer wording requires a result about exactly this equation.

- **Primes − 1** ([Park, arXiv:1708.03037](https://arxiv.org/abs/1708.03037)). The abstract says a multiplicative f with f(a + b) = f(a) + f(b) for a, b ∈ PRIMES − 1 is the identity. That is a two-term result for all multiplicative functions, so it transfers.
- **Primes** (Spiro, J. Number Theory 42 (1992), 232–246).
  - Chen–Chen (p. 425) and Park 2020 (introduction) give the same statement: the primes are an AU set for {f multiplicative, f(p0) ≠ 0 for some prime p0}.
  - Every φ_σ is in that class, so it transfers.
  - Spiro's paper itself was not read.
- **Triangular numbers** (Chung and Phong, Publ. Math. Debrecen 55 (1999), 237–243).
  - [Park, arXiv:1710.04798](https://arxiv.org/abs/1710.04798) says Chung and Phong showed that the positive triangular and tetrahedral numbers are AU sets for multiplicative functions (k = 2). Park's own result extends this to k ≥ 3.
  - The primary source was not read.
  - The note gives this paper's title as "k-additive uniqueness of triangular numbers". arXiv lists it as "Multiplicative functions which are additive on triangular numbers".
- **Squares** (Chung, Math. Slovaca 46 (1996), 165–171).
  - [Park, arXiv:1612.00897](https://arxiv.org/abs/1612.00897), introduction: "Chung classified all multiplicative functions which are 2-additive on positive squares." Park then says that for completely multiplicative nonnegative functions, the positive squares are a 2-additive uniqueness set, but not for all multiplicative functions.
  - Every φ_σ is completely multiplicative and nonnegative, so the two-term result transfers.
  - Chung's paper itself was not read.

**Correction to `reviews/2026-12-04.md`.** Its C9 note says the squares row "rests on Park 2016, which gives AU only for k ≥ 3". That is true for all multiplicative functions, but the row uses the narrower completely multiplicative, nonnegative class. For that class Park states a two-term result. So the squares row is consistent with the new Transfer wording, pending Chung's paper.

## C21: free shares

Sources:
- [Moree, "Artin's primitive root conjecture – a survey", arXiv:math/0412262](https://arxiv.org/abs/math/0412262), §9.2 and §9.4.3;
- Pappalardi (Math. Comp. 84 (2015)), not reached: the AMS page returned 403 and no arXiv copy was found.

What the survey gives:
- **g = 2.** §9.2 computes the density of primes with odd ord_p(2) from field degrees: (1/2 − 1/4) + (1/8 − 1/8) + Σ_{j≥3} (4/4^j − 2/4^j) = 7/24. It credits Hasse (1966) with the Dirichlet-density version. §9.4.3 gives 17/24 for the even-order primes.
  - The survey labels 7/24 as the density of prime divisors of {2^k + 1}. By its own equivalence, those are the even-order primes. Its sum is the odd-order density, which is what the note uses.
- **g = 10.** "the primes p such that the period of the decimal expansion of 1/p is even have density 2/3". So the odd-order share is 1/3.

Extending the survey's method:
- The same field-degree count works for any multiplicatively independent positive generators. The only entanglement is √2 ∈ Q(ζ_8).
- Generators without 2 give 1/(2^(k+1) − 1).
- Generators including 2 give 2^−(k+1) + 2x³/(1 − x), with x = 2^−(k+1).
- This is my own derivation, not checked against Pappalardi.

| Base set | Share below 10⁶ | Field-degree count |
| --- | --- | --- |
| {2} | 0.2923 | 7/24 = 0.2917 |
| {3} | 0.3338 | 1/3 |
| {5} | 0.3338 | 1/3 |
| {6} | 0.3333 | 1/3 |
| {10} | 0.3334 | 1/3 |
| {2, 3} | 0.1298 | 0.1295 |
| {2, 3, 5} | 0.0634 | 0.0630 |
| {2, 3, 5, 7} | 0.0314 | 0.0313 |

## C1

Not checked in this session. The fact has a two-line proof: an automorphism of (ℕ⁺, ·) fixes 1, maps irreducibles (the primes) onto primes, and is determined by those images. A citation or that proof in the note would close the row.

## Proposed note edits

1. **Fibonacci paragraph.** After "Hence G_E is trivial", add: "The primes 2 and 5 are alone in their rank classes, since F_3 = 2 and F_5 = 5."
2. **References.** Change Park (2017) to: Park, P.-S. (2017). Multiplicative functions which are additive on triangular numbers. arXiv:1710.04798.
3. **Related work, Park 2016 row.** Change the result to: "Not AU for sums of two over all multiplicative functions (Chung); AU for sums of two over completely multiplicative nonnegative functions; AU for sums of k ≥ 3".
4. **Setup (C1), optional.** Add the two-line proof, or a textbook citation.

## C1 proof review (after the move to PROOF)

A fresh-context, read-only review ran with the claim-reviewer instructions (general-purpose agent, as on 2026-12-04). It reviewed C1 against the note at `448f6e1`, Setup section, line 27. It was checked by hand against the note.

- **Verdict: sound.** φ_σ is well defined by unique factorization. An automorphism fixes 1 and preserves irreducibility, since irreducibility is defined from · alone, so it maps the primes onto the primes. Unique factorization then determines it from those images. Nothing depends on E or on the prime 2.
- **Steps left implicit, none affecting correctness:**
  - φ and φ⁻¹ preserve irreducibility;
  - φ_σ has inverse φ_{σ⁻¹};
  - φ_σ φ_τ = φ_{στ}.
- **Optional note edit.** After "determined by those images", add: "(irreducibility is defined from · alone, so φ and φ⁻¹ preserve it; φ_σ has inverse φ_{σ⁻¹}, and φ_σ φ_τ = φ_{στ})". Not applied.
- **Tier.** PROOF is honest. Ledger: reviewed; human read pending.

## C13 primary sources (supplied by the author, 2026-12-05)

Read as text extracted with `pdftotext` from PDFs the author downloaded. The PDFs themselves are not committed.

- **Spiro, J. Number Theory 42 (1992), 232–246.**
  - Theorem 1, p. 233: "Let f(n) be a multiplicative function such that there exists a prime p0 at which f does not vanish. If f(p)+f(q)=f(p+q) for all primes p, q, then f(n) = n for all n."
  - The definition of an additive uniqueness set (p. 232) is the two-term equation with m, n ∈ E.
  - Every φ_σ is multiplicative and nonzero at every prime, so the transfer applies. **Confirmed.**
- **Chung and Phong, Publ. Math. Debrecen 55 (1999), 237–243.**
  - Theorem 1, p. 238: if f ∈ M (complex-valued multiplicative, f(1) = 1) satisfies f(t_n + t_m) = f(t_n) + f(t_m) for all n, m, then f(n) = n, where t_n = n(n+1)/2.
  - Theorem 2 gives the same for the tetrahedral numbers.
  - Every φ_σ is in M, so the transfer applies. **Confirmed.**
- **Chung, Math. Slovaca 46 (1996), 165–171.**
  - Corollary, p. 166: a completely multiplicative f ≢ 0 satisfies f(m² + n²) = f(m²) + f(n²) for all positive m, n if and only if f(2) = 2, f(p) = p for every prime p ≡ 1 (mod 4), and f(q) = q or f(q) = −q for every prime q ≡ 3 (mod 4).
  - So the squares are **not** an AU set for all completely multiplicative functions: the sign at primes q ≡ 3 (mod 4) is free. Requiring nonnegative values forces f = id, which is Park's statement.
  - Every φ_σ is completely multiplicative with positive values, so φ_σ additive on the squares forces σ = id. **Confirmed.**
  - Chung's Theorem, same page, gives a second family of multiplicative solutions (E′-1 to E′-3). That is why the squares are not an AU set for all multiplicative functions, as the note's related-work table says.
- **Park 2020** (primes − 1): confirmed earlier today.

C13 is now confirmed in all four primary sources. Pappalardi (C21, C26) is still unread.

### Proposed note edits

1. **Open checks.** Delete the row "Primes, triangular numbers and squares give a trivial G_E". Change "seven checks" to "six checks".
2. **Examples table, Squares row, Reason.** Replace "(as stated by Park)" with a direct citation: "Transfer: Chung (1996), Corollary: a completely multiplicative solution has f(q) = ±q for q ≡ 3 mod 4, so the only nonnegative one is the identity".
3. **Related work, Chung–Phong row.** Drop "(via Park)" and point the link at the paper itself. The PDF's file name suggests DOI 10.5486/PMD.1999.1950; that DOI has not been checked to resolve.
4. **References.** Add Chung, P. V. (1996). Multiplicative functions satisfying the equation f(m² + n²) = f(m²) + f(n²). *Math. Slovaca* 46, 165–171. The note cites it but has no entry for it.

## Lengyel p. 236, human check (2026-12-05)

The author checked the scanned p. 236 and confirmed the §3 Theorem as recorded above: for p ≠ 2, 5, v_p(F_n) = v_p(n) + e(p) when n(p) ∣ n, and 0 otherwise. This closes the request, made in the C11 section above, for a human look at the scanned page.

## C25: Maurin (1997), 2026-12-05

Source: the publisher's page (Cambridge Core, *J. Symbolic Logic* 62(1), March 1997, 123–130, DOI 10.2307/2275735). Only the abstract is visible there. The full text is paywalled and was not read.

What the abstract says:
- The structure is "the positive integers equipped with multiplication", with "the usual order restricted to the prime numbers" added to the language.
- Its first-order theory "remains decidable".
- The complexity is a tower of exponentials of height O(n).

What the note uses (lines 21, 180, 184, 216), and where each part comes from:
- **Decidable.** Matches the abstract.
- **Rigid.** This is the note's own argument, not Maurin's. The primes are definable from ·, so an automorphism permutes them while preserving <_P. The primes have order type ω, so the only order-preserving bijection of them is the identity, and multiplicativity then fixes every element.
- **Cannot define +.** Also the note's own argument, from a standard fact: Th(ℕ⁺, +, ·) is undecidable. If + were definable, that theory would reduce to Maurin's decidable one.
- **Universe.** The note writes (ℕ, ·, <_P), but Maurin's universe is ℕ⁺, the same as the note's own G_E. This is only notation, but the note could write ℕ⁺ to match.

Verdict: the abstract states everything the note takes from Maurin. The theorem statement in the full text was not seen. The Bès–Richard sentence at line 184 is a separate citation and was not checked here.

C25 closed in the note on the strength of the abstract (author's decision, 2026-12-05). The note now writes ℕ⁺ for Maurin's universe, and the reference carries the DOI.

## C21 and C26: Pappalardi (2015) and Moree–Sury (2007), 2026-12-05

**Pappalardi**, "Divisibility of reduction in groups of rational numbers", *Math. Comp.* 84 (2015), 385–407. The author downloaded the PDF, and it was read with `pdftotext`. Display formulas came out partly garbled; the PARI code and the tables came out clean.

- **Theorem 1 (p. 386).** For a finitely generated Γ ⊂ Q* and any m ∈ ℕ, the count of p ≤ x with p ∉ Supp Γ and m ∣ ord_p(Γ) is asymptotic to δ_Γ,m · x/log x. Here δ_Γ,m is given by a sum over field degrees [Q(ζ_nd, Γ^(1/γ)) : Q]. This is what the note's Prior work sentence says.
- **Link to the free share.** A prime p not dividing any base is free exactly when every base has odd order mod p, that is when ord_p(Γ) is odd. So the free share is 1 − δ_Γ,2.
- **Introduction (p. 385).** Even-order densities: ⟨2⟩ 17/24 (Hasse), ⟨3⟩ 2/3, ⟨2, 3⟩ 195/224, ⟨3, 5⟩ 6/7.
- **§8 (pp. 402–403).** PARI code `rho(m, q)` gives δ for Γ generated by the distinct primes dividing q. Two tables give it for Γ = ⟨2, …, p_r⟩ and ⟨3, …, p_(r+1)⟩, r ≤ 7, m ≤ 16.
- **Comparison.** `rho` was ported to exact fractions (`pappalardi_rho` in the tests). For m = 2 it agrees exactly with my field-degree formulas (with 2: 2^−(k+1) + 2x³/(1 − x), x = 2^−(k+1); without 2: 1/(2^(k+1) − 1)) for every r ≤ 7, both families. It reproduces the four introduction values and the m = 2 table row. `test_C21_field_degree_count_matches_pappalardi` asserts all of this.
- **Shares in the note.** {2}: 7/24; {3}, {5}: 1/3; {2, 3}: 29/224 ≈ 0.1295; {2, 3, 5}: 121/1920 ≈ 0.0630; {2, 3, 5, 7}: 497/15872 ≈ 0.0313. All match the computed shares below 10⁶.
- **Bases 6 and 10** are not prime-generated, so `rho` does not apply. Remark 4 (p. 387) covers a single generator a = b^h with b = a₁a₂², a₁ squarefree. When [2, a₁] ∤ m, its value for m = 2, h = 1 reads (1/2)·(4/3) = 2/3, so the free share is 1/3. That case applies to a₁ = 6 and a₁ = 10. The display is partly garbled, but the value agrees with the field-degree count, and for 10 with Moree's survey.

**Moree and Sury**, "Primes in a prescribed arithmetic progression dividing the sequence {a^k + b^k}", arXiv:math/0703925; *Int. J. Number Theory* 5 (2009), 641–665 (journal details from the arXiv page). The arXiv PDF was read with `pdftotext`.

- **§2, p. 4.** "if p ∤ ab, then p|S_a,b if and only if ord_p(r) is even", where r = a/b and S_a,b = {a^k + b^k}. This is the note's divisibility step, stated as an easy observation.
- **Theorem 3.** The density δ_a,b(c, d) of primes p ≡ c (mod d) dividing some a^k + b^k exists, and it is given as a sum over field degrees.
- **Comparison.** The note's sentence on Moree–Sury (Prior work) matches. The note's reference now also gives the journal details.

Both Open checks rows (free shares; divisibility step classical) were removed from the note. One open check remains: the MathSciNet / zbMATH prior-art search (C28).

## C21: Hasse (1966), 2026-12-06

The reference is Hasse, *Math. Ann.* 166(1) (1966), 19–23, DOI 10.1007/BF01361432, confirmed in Crossref. The original was not read: no accessible copy was found. The density 7/24 rests on Moree's survey and Pappalardi (2015), which agree with each other and with the computation. So the v0.4-review, v0.5-review and v0.6-review checklists overstate step 5: Hasse was not checked in the primary source.
