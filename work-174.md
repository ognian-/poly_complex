# Work 174 — witnessed routes, formal Čech completion, and state topology

Status: complete.

Date: 2026-08-27.

Sixth work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 174 constructs three objects that must remain distinct:

1. the **formal Cech** complex that fills every finite family of routes with a
   common endpoint;
2. the **witnessed source** complex that fills only families carried by one
   literal source cell; and
3. the native state carrier whose cells record partial execution states.

The first two have the same route vertices.  Forgetting the source witness is
an inclusion

\[
W_{\mathrm{src}}
\hookrightarrow
\check C_{\mathrm{end}},
\tag{174.1}
\]

but it adds many cross-source faces.  Both route complexes are disjoint unions
of full simplices and therefore have no positive homology.  The state carrier
need not: \(P_3\) retains a free \(H_2\), while \(P_4\) retains its integral
\(\mathbb Z/2\) class.

Thus common endpoints, literal joint sources, and state topology are different
layers of the same computation.  None can be recovered merely by renaming the
other.

The pairwise-not-joint controls make the distinction sharp.  The two
Work-136 parity nerves have identical vertices and identical pairwise edges,
yet witness complementary sets of four triangles.  Filling all eight
pairwise cliques changes \(H_1\cong\mathbb Z^3\) into
\(H_2\cong\mathbb Z\).  Likewise, the six separately witnessed swaps around
the Work-171 route hexagon leave \(H_1\cong\mathbb Z\) because no joint filler
is supplied.

## 2. Exact compressed Čech objects

For route occurrences \(r\), let \(e(r)\) be the endpoint token and \(s(r)\)
the literal source-cell token.  Work 174 stores the partitions

\[
\{r:e(r)=v\}
\qquad\text{and}\qquad
\{r:s(r)=c\}.
\tag{174.2}
\]

Each block denotes a complete simplex.  A block with \(n\) routes therefore
represents

\[
\binom n{k+1}
\tag{174.3}
\]

faces in degree \(k\), and \(2^n-1\) nonempty faces in total.  This is an exact
finite representation; positive-dimensional faces are deliberately not
materialized.

| carrier | routes | sources | endpoints | formal profile |
|---|---:|---:|---:|---|
| factor \(Q_4\) root | 24 | 1 | 1 | \((24)\) |
| \(P_1\) | 1 | 1 | 1 | \((1)\) |
| \(P_2\) | 3 | 3 | 2 | \((1,2)\) |
| \(P_3\) | 17 | 14 | 5 | \((1,2,2,2,10)\) |
| \(P_4\) | 208 | 95 | 15 | \((1,2^6,5^3,10^4,140)\) |

Here \(2^6\) in the last profile means six components of size two, not an
exponent in the face count.

The total formal face counts are

```text
factor Q4   16,777,215
P1                   1
P2                   4
P3               1,033
P4   1,393,796,574,908,163,946,345,982,392,040,522,594,127,979
```

The enormous \(P_4\) number is handled symbolically from its 15 component
sizes.  It is evidence for keeping universal completion compressed, not a
reason to allocate an exponential graph.

## 3. Literal-source subcomplex

A native \(q\)-cell contributes one witnessed component with \(q!\) route
vertices.  The source component profiles are therefore determined directly by
the native chain ranks.

| carrier | formal edges | witnessed edges | cross-source gap | witnessed total faces |
|---|---:|---:|---:|---:|
| factor \(Q_4\) root | 276 | 276 | 0 | 16,777,215 |
| \(P_1\) | 0 | 0 | 0 | 1 |
| \(P_2\) | 1 | 0 | 1 | 3 |
| \(P_3\) | 48 | 3 | 45 | 20 |
| \(P_4\) | 9,946 | 273 | 9,673 | 1,153 |

Across the five fixtures, formal endpoint completion adds 9,719 edges that
have no single common source token.  This does not make them false endpoint
comparisons.  It makes them formal rather than source-witnessed.

Both objects are unions of full simplices, so their homology is concentrated
in degree zero:

\[
H_0(W_{\mathrm{src}})\cong\mathbb Z^{\#\mathrm{sources}},
\qquad
H_0(\check C_{\mathrm{end}})\cong\mathbb Z^{\#\mathrm{endpoints}}.
\tag{174.4}
\]

The induced source-forgetting map has rank equal to the number of endpoints
and kernel rank

```text
factor Q4, P1, P2, P3, P4:  0, 0, 1, 9, 80.
```

## 4. Componentwise contractibility

Choose the first route of each full-simplex component as apex \(a\).  On an
oriented simplex \(\sigma\), define

\[
h(\sigma)=
\begin{cases}
[a,\sigma],&a\notin\sigma,\\
0,&a\in\sigma.
\end{cases}
\tag{174.5}
\]

The ordinary alternating boundary gives

\[
dh+hd=1-\eta\varepsilon.
\tag{174.6}
\]

Both apex cases were checked on all 246 simplices through six vertices chosen
from sets of size at most seven.  Equation (174.6) is the usual symbolic cone
calculation, so every nonempty full-simplex component is contractible.

Componentwise contractibility is not global contractibility.  Only the factor
root and \(P_1\) formal objects have one endpoint component.  The formal
\(P_4\) object has 15 contractible components.

## 5. Endpoint-to-state map

Every route vertex maps to its native endpoint state.  Every positive route
simplex maps to zero.  Because all vertices of a route simplex have the same
endpoint, its edge boundaries map to zero, giving a chain map

\[
E:C_*(\check C_{\mathrm{end}})\longrightarrow C_*(K_{\mathrm{state}}).
\tag{174.7}
\]

The induced \(H_0\) map has rank one on every released connected state
carrier.  Its kernel ranks are

```text
factor Q4, P1, P2, P3, P4:  0, 0, 1, 4, 14.
```

Most importantly,

\[
H_{>0}(\check C_{\mathrm{end}})=0
\tag{174.8}
\]

while

\[
H_2(P_3)=\mathbb Z,
\qquad
H_2(P_4)=\mathbb Z/2.
\tag{174.9}
\]

Full Čech contractibility inside endpoint fibers therefore says nothing about
the independent topology created by gluing state cells across endpoints.

## 6. Pairwise witnesses do not determine joint display

The Work-136 checkerboard fixtures give two exhaustive labelled nerves:

| object | chain ranks | integral homology |
|---|---|---|
| even witnessed nerve | \((6,12,4)\) | \((\mathbb Z,\mathbb Z^3,0)\) |
| odd witnessed nerve | \((6,12,4)\) | \((\mathbb Z,\mathbb Z^3,0)\) |
| pairwise flag completion | \((6,12,8)\) | \((\mathbb Z,0,\mathbb Z)\) |

The even and odd nerves share all six labelled vertices and all twelve
pairwise edges.  Their witnessed triangle sets have intersection zero and
symmetric difference eight.  Each accepts four of the eight pairwise-admitted
triangles and rejects four for lack of a joint source lift.

The counterfactual flag completion is the octahedral two-sphere.  Its new
\(H_2\) is not hidden topology discovered from the pair table; it is topology
created by adding four unsupplied triangles to either fixture.

The route version is equally concrete.  Six adjacent-swap edges make a
hexagon with

\[
H_*(\text{open hexagon})=(\mathbb Z,\mathbb Z).
\tag{174.10}
\]

Adding an inferred hexagonal face would change this to
\((\mathbb Z,0,0)\), but Work 171 supplies zero such joint faces in the
pairwise-squares/no-cube control.  Work 141's one forward three-flag without a
cube is retained for the same reason.

## 7. Independent reconstruction

The clean reviewer imports no Work-174 production code.  It derives formal
profiles from the frozen endpoint census, source profiles from the native
chain ranks and \(q!\), recomputes all face counts, independently rebuilds the
three parity chain complexes and both hexagon controls, and reads state
homology only from the literal native carriers.

The public phase compares 17 independently obtained structures and checks 50
partition, pair-count, map-rank, and no-materialization laws.

| review layer | digest |
|---|---|
| clean | 5d0ea5a45344f88bad60adf32cf135e30cb3246a3a392a94aa4d35eb09185775 |
| public | 68697ad13d1963b7c8a6b0490bb2069a3cc6278cf73ea6014ceb69642378ed60 |
| combined | 421179952b0aab6115876d6f3888a2a5e4b86ff603981989d16eafb6219c0e5d |

| frozen source | SHA-256 |
|---|---|
| production | f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf |
| review | 5956d6b714e52a5eca85b03391752f4b69a7055305169a9c355a596edf5d791d |
| gate | 0a31f0f9bf6180be98edf70e883f7e215a7bd793c21cd84f1bba7dc45c1b4854 |

Production identifier:

    Coh_poly/work174-witnessed-route-cech/v1

Production digest:

    f9766fee3ff1e987376cda4559fee2d337d30097961e2b5dcf240a7320a42127

Release result:

    RESULT: 96 passed, 0 failed; 19 attacks rejected

No predecessor experiment is replayed.

## 8. Retained boundary

Work 174 does not claim:

- global contractibility from componentwise full-simplex contractions;
- a common source witness from endpoint equality;
- equality of the witnessed and formal complexes from their common vertices;
- equality of route and state carriers when their low homology happens to
  agree;
- missing Work-136 triangles from the pair table;
- a filled route hexagon or source cube from separately supplied squares;
- that the counterfactual flag completion is native geometry;
- materialization of the exponential formal face set;
- a naturality theorem for relabelling, insertion, or factor translation; or
- metric, Hodge, indexed, EML, ETP, factorization, HDAG, or global Čech-sheaf
  ontology.

## 9. Next step

Work 175 should test which of the maps just constructed are natural under the
literal transformations already available: the Work-138
occurrence/partition-forest isomorphism, occurrence relabelling, singleton
insertion, factor translation, coordinate reindexing, and neighboring release
maps.  The source witness token must travel through an explicit map; matching
endpoint profiles alone will not count as a naturality square.
