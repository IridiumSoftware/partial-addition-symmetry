# Exact H_E for a finite set E of primes, from the definition, by images of E.
# Same method as scripts/images.py, written separately in GAP (factoring by GAP's
# FactorsInt). phi permutes P (primes dividing E u (E+E)) and fixes 2; for a, b in E,
# phi(a) + phi(b) must factor over P with the exponent pattern of a + b. Enumerate
# injective maps E -> P meeting this for all pairs, derive phi on P from the
# factorizations (bijection propagation, then enumeration of any ambiguity), and
# keep the maps with phi(a + b) = phi(a) + phi(b) for every pair.
Fac := function(n) local c; c := Collected(FactorsInt(n)); return c; end;
Smooth := function(n, P)
  local f, q, e;
  f := [];
  for q in P do
    e := 0;
    while n mod q = 0 do n := n / q; e := e + 1; od;
    if e > 0 then Add(f, [q, e]); fi;
  od;
  if n = 1 then return f; else return fail; fi;
end;
ExpOf := function(f, q) local x; for x in f do if x[1] = q then return x[2]; fi; od; return 0; end;
HEimages := function(E)
  local pairs, sums, P, cands, out, recur, extend, check, ok, i, j;
  E := SSortedList(E);
  pairs := Combinations([1 .. Length(E)], 2);
  sums := List(pairs, p -> Fac(E[p[1]] + E[p[2]]));
  P := SSortedList(Concatenation([2], E, List(Concatenation(sums), x -> x[1])));

  ok := function(i, x, j, y)  # i < j, x = phi(E[i]), y = phi(E[j])
    local g, s, k;
    k := Position(pairs, [i, j]); s := sums[k];
    g := Smooth(x + y, P);
    if g = fail then return false; fi;
    return SortedList(List(g, t -> t[2])) = SortedList(List(s, t -> t[2])) and ExpOf(g, 2) = ExpOf(s, 2);
  end;
  check := function(phi, img)
    local k, v, t;
    for k in [1 .. Length(pairs)] do
      v := 1;
      for t in sums[k] do v := v * phi[Position(P, t[1])] ^ t[2]; od;
      if v <> img[pairs[k][1]] + img[pairs[k][2]] then return false; fi;
    od;
    return true;
  end;
  extend := function(img)
    local cand, k, g, t, changed, q, v, r, free, sols, choice, phi;
    cand := List(P, q -> Difference(P, [2]));
    cand[Position(P, 2)] := [2];
    for k in [1 .. Length(E)] do cand[Position(P, E[k])] := Intersection(cand[Position(P, E[k])], [img[k]]); od;
    for k in [1 .. Length(pairs)] do
      g := Smooth(img[pairs[k][1]] + img[pairs[k][2]], P);
      for t in sums[k] do
        q := Position(P, t[1]);
        cand[q] := Intersection(cand[q], List(Filtered(g, x -> x[2] = t[2]), x -> x[1]));
      od;
    od;
    changed := true;
    while changed do
      if ForAny(cand, c -> c = []) then return []; fi;
      changed := false;
      for q in [1 .. Length(P)] do
        if Length(cand[q]) = 1 then
          v := cand[q][1];
          for r in [1 .. Length(P)] do
            if r <> q and v in cand[r] then cand[r] := Difference(cand[r], [v]); changed := true; fi;
          od;
        fi;
      od;
    od;
    free := Filtered([1 .. Length(P)], q -> Length(cand[q]) > 1);
    sols := [];
    for choice in Cartesian(List(free, q -> cand[q])) do
      phi := List(cand, c -> c[1]);
      for k in [1 .. Length(free)] do phi[free[k]] := choice[k]; od;
      if Length(Set(phi)) = Length(P) and check(phi, img) then Add(sols, phi); fi;
    od;
    return sols;
  end;
  out := [];
  recur := function(i, img)
    local x;
    if i > Length(E) then Append(out, extend(img)); return; fi;
    for x in Difference(P, Concatenation([2], img)) do
      if ForAll([1 .. i - 1], j -> ok(j, img[j], i, x)) then recur(i + 1, Concatenation(img, [x])); fi;
    od;
  end;
  recur(1, []);
  return rec(P := P, phis := out);
end;
ReportImages := function(E)
  local r, t, G, perms;
  t := Runtime(); r := HEimages(E);
  perms := List(r.phis, phi -> PermList(List(phi, x -> Position(r.P, x))));
  G := Group(perms, ());
  Print("{\"E\": ", SSortedList(E), ", \"elements\": ", Length(r.phis), ", \"order\": ", Size(G),
        ", \"id\": ", IdGroup(G), ", \"structure\": \"", StructureDescription(G), "\", \"ms\": ", Runtime() - t, "}\n");
end;
for Eset in [[3, 5], [3, 7, 19], [13, 31, 61, 103], [101, 269, 953, 1021], [73, 113, 157, 677],
             [283, 619, 751, 1051, 1663], [293, 1433, 1481, 2053, 2081],
             [290759666074276174283792341737892724288909653, 808236296552674905360578854128396602196729997,
              1081149025818908335002220333587526417255928617, 1542130429328513025881786787847585599877479733,
              1896826763190068095379402200483474939025867029]] do
  ReportImages(Eset);
od;
QUIT;
