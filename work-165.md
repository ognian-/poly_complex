# Work 165 — virtual indexed families, schedules, and guards

Status: complete.

Date: 2026-08-27.

Ninth work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

Work 165 constructs two genuinely symbolic, unbounded computation families:

- `Map_N` of the corrected Work-159 factor release; and
- an `(M,N,K)` matrix-multiplication reduction family.

Neither global instance set is materialized.  Reindexing, quotient/remainder
tiling, schedule legality, finite tiles, coefficient guards, and a Strassen
decomposition control are checked separately.

```text
unbounded indexed schemas                    2
symbolic descriptors                         7
globally materialized schemas                 0
pointwise release/reindex checks           3888
tiling round trips                           64
fixed-family schedule cases                   6
legal schedules                               5
rejected schedules                            1
symbolic global instances  1,000,001,000,000,000,000
materialized instances                       32
guard mismatches                              0
```

The key outcome is a typed separation:

\[
\boxed{
\text{reindex the same family}
\ne
\text{change its dependence}
\ne
\text{change its algebraic decomposition}.}
\tag{165.1}
\]

## 2. Two symbolic schemas

The factor-map domain is

\[
D_N=\{i:0\le i<N\},
\]

represented by one domain descriptor, one local release descriptor, and one
pointwise binder.  Its local split

\[
R_{\rm fresh}\cong S_{\rm named}\times\mathbb F_3
\]

lifts symbolically to

\[
R_{\rm fresh}^{D_N}
\cong
S_{\rm named}^{D_N}\times(\mathbb F_3)^{D_N}.
\tag{165.2}
\]

The notation does not enumerate the `(3^N)` defect assignments.

The matrix schema retains

\[
D_{M,N,K}=\{(i,j,k):0\le i<M,0\le j<N,0\le k<K\}
\]

with symbolic incidence `(i,j,k)→output(i,j)` and ordered accumulation edges
`k→k+1`.  Its operation count is stored as the formula `M*N*K`, not a list.

## 3. Pointwise release and reindexing

For a local release `q:R→S`, define

\[
q^I(x)(i)=q(x(i)).
\]

Every equivalence `(e:J≃I)` gives a reindexing square

\[
\boxed{q^J(e^*x)=e^*(q^I x).}
\tag{165.3}

The executable screen uses five sizes `(0,1,2,5,8)`, all 81 local factor
records as varying seeds, and three symbolic reindexes:

| reindex | accepted shapes | rejected shapes | bijection checks | release checks | failures |
|---|---:|---:|---:|---:|---:|
| identity | 5 | 0 | 16 | 1296 | 0 |
| reverse | 5 | 0 | 16 | 1296 | 0 |
| rotate one | 4 | 1 | 16 | 1296 | 0 |

Rotation rejects the empty domain because its `(mod N)` formula requires
`N>0`.  The generic theorem is quantified over the index type, so these
finite checks test the concrete factor fixture rather than bounding (165.3).

## 4. Coordinate refinement by tiling

For every positive tile size `(T)`, Work 165 stores

\[
i\longmapsto (i\mathbin{//}T,i\bmod T),
\qquad
(i_o,i_i)\longmapsto i_oT+i_i.
\tag{165.4}

Across five sizes and four tile sizes, all 64 pointwise round trips pass,
including nine ragged `(N mod T != 0)` cases.  The boundary guard
`i_o T+i_i<N` retains only the live part of the last tile.  `T=0` is rejected
as a coordinate schema even though no global family is instantiated.

## 5. Fixed-instance schedule geometry

Four finite shapes contain 103 multiplication instances and 74 ordered
accumulation dependences in total.  Six schedule formulas are replayed:

| schedule | instance failures | dependence failures | output failures | schedule equivalence? |
|---|---:|---:|---:|---:|
| `(i,j,k)` | 0 | 0 / 74 | 0 / 29 | yes |
| `(j,i,k)` | 0 | 0 / 74 | 0 / 29 | yes |
| `(k,i,j)` | 0 | 0 / 74 | 0 / 29 | yes |
| `(i,k,j)` | 0 | 0 / 74 | 0 / 29 | yes |
| `(i,j,k//2,k%2)` | 0 | 0 / 74 | 0 / 29 | yes |
| `(i,j,K-1-k)` | 0 | 74 / 74 | 0 / 29 | no |

Every schedule visits exactly the same instances, and exact integer addition
makes all 174 output comparisons agree.  Nevertheless reverse-`k` is not a
schedule equivalence of the fixed ordered-accumulation graph: every declared
dependence is reversed.

This is a useful counterexample to an equality-only schedule test:

\[
\boxed{\text{same denotation does not imply same indexed computation}.}
\tag{165.5}

A separate commutative-reduction rewrite could replace the dependence graph,
but that would be an algebraic/decomposition certificate, not silent
rescheduling.

## 6. Strassen is a decomposition, not a schedule

The exact `(2×2)` screen checks all `(3^8=6561)` pairs of matrices over
`F3`.  Naive and Strassen outputs agree in all 26,244 scalar comparisons.

```text
naive scalar products       8
Strassen scalar products    7
exact-ring failures         0
```

Because the product-instance cardinalities differ, no bijection of the base
instance family can turn one into the other.  Work 165 therefore records:

```text
exact-ring decomposition identity     yes
schedule reindexing                    no
existing schedule reused              no
schedule transport/invalidation needed yes
```

The standard formulas use subtraction.  The subtraction-free semiring guard
is consequently rejected rather than inferred from the successful `F3`
screen.

## 7. Lazy materialization and guards

Two requested finite regions are materialized:

| schema | symbolic global count | requested tile | materialized |
|---|---:|---:|---:|
| factor map, `N=10^12` | `10^12` | 8 indices | 8 |
| matmul, each side `10^6` | `10^18` | `2×3×4` | 24 |

All 32 membership checks pass; the seven symbolic descriptors remain
unchanged.  No operation proportional to either global count is performed.

Nine guard decisions cover positive and zero tiles, empty rotation,
out-of-domain requests, stale shape fingerprints, reverse dependence,
Strassen over an exact ring and a subtraction-free semiring, and IEEE
reassociation without an error certificate.  Every decision matches its
declared expectation.  A failed realization guard invalidates that
realization, not the exact semantic anchor.

## 8. Formal theorem and independent reconstruction

[VirtualIndexedFamilies.lean](env-lean/EnvLean/VirtualIndexedFamilies.lean)
proves without proof escapes:

- pointwise `mapFamily`;
- typed reindexing along an equivalence;
- the commuting equation (165.3);
- pointwise lifting of every local right-inverse section; and
- the quotient/remainder tiling round trip.

The clean reviewer independently reconstructs the factor family tests, all
schedule orders and dependences, all matmul outputs, both finite tiles, the
nine guard decisions, and the exhaustive `F3` Strassen screen before loading
Work-165 production.

```text
clean     f6e067b20a8f56ca12ee865b8176361481ce5b68b22142b71ba1c71d930d6943
public    127e9c02d37426f299229c7fbe8342f32944ed19f8cfda0a002d023eb02bf5a3
combined  015bc40e3338fe06b7d29596f2a4966b0966ce4ac387d9a4b64a8832fc60e975
```

Frozen artifacts:

```text
production  7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1
review      82da53a2eacbf8567652df3455e2882852c61283eb9ec7cb4f39022126259681
Lean        4bc7861d247cf2b030d26065e30f8bf654cd493e1887a8cda6a456b477d1e312
release     afefd1d8e2aa9cfe57404dba382b10e3a48e12ef538fdfa8ba62e507bc2088fc
```

The production identifier and digest are:

```text
Coh_poly/work165-virtual-indexed-families/v1
7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7
```

The release gate passes:

```text
113 passed, 0 failed; 17 attacks rejected
```

## 9. Consequence for the unified direction

The faithful-core mechanism now scales without scalar expansion:

```text
local release q                 -> symbolic pointwise family q^I
local section/product defect    -> indexed section/defect family
index equivalence               -> commuting reindex square
finite backend request          -> bounded materialization
dependence-preserving order     -> schedule equivalence
different operation family      -> decomposition comparison
```

This gives the typed-complex proposal its first executable virtual layer.  It
also connects the factor line to polyhedral scheduling without claiming that
the factor coordinates, matrix instances, or hardware realization are one
kind of cell.

## 10. Retained nonclaims

Work 165 does not claim:

- a complete compiler or polyhedral IR;
- that schedule and decomposition equivalence coincide;
- that exact integer/F3 results authorize IEEE reassociation;
- that Strassen is valid in subtraction-free semirings;
- a transported schedule or layout for Strassen;
- comparison with MLIR legality or lowering;
- a hardware cost, cache, or performance theorem;
- that the finite tests enumerate either unbounded family; or
- a global indexed-fibration ontology.
