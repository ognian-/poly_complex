# Work 175 — naturality, translated anchors, and choice-dependent retractions

Status: complete.

Date: 2026-08-27.

Seventh work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 175 finds a coherent natural core across the route, native-cell, and
staircase representations.  On every released occurrence relabelling,
singleton insertion, and factor coordinate permutation, the literal route
paths and source witnesses travel correctly; the induced signed native and
simplicial maps are chain maps; and staircase subdivision commutes with them.

The main new distinction is

\[
\boxed{
\text{the staircase subdivision is natural, while a chosen Smith retraction
need not be.}
}
\tag{175.1}
\]

The Work-173 retraction happens to commute with all three singleton insertions,
but fails 79 of 119 occurrence-permutation squares and 92 of 120 factor-
permutation squares.  This is not a defect in the carrier or its subdivision.
It locates noncanonicity in the selected deformation-retraction coordinates.

Affine factor translations expose a second precise boundary.  Normalization
commutes with translation only when the target section is translated as well.
Holding the zero section fixed fails for every one of the 80 nonzero vectors
in \((\mathbb Z/3)^4\).

## 2. Occurrence/partition naturality

For \(m=1,2,3,4\), the Work-138 signed isomorphism

\[
A_m:C_*^{\mathrm{occ}}(P_m)\longrightarrow
C_*^{\mathrm{forest}}(P_m)
\tag{175.2}
\]

was checked in all ten degrees.  It intertwines all released relabellings and
all three singleton insertions:

\[
A_m\rho_\sigma=\rho_\sigma A_m,
\qquad
A_{m+1}\iota_m=\iota_m A_m.
\tag{175.3}
\]

| check | cases | failures |
|---|---:|---:|
| adapter chain squares | 6 | 0 |
| relabelling squares | 119 | 0 |
| singleton squares | 6 | 0 |
| route endpoint/terminal-partition comparisons | 229 | 0 |
| source-witness/adapter-column comparisons | 229 | 0 |

The terminal partition is computed independently on the two sides: execute
all occurrence proposals, or contract every edge of the corresponding forest.
The source witness is also transported explicitly, rather than inferred from
the common endpoint.

This does **not** construct an independent partition-forest route complex.
There are four transported partition staircases, one in each released arity.

## 3. Relabelling acts on every literal layer

The 33 permutations in

\[
S_1\sqcup S_2\sqcup S_3\sqcup S_4
\tag{175.4}
\]

act on the occurrence cells, route paths, source witnesses, endpoint fibers,
and staircase simplices.  Exhaustive results are:

| layer | checks | failures |
|---|---:|---:|
| native chain squares | 86 | 0 |
| route occurrences | 5,101 | 0 |
| simplicial chain squares | 86 | 0 |
| subdivision naturality | 119 | 0 |
| endpoint/source Čech partitions | 66 | 0 |

Route orientation transforms by the determinant sign of the relabelled
proposal word.  Erasing those signs breaks 51 of the 86 positive-degree chain
squares.  This is a direct control against treating orientation as optional
metadata.

For the chosen Work-173 retraction \(R\), however,

\[
\rho_\sigma R\ne R\,\widetilde\rho_\sigma
\tag{175.5}
\]

in 79 of 119 degree/permutation cases.  The aggregate residual has rank sum
1,253 and 8,177 nonzero entries.  Equation (175.5) records choice dependence;
it does not weaken the exact naturality of the subdivision map \(T\).

## 4. Singleton insertion is stronger than expected

For

\[
P_1\hookrightarrow P_2\hookrightarrow P_3\hookrightarrow P_4,
\tag{175.6}
\]

18 native cells and 21 route occurrences insert literally.  The new occurrence
remains a singleton throughout each path.  All source witnesses, endpoints,
native chain maps, simplicial chain maps, and subdivision squares agree.

Unlike arbitrary relabelling, singleton insertion also commutes with the
selected Smith retractions in all six degrees tested:

| singleton layer | checks | failures |
|---|---:|---:|
| native chain squares | 3 | 0 |
| route paths and witnesses | 21 | 0 |
| simplicial chain squares | 3 | 0 |
| subdivision squares | 6 | 0 |
| retraction squares | 6 | 0 |

This finite positive result is retained without promoting the retraction to a
general natural construction.

## 5. Factor reindexing

All 24 coordinate permutations of the Work-170 factor \(Q_4\) fixture were
applied to native faces, staircase simplices, route orders, displayed states,
released values, and source-witness tokens.

| factor layer | checks | failures |
|---|---:|---:|
| native chain squares | 96 | 0 |
| route reindexings | 576 | 0 |
| simplicial chain squares | 96 | 0 |
| subdivision squares | 120 | 0 |

Each route is compared with a literal coordinate-reindexed target fixture,
not merely with another ordering in the unchanged source fixture.

Again the chosen retraction is the exceptional layer: 92 of its 120 squares
fail, with aggregate residual rank 850 and 6,238 nonzero entries.  A
nonbijective coordinate map is not admitted as reindexing.

## 6. Translation requires a translated anchor

Write a factor coordinate as \((b,d)\), with base \(b\) and defect
\(d\in\mathbb Z/3\).  The normalization route replaces a pending defect by
the section value zero.  Translating by \(v\) gives

\[
(b,d+v)\longrightarrow(b,v),
\tag{175.7}
\]

not \((b,d+v)\to(b,0)\).  This translated-anchor square was checked for all
81 vectors in \((\mathbb Z/3)^4\):

| check | cases | failures |
|---|---:|---:|
| corners | 1,296 | 0 |
| monotone routes | 1,944 | 0 |
| released base values | 1,296 | 0 |

The fixed-zero-anchor control fails for exactly the 80 nonzero translations.
Thus translation covariance belongs to the pair “map plus section,” not to a
bare normalization map with an immutable origin.

## 7. Neighboring colored maps

For the fine, coarse, and neutral \(P_4\) carriers, the native triangle

\[
F_{cn}F_{fc}=F_{fn}
\tag{175.8}
\]

commutes in all four degrees.  Transporting each arrow to the staircase model
by

\[
\widetilde F=T_{\mathrm{target}}F R_{\mathrm{source}}
\tag{175.9}
\]

preserves both composition and the subdivision square in all four degrees.
The Work-149 order-two connecting representative remains natural.

Work 160's asymmetry remains visible: fine-to-coarse has an integral chain
section, while neither colored-to-neutral arrow does.  The unsigned control
fails in two positive degrees, and the endpoint-wrong lineage map remains
ill-typed.  Equation (175.9) gives transported chain maps, not direct maps of
simplicial basis tokens.

## 8. Independent reconstruction

The clean reviewer imports no Work-175 production code.  It directly:

- enumerates proposal orders and relabelled occurrence paths;
- contracts adapter forests with an independent union-find;
- rebuilds signed and unsigned native chain squares;
- inserts singleton occurrences and compares their paths;
- constructs reindexed factor paths from inverse coordinate maps; and
- recomputes all translated-anchor paths from the seed defects.

It independently obtains the tuples

```text
occurrence  (229,0,0,33,86,0,5101,0,0,0,0,86,51)
singleton   (18,3,0,21,0,0)
factor      (576,0,0,81,1296,0,1944,0,1296,0,80)
```

and all 19 public comparisons agree.

| review layer | digest |
|---|---|
| clean | 1da6c189e85db06ff1319a0d5725efa37c46695de9ad9733f6bd22cfed49ddec |
| public | 7ee9648dd669812572eb3d67ad6823c56dc51c15eb617890bf5aad15ebe02853 |
| combined | 20c0a9ced68243528dd6944f05069421e8a84201d46ecc435d641b6a1783d831 |

Production identifier:

    Coh_poly/work175-route-cell-naturality/v1

Production digest:

    4f6d690d96752a330c5a196e0c0788e913f310fe3bd0acf5daa9da9ccc3e480f

Frozen source hashes:

```text
production  cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca
review      feb10516a3f78392f864139cc3f7689a4e7469c7796f2ba3fbc10c65d689b23c
gate        bf239fc6e2cf06c707aab8d4ad0c5e90a93ce5e0fb776eb6cc2c69f57389c47b
```

Release result:

    RESULT: 99 passed, 0 failed; 23 attacks rejected

No predecessor experiment is replayed.

## 9. Retained boundary

Work 175 does not claim:

- an independently constructed partition-forest route complex;
- naturality of an arbitrary Smith retraction;
- a general natural deformation retraction from these finite cases;
- valid relabelling after determinant signs are erased;
- translation covariance with a fixed zero anchor;
- reindexing by a nonbijective coordinate map;
- a direct simplicial basis map for the transported colored arrows;
- a global functor on arbitrary computational complexes; or
- metric, Hodge, indexed-family, EML, ETP, factorization, or HDAG naturality.

## 10. Next step

Work 176 should now put several **declared geometries** on the same literal
route/cell data: cubical edge length, simplex path length, Kendall route
distance, path excess, links, and integral/rational Hodge operators.  The aim
is to discover which measurements are intrinsic, which depend on a chosen
realization, and which detect the torsion and missing-witness phenomena that
ordinary distances cannot see.
