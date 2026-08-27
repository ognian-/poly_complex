# Work 190 — lazy symbolic `Map_N` lifts

Status: complete.

Date: 2026-08-28.

Tenth work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 190 lifts three laws that survived the bounded campaign into symbolic
indexed families:

\[
\boxed{
\begin{array}{c}
\operatorname{Map}_{i<N}(\text{factor normalization}),\\
\operatorname{Map}_{i<N}(\text{guarded EML}),\\
\operatorname{Map}_{i<N}(\text{overlap-triangle comparison}).
\end{array}}
\tag{190.1}
\]

The lift is virtual.  `N` remains a parameter, and observing a finite set
\(J\subset[0,N)\) materializes only the local data indexed by \(J\).  A family
with \(N=10^{12}\) is tested by observing three indices without enumerating a
single unobserved position.

The common law is not "everything commutes."  It is:

\[
\boxed{
\text{pointwise laws lift over distinct indices, subject to local guards and
declared within-index dependencies}.}
\tag{190.2}
\]

## 2. The symbolic binder

Each schema records:

* a symbolic domain \([0,N)\);
* occurrence-bearing local event tokens;
* local dependency and guard relations;
* the permitted reindexing class;
* the legal-schedule class;
* finite-observation behavior; and
* claims deliberately excluded from the lift.

For an observation \(J\), the implementation constructs indexed tokens such as
`uL[17]` or `e45[999999999999]`.  It never allocates an array of length `N`.
Across twelve observations, including three trillion-scale families, exactly
21 index occurrences and 49 event tokens are materialized; the number of
ambient positions enumerated is zero.

For the overlap triangle, a \(|J|=m\) observation has native and subdivided
chain ranks

\[
(3m,3m,m),\qquad(4m,6m,3m),
\tag{190.3}
\]

without constructing any other copy.

## 3. Factor normalization

The lifted local state is a symbolic defect function

\[
\delta:[0,N)\to\mathbb F_3,
\]

and `normalize_i` changes only coordinate \(i\) to its section anchor.  Distinct
coordinates commute, so every order gives the same anchored result.

The finite gate exhausts \(N\le4\):

```text
2128 schedule checks, 0 failures
2128 reindexing checks, 0 failures
547 finite-observation checks, 0 failures.
```

The translated-section law also survives.  For \(N\le3\), 820 combinations of
defect and translation vectors verify

\[
T_s\,N_0=N_s\,T_s.
\tag{190.4}
\]

The wrong fixed-zero target is detected in 780 nonzero cases.  Thus anchors
must be transported with the values.

Only the coordinate-normalization kernel is lifted.  The four named Work-183
factor bases and polynomial release do not magically extend to arbitrary
\(N\).

## 4. Guarded EML

At every index the expanded local dependency is

\[
u^L_i,u^R_i<z_i,
\]

with

\[
u^L_i=u^R_i=e^{x_i},
\qquad
z_i=e^{u^L_i}-\log u^R_i.
\tag{190.5}
\]

All 83 legal schedule shapes through \(N=2\) are enumerated.  Across 727 input
and schedule combinations, all terminal values agree.  The 4338 local guard
checks all pass, while explicit zero and negative logarithm arguments are both
rejected.

The expanded-to-shared fold acts pointwise:

\[
(u^L_i,u^R_i,z_i)\longmapsto(u_i,z_i).
\tag{190.6}
\]

Forty families through \(N=3\) have identical terminal values, and 184
reindexing checks commute.  The fold remains surjective and noninjective; it is
not a geometric isomorphism and does not identify equal-valued occurrences at
different indices.

The lift remains safe-real.  It does not add complex logarithm branches,
monodromy, or sheaf data.

## 5. The non-Boolean comparison family

At each observed index, the two-step route retains its dependency

\[
e_{27,i}<e_{45,i},
\]

while \(e_{29,i}\) remains the direct comparison route.  Distinct index copies
may interleave freely, but the within-copy dependency may not be reversed.

For \(N\le4\), the gate enumerates

```text
2618 legal two-step schedules
34 legal direct-route schedules
2652 endpoint checks, 0 failures.
```

The integral identity lifts blockwise:

\[
\partial S(F_i)=e_{27,i}+e_{45,i}-e_{29,i},
\tag{190.7}
\]

with all radial coefficients zero.  Seventy-five cochain/block checks pass.
There is no cross-index incidence: this is a pointwise disjoint family, not yet
an interacting indexed fiber or a higher-dimensional grid of overlap cells.

## 6. Reindexing and schedules

A bijection \(\sigma:[0,N)\to[0,N)\) reindexes values, anchors, guards, and
occurrence tokens together.  Under that typed action,

\[
\sigma^*\operatorname{Map}_N(f)
=\operatorname{Map}_N(f)\sigma^*.
\tag{190.8}
\]

Reindexing does not erase occurrence identity; it transports it.

Schedule independence is restricted to linear extensions of the declared
dependency.  Factor coordinates have no internal dependency.  EML rejects a
schedule that places \(z_i\) before either input.  The triangle rejects a
schedule that places \(e_{45,i}\) before \(e_{27,i}\).  Equal endpoint semantics
does not legalize those orders or erase their tokens.

## 7. Six laws surviving the lift

The evidence now supports six candidates for exact-first promotion:

1. pointwise updates commute at distinct indices;
2. finite observation commutes with each local map;
3. bijection reindexing is natural when all typed data is transported;
4. legal schedules are precisely the relevant linear extensions;
5. pointwise guards determine the domain of `Map_N`; and
6. the overlap-triangle integral boundary lifts by direct sum.

Work 191 will promote only hypotheses that can be stated identically in both
positive semantic sectors, while retaining the triangle law as a typed
geometric specialization rather than forcing it into EML or factor ontology.

## 8. Retained boundaries

Work 190 does not assert:

* enumeration or static smallness of `N`;
* arbitrary-\(N\) factor bases or polynomial releases;
* complex branches or monodromy for safe-real EML;
* injectivity or geometric isomorphism of sharing;
* identification of equal-valued index occurrences;
* legality of within-index dependency violations;
* cross-index incidence or interaction among triangle copies; or
* an automatic metric, CAT, Hodge, or hardware-cost lift.

## 9. Verification

The release gate reconstructs all three schemas, the lazy trillion-scale
observations, finite schedule spaces, reindexing actions, translated anchors,
guards, sharing folds, and direct-sum chain identities.  It rejects twelve
focused mutations plus a corrupt seal without replaying predecessor gates.

The report identifier is

```text
Coh_poly/work190-symbolic-map-n-lift/v1
```

with digest

```text
c8fba958c3c8c614f7037df54cd32814691f4ae24b8f84efa9bff7e32dfbc10a
```

Work 191 now performs exact-first promotion and adversarial reconstruction.
