# Cotangent–ramification descent atlas

Status: publication chart for Theory 67. Date: 2026-09-04.

This document is the human-facing map of the executable atlas frozen in
`evidence/cotangent-ramification-relation-atlas-v1.json`. The source atlas is
append-only evidence: its candidate edge is not edited after the search. The
Work 1065 proof is returned through the separate promotion overlay
`evidence/cotangent-ramification-promotion-overlay-v1.json`.

## 1. Native coordinates

The chart is organized around the packet

\[
\mathcal D_{B/A}=
(N,L,H_*(L),\operatorname{Fitt},\operatorname{Supp},R,\Delta,
\operatorname{Gram},\operatorname{Tor},\Gamma).
\]

These coordinates are connected by adapters, but none is a universal alias
for another.

| chart coordinate | what it retains | what it can forget |
|---|---|---|
| presentation/conormal | equations, generators, Jacobian chart | higher cotangent homology |
| cotangent complex | derived deformation object | a chosen matrix or metric |
| homology/module | equation and obstruction species | chain-level extensions |
| Fitting ideal | minors and scheme multiplicity | module isomorphism type |
| support | underlying degeneracy set | nilpotents and multiplicity |
| Cartier divisor | codimension-one multiplicity | higher-codimension scheme structure |
| factor occurrence | ordered roots and inertia | symmetric quotient only after descent |
| discriminant | target branch equation | source-side ordering and different |
| Gram/Hessian | metric volume or second variation | orientation and sometimes curvature |
| fold residual | pullback-weighted composition defect | native divisor realization |
| stable cofiber | nested derived residual | positivity or analytic branch data |
| provenance | occurrence or construction history | numerical value alone |

## 2. Ranked incidence

The frozen chart contains 25 nodes, 32 adapter edges, and nine higher cells.
Its ranks have typed meanings:

1. rank 0 — carriers, presentations, and observers;
2. rank 1 — maps, attachments, and transports;
3. rank 2 — equations or relations between maps;
4. rank 3 — coherences between relation paths; and
5. rank 4 — residual-envelope comparisons and open obstructions.

Rank skipping is allowed when a higher relation naturally attaches to a
typed family rather than to every intermediate skeleton cell. It is never
used to manufacture a missing boundary.

## 3. Main routes

### Presentation to intrinsic deformation

\[
[I/I^2\to\Omega_{P/A}\otimes B]
\longrightarrow \tau_{\geq-1}L_{B/A}
\longrightarrow L_{B/A}\quad[\mathrm{lci}].
\]

Coordinate changes are chain isomorphisms. Finite Čech descent glues the
presentation and derivation data, while the lci guard alone controls whether
the two-term display is the whole cotangent complex.

### Cotangent to ramification

\[
L_{B/A}\longrightarrow H_0(L_{B/A})=\Omega_{B/A}
\longrightarrow\operatorname{Fitt}_0(\Omega_{B/A})
\longrightarrow V(\operatorname{Fitt}_0).
\]

The final scheme is the classical non-unramified locus. A further edge to a
Cartier divisor exists only when the ideal is locally principal and generated
by a nonzerodivisor.

### Factor occurrence to target discriminant

There are two retained routes from ordered factors to degeneracy support:

\[
\text{ordered roots}\to\text{Vandermonde}\to\text{discriminant}
\to\text{support},
\]

and

\[
\text{ordered roots}\to\text{different/source ramification}
\xrightarrow{\operatorname{Norm}/f_*}\text{target discriminant}
\to\text{support}.
\]

The common endpoint creates a comparison cell. It does not identify source
ramification, inertia, and target branch multiplicity.

### Jacobian to metric degeneration

\[
J\longmapsto J^TWJ
\longmapsto \det(J^TWJ).
\]

Cauchy–Binet supplies the sum-of-squared-minors relation. Positive weights
identify the vanishing support with rank drop. Semidefinite, indefinite, and
bad-characteristic controls remain incident failures rather than being
discarded.

The rank-one Kähler chart is a distinguished specialization:

\[
B_{\rm red}\operatorname{diag}(w)B_{\rm red}^{T}
\quad\rightsquigarrow\quad
\det=\sum_{T\text{ spanning tree}}\prod_{a\in T}w_a.
\]

It connects graph connectivity, metric volume, a critical-map Jacobian, and
a guarded local Fitting equation.

### Occurrence tree to shared DAG

\[
\text{EML occurrence tree}\longrightarrow\text{shared DAG}
+\text{path-sum provenance}.
\]

Forward tangents, reverse adjoints, and directed-path products agree. The
residual records every folded occurrence contribution; branch sheets and
domains remain separate analytic coordinates.

### Nested cotangent fold

\[
L_{B/A}\otimes_B^{\mathbf L}C\to L_{C/A}\to L_{C/B}\to[1]
\]

is the stable fold. Fitting ideals, support, Cartier divisors, and metric
determinants are guarded observations of it. A nonflat comparison keeps its
Tor cofiber.

## 4. Object-per-dimension slice

Systems now give a concrete relative ladder rather than a metaphor:

\[
\text{variables}\to\text{equations}\to\text{syzygies}
\to\text{relations among syzygies/obstructions}.
\]

The cover, coefficient, metric, and provenance axes are transverse to this
attachment rank. Equal integers on two axes therefore never identify the
objects. The ETP independent-constructor cube, the parented Work2 history
family, and the signed Koszul complex are three compatible readings of one
attachment carrier, with native orientation and parent history retained.

## 5. Residual-envelope production

The chart uses the non-scalar observer tower

\[
M\to\operatorname{Fitt}_0(M)\to V(\operatorname{Fitt}_0(M)),
\]

and retains module, ideal, support, divisor, metric, Tor, branch, and
provenance coordinates. Direct sums map to ideal products and support unions,
but the reverse maps do not exist in general. Stable cofibres are the shared
additive core; all other observers require their stated guards.

## 6. The reflective promotion

The blinded grammar ranked the anonymous crossed-fold request first while
promoting no statement. Independent reconstruction subsequently proved:

\[
r(mn)=r(m)+m\,r(n)
\quad\Longleftrightarrow\quad
r(n)=n\,r(2)-r(2)
\]

for maps from positive natural degrees to an additive commutative group. The
reverse implication is included. With `r(2)=1` in the integers, this is the
unique law `r(n)=n-1`.

The promotion overlay changes only edge `R27` from `candidate-review` to
`proved-formal-scoped`, cites the clean-room proof and Lean certificate, and
adds the guarded grammar production `principal-crossed-fold`. It does not
rewrite the 64 retained search paths or any of the 16 hostile attacks.

## 7. Separating controls

The atlas makes the following failures queryable:

- a short conormal display can miss lower cotangent homology;
- nonflat tensor can create Tor even when Fitting minors base-change;
- a non-unramified scheme need not be a Cartier divisor;
- bad characteristic can make the entire source non-unramified;
- equal support can hide different multiplicities or modules;
- indefinite metric weights can cancel without Jacobian rank drop;
- equal EML jets can lie on different logarithm sheets;
- overwriting a DAG adjoint loses path contributions;
- a Koszul shadow does not reflect Work2 parent history; and
- noncancellative targets admit non-principal crossed folds.

Each is an incidence boundary on an attempted adapter, not a reason to remove
the surrounding chart.

## 8. Query discipline

A valid route must have matching typed endpoints and must return the union of
its guards, residuals, and minimum authority. Equal endpoints generate a
comparison question; a declared higher cell is required to certify route
coherence. Candidate, conditional, and failed edges keep their status under
composition.

Search reads the anonymous corpus, not native names or source authority.
Minor profiles and homological amplitude are sieves: failure rejects a route;
success requests review. Publication authority comes only from independent
mathematical reconstruction and checking.

## 9. Current open ports

The strongest live ports are:

1. construct a derived discriminant object whose guarded observers recover
   Tor, Fitting, divisor, and metric information;
2. transport the Kähler spanning-tree discriminant through presentation and
   reflection changes;
3. instantiate the completed-solid cotangent packet on an actual perfectoid
   hypercover;
4. add critical-overlap rather than only independent ETP/Work2 cells;
5. combine higher EML jets with branch/domain sheaves on shared DAGs; and
6. classify nonlinear curvature residuals under nested folds.

The atlas exposes these ports without declaring in advance that they must
share one ontology.

> **Freeze evidence, not ontology.**
