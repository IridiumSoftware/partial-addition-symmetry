# Source check: Hypothesis H, as used in C66 (2026-12-26)

Done by the working session, not by claim-reviewer. It closes the Hypothesis H part of finding G2 in reviews/2026-12-25-C65-C66-integration.md. That file is unchanged.

**Result:** the note states Hypothesis H correctly. C66's claim and tier do not change.

## Sources read

Read as page scans (they have no text layer), from the links on EuDML:

- A. Schinzel, W. Sierpiński, *Sur certaines hypothèses concernant les nombres premiers*, Acta Arith. 4 (1958), 185–208: pp. 185–189 only. https://eudml.org/doc/206115
- *Remarque concernant le travail de A. Schinzel et W. Sierpiński…*, Acta Arith. 5 (1959), 259: the whole note (one page). https://eudml.org/doc/206406

## Statement

H₀ in its corrected form (1959):

> H₀. s étant un nombre naturel et f₁(x), f₂(x), …, f_s(x) des polynômes irréductibles en x à coefficients entiers, où le coefficient de la plus haute puissance de x est positif, et satisfaisant à la condition
>
> S. Il n'existe aucun entier > 1 qui divise le produit f₁(x)f₂(x)…f_s(x) quel que soit l'entier x,
>
> alors il existe au moins un nombre naturel x pour lequel les nombres f₁(x), f₂(x), …, f_s(x) sont tous premiers.

H (1958, p. 188):

> H. s étant un nombre naturel et f₁(x), f₂(x), …, f_s(x) des polynômes en x satisfaisant aux conditions de l'hypothèse H₀, il existe une infinité de nombres naturels x pour lesquels les nombres f₁(x), f₂(x), …, f_s(x) sont premiers.

The paper shows on the same page that H₀ and H are equivalent.

The 1958 text of H₀ leaves out "irréductibles", and H takes its conditions from H₀. Without the word H is false: (x + 1)² satisfies the printed conditions and is never prime. So the correction has to be cited with the paper.

## Comparison with the note

- Polynomials: same conditions, after the correction.
- Fixed divisor: the note says that no prime divides the product for every t; the source says no integer > 1. These are equivalent, since an integer > 1 has a prime factor.
- Conclusion: same (infinitely many positive integers).
- Irreducible over ℚ or over ℤ: this makes no difference for C66. The certificate checks irreducibility over ℚ and content 1, which together give irreducibility in ℤ[t].

## Still open from G2

Tinhofer and Ramana–Scheinerman–Ullman (colour refinement and fractional isomorphism) are still cited from memory in the note, with no References entries and no Open checks rows.
