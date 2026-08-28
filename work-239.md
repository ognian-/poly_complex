# Work 239 — Two carriers meet at coherent fibered descent

Status: complete.

Date: 2026-08-28.

Tenth work of the Coherent Fibered Descent campaign.

## 1. The intersection is exact and narrower than either carrier

The full lazy factor candidate and full lazy EML/branch candidate have
different rank profiles and different local constructions. Nevertheless both
realize the same chain-level pattern:

1. two corrected squares paste with `Q21 = Q2 R1 + S2 Q1`;
2. a separately supplied direct correction differs by `dH - Hd`;
3. `N_Q = [[R,0],[-Q,S]]` gives an exact homotopy-fiber map;
4. direct and pasted fiber maps differ by the boundary of the lifted `H`;
5. rectangular coefficient transport commutes with pasting, `N_Q`, and `H`;
6. closed sparse `Q`/provenance/`H` observations commute with coefficient
   transport, intersections, and compatible unions.

This shared signature is the candidate **coherent fibered descent** law.

## 2. Rectangularity is load-bearing

For each carrier the panel uses

```text
u : Z -> Z^2,       u = [1,1]^T,
v : Z^2 -> Z,       v = [2,-1],
vu = id_Z.
```

Lifting the first child along `u` and the second along `v`, then pasting,
equals lifting the pasted square along `vu`. The corresponding fiber maps
compose strictly. Independently, lifting direct and pasted corrections along
`u` transports `H` to `H tensor u`; both the correction boundary and the
fiber homotopy remain exact. No invertibility of `u` is used.

## 3. Descent stays virtual

For the four closed observations `{0,1}`, `{1,2}`, `{1}`, and `{0,1,2}` in an
ambient family of size `10^12`, both carriers satisfy exact meet/join laws for
the normalized support roles `Q`, child provenance, and `H`. Applying `u`
before or after restriction gives the same support, and compatible unions are
unique. A deliberately conflicting overlap is rejected. No ambient index is
enumerated.

## 4. The differences are retained

The common chain law does not turn factorization into EML:

- factor data still requires its factor/ETP proof boundary and uses a
  requested-block contractible thickening;
- EML data still requires logarithm domains, sheet lifts, simultaneous deck
  transport, and exclusion of the discriminant, and obtains `H` from a
  rank-skipped branch filler;
- neither local construction is declared canonical or ontological;
- `H` is supplied proof data, not inferred from `Q`;
- four observations are recurrence evidence, not a generic descent theorem.

The result is therefore a clean promotion candidate for the preregistered
tournament: a common operation on typed complexes, with carrier meaning kept
at the boundary.
