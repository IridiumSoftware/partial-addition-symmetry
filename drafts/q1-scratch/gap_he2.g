# Faster independent GAP check of H_E for the C33 sets (definition only, no shared code with Python).
# Same exact filter as scripts/gap/cross_check.g; the candidate group starts from the product of
# symmetric groups on prime-signature classes, a necessary condition. Usage: gap -q -A gap_he2.g </dev/null
# Z/6 takes about 7 minutes (GAP 4.16.1).
LoadPackage("smallgrp");
SizeScreen([4096, 24]);
PrimesOf := d -> Filtered(Set(FactorsInt(d)), p -> p > 1);
# Faster variant of HE: same exact filter, but the candidate group starts from the product of
# symmetric groups on prime-signature classes (a necessary condition: phi maps D onto D,
# preserving exponents and membership in E), before the set-of-sets stabilizers.
HE2 := function(E)
  local sums, D, P, n, K, enc, sig, classes, base, gens, lift, G, encE, encS, cand, phi, ok, H, onP;
  E := Set(E);
  sums := Set(Flat(List(E, a -> List(E, b -> a + b))));
  D := Union(E, sums);
  P := Set(Flat(List(D, PrimesOf)));
  n := Length(P);
  K := Maximum(List(D, d -> Maximum(Concatenation([1], List(PrimesOf(d), p -> PValuation(d, p))))));
  enc := d -> Set(List(PrimesOf(d), p -> (PValuation(d, p) - 1) * n + Position(P, p)));
  sig := p -> SortedList(List(Filtered(D, d -> d mod p = 0), d -> [PValuation(d, p), d in E, d in sums]));
  classes := List(Set(List(P, sig)), s -> Filtered([1 .. n], i -> sig(P[i]) = s));
  base := DirectProduct(List(classes, c -> SymmetricGroup(c)));
  base := Group(Concatenation(List(classes, c -> GeneratorsOfGroup(SymmetricGroup(c)))), ());
  lift := g -> PermList(Concatenation(List([0 .. K-1], k -> List([1 .. n], i -> k*n + i^g))));
  G := Group(List(GeneratorsOfGroup(base), lift), ());
  encE := Set(List(E, enc));
  encS := Set(List(sums, enc));
  cand := Stabilizer(G, encE, OnSetsSets);
  cand := Stabilizer(cand, encS, OnSetsSets);
  phi := function(g, d)
    return Product(List(PrimesOf(d), p -> P[Position(P, p)^g]^PValuation(d, p)), 1);
  end;
  ok := g -> Set(List(E, a -> phi(g, a))) = E and
             ForAll(E, a -> ForAll(E, b -> phi(g, a + b) = phi(g, a) + phi(g, b)));
  H := Filtered(Elements(cand), ok);
  onP := g -> PermList(List([1 .. n], i -> i^g));
  return rec(E := E, P := P, cand := Size(cand), classes := List(classes, c -> List(c, i -> P[i])),
             H := Group(List(H, onP), ()), Hlist := List(H, onP));
end;
Report2 := function(E)
  local r, t;
  t := Runtime(); r := HE2(E);
  Print("{\"E\": ", r.E, ", \"order\": ", Size(r.H), ", \"elements_found\": ", Length(Set(r.Hlist)),
        ", \"candidates\": ", r.cand, ", \"id\": ", IdGroup(r.H), ", \"structure\": \"", StructureDescription(r.H), "\"",
        ", \"elements\": ", List(r.Hlist, g -> Filtered(List([1 .. Length(r.P)], i -> [r.P[i], r.P[i^g]]), x -> x[1] <> x[2])),
        ", \"gap_version\": \"", GAPInfo.Version, "\", \"ms\": ", Runtime() - t, "}\n");
end;
for Eset in [[3, 5], [13, 31, 61, 103], [101, 269, 953, 1021], [73, 113, 157, 677], [293, 1433, 1481, 2053, 2081], [283, 619, 751, 1051, 1663]] do
  Report2(Eset);
od;
QUIT;
