# Independent GAP computation of H_E for finite E (cross-check for C15-C17).
# Shares no code with the Python solvers. Uses only the definition:
#   sigma in H_E  iff  phi_sigma(E) = E and phi_sigma(a+b) = phi_sigma(a) + phi_sigma(b)
#   for all a, b in E, with sigma ranging over Sym(P(E)), P(E) = primes dividing
#   D = E u (E+E) (Lemma 4). Lemma 3 (2 is fixed) is NOT assumed.
# Usage: gap -q -A cross_check.g </dev/null   (prints one JSON object per line;
#   run via ../gap_cross_check.py, which records the commit and writes results/)
LoadPackage("smallgrp");
SizeScreen([4096, 24]);

PrimesOf := d -> Filtered(Set(FactorsInt(d)), p -> p > 1);

HE := function(E)
  local sums, D, P, n, K, enc, gens, G, encE, encS, cand, phi, ok, H, Hgens, onP;
  E := Set(E);
  sums := Set(Flat(List(E, a -> List(E, b -> a + b))));
  D := Union(E, sums);
  P := Set(Flat(List(D, PrimesOf)));
  n := Length(P);
  K := Maximum(List(D, d -> Maximum(Concatenation([1], List(PrimesOf(d), p -> PValuation(d, p))))));
  # point (i, k) <-> (k-1)*n + i : prime P[i] with exponent exactly k
  enc := d -> Set(List(PrimesOf(d), p -> (PValuation(d, p) - 1) * n + Position(P, p)));
  # Sym(P) acting diagonally on the K exponent layers
  gens := List(GeneratorsOfGroup(SymmetricGroup(n)),
               g -> PermList(Concatenation(List([0 .. K-1], k -> List([1 .. n], i -> k*n + i^g)))));
  G := Group(gens, ());
  encE := Set(List(E, enc));
  encS := Set(List(sums, enc));
  # necessary conditions via partition backtrack: phi(E) = E and phi(E+E) = E+E
  cand := Stabilizer(G, encE, OnSetsSets);
  cand := Stabilizer(cand, encS, OnSetsSets);
  if Size(cand) > 10^6 then Error("candidate group too large: ", Size(cand)); fi;
  # exact filter: phi_sigma on integers, checked by arithmetic
  phi := function(g, d)
    return Product(List(PrimesOf(d), p -> P[Position(P, p)^g]^PValuation(d, p)), 1);
  end;
  ok := g -> Set(List(E, a -> phi(g, a))) = E and
             ForAll(E, a -> ForAll(E, b -> phi(g, a + b) = phi(g, a) + phi(g, b)));
  H := Filtered(Elements(cand), ok);
  # restrict to the primes: action on layer 1 only
  onP := g -> PermList(List([1 .. n], i -> i^g));
  Hgens := List(H, onP);
  return rec(E := E, P := P, cand := Size(cand), H := Group(Hgens, ()), Hlist := Hgens);
end;

Report := function(E)
  local r, G, orbs, t;
  t := Runtime();
  r := HE(E);
  G := r.H;
  orbs := Filtered(List(Orbits(G, [1 .. Length(r.P)]), o -> List(o, i -> r.P[i])), o -> Length(o) > 1);
  Print("{\"E\": ", r.E, ", \"order\": ", Size(G), ", \"elements_found\": ", Length(Set(r.Hlist)),
        ", \"candidates\": ", r.cand,
        ", \"id\": ", IdGroup(G), ", \"structure\": \"", StructureDescription(G), "\"",
        ", \"orbits\": ", List(orbs, SortedList),
        ", \"orbit_actions\": [", JoinStringsWithSeparator(List(orbs, o ->
            Concatenation("\"", StructureDescription(Action(G, List(o, p -> Position(r.P, p)))), "\"")), ", "), "]",
        ", \"elements\": ", List(r.Hlist, g -> Filtered(List([1 .. Length(r.P)], i -> [r.P[i], r.P[i^g]]), x -> x[1] <> x[2])),
        ", \"gap_version\": \"", GAPInfo.Version, "\"",
        ", \"ms\": ", Runtime() - t, "}\n");
end;

for Eset in [[3], [3, 5], [5, 6, 7], [21, 55], [3, 7, 19],
          [99, 147, 847], [147, 2527, 10051, 207],
          [13467, 4920547, 36500719, 1850047, 639]] do
  Report(Eset);
od;
QUIT;
