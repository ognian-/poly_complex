# Distortion–associahedral observer atlas

Status: scoped atlas for Theory 48.

Date: 2026-09-01.

## 1. Common packet

The common research object is a relative observer packet

\[
\mathcal P=
(\text{carrier},\text{observer},\text{adapter},\text{gate},
 \text{residual},\text{transport},\text{higher witness}).
\]

An entry may leave a field absent.  Absence is information: it prevents a
diagnostic residual from being called compositional or a semantic equality
from being called a proof filler.

| field | question answered |
|---|---|
| carrier | where are states and attachments indexed? |
| observer | what semantic or geometric quantity is read? |
| adapter | how are two presentations compared? |
| gate | when is that comparison defined or valid? |
| residual | what failure or lost information is retained? |
| transport | how does the residual compose or restrict? |
| higher witness | what relation among comparisons is certified? |

## 2. Relative-dimension map

| relative degree | generic role | campaign instances |
|---:|---|---|
| 0 | observable state | value, Gram form, generator fibre, canonical coefficient |
| 1 | transport and defect | typed map, flip, branch transport, distortion form |
| 2 | relation among transports | fold coherence, canonical residue, energy assembly, Koszul boundary |
| 3 | relation among relations | near-realization obstruction, primitive proof shell |

Relative degree concerns an attachment.  It is not a rule assigning one
named operation to every absolute cell dimension.

## 3. Core metric calculus

| layer | retained observer | residual | exact law | gate |
|---|---|---|---|---|
| typed metric map | pulled-back target form | \(\Delta_J=J^TG_BJ-G_A\) | \(\Delta_{JK}=K^T\Delta_JK+\Delta_K\) | typed linear maps |
| positive fold | effective and vertical forms | mismatch \(C\) | \(C_{21}=Q_2C_1+C_2P_1\) | fold-compatible triangular map |
| singular fold | effective semidefinite form | harmonic coupling class | same law modulo kernel | range and harmonic-kernel compatibility |
| orbital fold | invariant block kernel | orbital residual | convolutional transport | supplied isometric action and stable split |
| cellular metric | degreewise Hodge energy | \(\Delta_1+d^T\Delta_0d\) | incidence assembly | chain map and degree metrics |
| boundary response | minimized boundary energy | eliminated interior | Schur/Kron composition | positivity or range gate |

### Reconstruction and loss

| packet retained | reconstructs | still loses |
|---|---|---|
| \(G_A,\Delta_J\) | \(J^TG_BJ\) | target directions outside the image and the map itself |
| effective, vertical, mismatch | full fold distortion | a chosen realization of the map beyond these coordinates |
| complete centered Gram | complete squared distances | orientation and factor frame |
| partial edge lengths | selected constraints | flexes in rigidity kernel |
| boundary response | minimized boundary energy | interior spectrum and presentation |
| Gram distortion | length, angle, volume and spectrum releases | orientation sign |

## 4. Associahedral carrier census

| polygon size | dimension | triangulations | flip edges | facets |
|---:|---:|---:|---:|---:|
| 4 | 1 | 2 | 1 | 2 |
| 5 | 2 | 5 | 5 | 5 |
| 6 | 3 | 14 | 21 | 9 |
| 7 | 4 | 42 | 84 | 14 |

Three exact convex realizations—GKZ, Loday, and kinematic—were built on each
labelled face complex.  Their normalized Euclidean edge profiles are
pairwise distinct for polygon sizes five through seven.  The combinatorial
flip metric retains full dihedral symmetry; the selected Euclidean metrics
have smaller stabilizers.

## 5. Facet-product gate ladder

For every tested labelled facet:

\[
\text{canonical/combinatorial}
\supset
\text{affine}
\supset
\text{isometric}.
\]

| gate | accepted of 84 | meaning |
|---|---:|---|
| combinatorial product | 84 | face poset is \(K_{p-1}\times K_{q-1}\) |
| canonical residue product | 84 | coefficient boundary factors |
| affine product | 45 | labelled vertex identification extends affinely |
| conformal affine map | 25 | affine map preserves angles up to scale |
| isometric product | 15 | affine map preserves the selected metric |

The 39 nonaffine and 30 affine-but-nonisometric comparisons still have exact
canonical residue products.  This is the cleanest finite witness that
factorization, linear realization, and metric congruence are different
observers.

### Rooted affine window

For polygon sizes five through seven, the affine gate accepts exactly

\[
W_n=\{(0,n-3),(0,n-2),(1,n-2),(1,n-1),(2,n-1)\}.
\]

Equivalently, the selected rooted chord has right factor size at most four,
or span at least \(n-3\).  This is bounded evidence, not yet an all-\(n\)
law.

At \(n=6,7\), \(W_n\) and all three selected Euclidean metrics have
order-two dihedral stabilizer.  Canonical residues retain the whole diagonal
set and full \(D_n\) covariance.  At \(n=5\), \(W_5\) is the whole set and
has stabilizer ten, while the selected metric stabilizers remain two.

## 6. Associahedral coherence layers

| observer | vertex data | edge residual | face law | higher remainder |
|---|---|---|---|---|
| typed nested fold | common normal form | normalized zero | square/pentagon holonomy zero | primitive \(K_5\) source shell |
| raw EML | five distinct values/jets | five nonzero differences | cycle sum telescopes | no reassociation adapter |
| canonical coefficient | triangulation monomials | simple pole extraction | facet products | 82 nested residue orders commute |
| graph potential | varying vertex potential | coboundary | every cycle sum zero | minimal Koszul image still absent |
| Koszul–Hodge | generator vector | weighted syzygy | \(d_1d_2=0\) | coefficient two-cell |
| proof complex | proof-labelled paths | rewrite witness | declared coherence cell | filler only if explicitly attached |

This table is summarized by

\[
\text{closed}\ne\text{zero}\ne\text{equivalent}\ne\text{filled}.
\]

## 7. The \(K_5\) shell

| feature | exact value |
|---|---:|
| vertices | 14 |
| edges | 21 |
| square facets | 3 |
| pentagonal facets | 6 |
| boundary rank | 8 |
| shell-kernel rank | 1 |
| primitive relation support | all 9 facets |

Every fold-coherence face can map to zero semantic holonomy while the source
shell remains nonzero and proof relevant.  The shell is therefore a
higher-witness carrier, not an automatic filler.

## 8. Near-Johnson metric panel

In the declared \(D_{3h}\)-symmetric truncation family:

| constraint | equation |
|---|---|
| planar quadrilateral ratio | \(2r-3=0\) |
| regular pentagon ratio | \(r^2-r-1=0\) |
| exact compatibility certificate | resultant \(=-1\) |

The exact consequence is exclusion of zero residual within this symmetric
family.  The frozen diagnostic has nine components:

- two nonreference pentagon edge-square ratios;
- five pentagon diagonal-square ratios against \(\varphi^2\); and
- two planar quadrilateral diagonal-square ratios against \(2\).

The rational near candidate has objective approximately \(0.08421718217\).
It is not called a universal threshold or a certified global optimum.

| framework | edges | rigidity rank | stresses | flexes modulo rigid |
|---|---:|---:|---:|---:|
| skeleton | 21 | 21 | 0 | 15 |
| face cliques | 57 | 36 | 21 | 0 |

Face geometry therefore contains rigidity invisible to the skeleton alone.

## 9. Positive-geometry boundary observer

The coefficient

\[
m_n=\sum_T\prod_{d\in T}X_d^{-1}
\]

obeys

\[
\operatorname{Res}_{X_d=0}m_n=m_pm_q.
\]

| exact panel | result |
|---|---:|
| polygon sizes | 4 through 7 |
| facet residues | 30 of 30 |
| compatible nested residue orders | 82 of 82 |
| \(K_5\) facets surviving near-Johnson obstruction | 9 of 9 |

This is coefficient-level canonical recursion.  Differential orientation
signs, equivalence to an amplituhedron, and identification of all selected
Euclidean realizations with one kinematic embedding remain outside the
proved adapter.

## 10. EML analytic observer

| probe | exact outcome |
|---|---|
| ternary associator at \((0,1,1)\) | \(e\) |
| four-input safe bracketings | 5 |
| pairwise value separations | 10 of 10 |
| pairwise first-jet separations | 10 of 10 |
| pairwise pullback-Gram separations | 10 of 10 |
| nonzero flip residuals | 5 of 5 |
| oriented pentagon sum | 0 by telescoping |

The zero cycle sum is potential closedness, not semantic coherence.

For a local logarithmic deck shift:

| occurrence role | later response |
|---|---|
| left input, then exponentiated | \(2\pi i\) period can be killed |
| right input, then logged | period survives |

The frozen right-role modulus-square change is \(4\pi^2\).  Valid EML
packets therefore retain occurrence role and branch chart in addition to
value and jet data.

## 11. Coefficient Hodge bridge

For

\[
g=(u,v)^T,\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]

the first Koszul syzygy is \(Jg=(-v,u)^T\).  For a generic generator change
\(A\):

\[
JA=\operatorname{cof}(A)J,
\qquad
\operatorname{cof}(BA)=\operatorname{cof}(B)\operatorname{cof}(A),
\]

\[
\Delta_{\operatorname{cof}(A)}
=J\Delta_AJ^{-1}.
\]

| side | object | composition |
|---|---|---|
| generator | \(A\), \(\Delta_A\) | ordinary matrix product and transported cocycle |
| coefficient syzygy | \(\operatorname{cof}(A)\), \(\Delta_{\operatorname{cof}(A)}\) | cofactor product and conjugate cocycle |
| adapter | \(J\) | intertwining square |

This is a genuine exact adapter among factorization, ETP/Koszul data,
object-per-dimension, orientation, and metric distortion.

For real two-dimensional conformal maps, orientation-preserving maps commute
with \(J\), while orientation-reversing maps anticommute.  Equal Gram data
can therefore lie in opposite orientation sectors.

## 12. Lineage map

| lineage | strengthened object | new exact relation | retained boundary |
|---|---|---|---|
| poly | incidence carrier with several observers | complete Gram/edge correspondence; canonical residues | potentials do not exhaust syzygies |
| fold | effective/vertical/mismatch packet | three compositional distortion laws | non-fold-compatible mixing |
| path | transferred energy geometry | incidence assembly and Kron response | full interior spectrum |
| factorization | gated product realization | canonical \(\supset\) affine \(\supset\) isometric | Gram does not classify frames |
| ETP | weighted coefficient cell | \(d_2=Jg,\ d_1d_2=0\) | integral data beyond real Hodge |
| EML | branch-aware analytic packet | exact associator and occurrence-role response | raw reassociation is not an adapter |
| Work2 topology | proof-relevant shell | flat semantic faces with retained source \(H_2\) | missing filler remains missing |
| object per dimension | relative observer grading | \(d^T\Delta d\) and Hodge coefficient cell | no fixed operation per absolute degree |
| positive geometry | canonical boundary recursion | exact and nested factorizing residues | differential signs not certified |

## 13. Evidence map

| Theory 48 stratum | primary frozen evidence |
|---|---|
| charter | evidence/distortion-associahedral-charter-v1.json |
| distortion cocycle | evidence/distortion-cocycle-v1.json |
| fold split | evidence/schur-distortion-transport-v1.json |
| geometric releases | evidence/distortion-geometric-observers-v1.json |
| cellular/Hodge | evidence/cellular-distortion-transport-v1.json |
| Gram/rigidity | evidence/gram-rigidity-residual-v1.json |
| realization atlas | evidence/associahedral-metric-atlas-v1.json |
| facet gates | evidence/associahedral-facet-distortion-v1.json |
| fold coherence | evidence/associahedral-fold-coherence-v1.json |
| near-Johnson | evidence/near-johnson-associahedron-v1.json |
| canonical residues | evidence/associahedral-canonical-residue-v1.json |
| raw EML | evidence/eml-associahedral-associator-v1.json |
| Koszul/Hodge | evidence/koszul-hodge-observer-v1.json |
| packet synthesis | evidence/relative-observer-synthesis-v1.json |
| reflection | evidence/reflective-observer-checker-v1.json |
| clean-room/formal review | evidence/distortion-associahedral-cleanroom-v1.json |

## 14. Reopening map

| priority | question | cheapest decisive probe |
|---:|---|---|
| 1 | Does the Hodge/cofactor square extend to longer regular sequences? | exterior-power and first-syzygy calculation for three generators |
| 2 | Is the rooted affine window an all-\(n\) structural law? | symbolic fan/coordinate proof or one exact \(n=8\) counterpanel |
| 3 | Can canonical residues carry orientation coherently? | differential-form signs on adjacent facets and codimension-two residues |
| 4 | Can EML derived macros acquire associahedral adapters? | one guarded arithmetic macro with value, jet, and branch proof |
| 5 | Can the near-Johnson residual compose under gluing? | two-face attachment with an explicit residual transport candidate |
| 6 | Do other generalized associahedra expose the same filtration? | cyclohedral or graph-associahedral bounded panel |
| 7 | Is there a precise amplituhedral adapter? | compare explicit boundary posets and canonical residues before metric claims |

Failed probes should remain reopenable.  Only the tested claim and its exact
scope are frozen.

> **Freeze evidence, not ontology.**

## 15. Post–Theory-49 amplituhedron adapter

Theory 49 constructs the previously missing positive-geometry adapter in a
bounded but nontrivial sector.  Cyclic triangulation flips lift to source
tetrahedron boundaries, overlap pentagons lift to source \(4\)-simplex
boundaries, and their target canonical forms agree after all internal poles
cancel.

For every positively oriented convex quadrilateral, the maximal-minor Hodge
circuit of the four affine wall functions has two signed halves equal to the
canonically normalized adjoint.  In the selected
\(\mathcal A_{5,2,2}\) lift fiber this is

\[
300h_{01}+150h_{12}
=150h_{23}+300h_{34}
=450(1-4a).
\]

The primitive wall circuit also directs four interval and two point fibers
of positive redundancy certificates.  Hence one wall-relation line controls
two triangulation decompositions of the canonical form and alternative
positive factorizations of inactive Plücker functions.

This does not collapse the Theory-48 gate filtration.  Canonical forms
survive a tested nonaffine projective transformation whose edge lengths and
angles vary.  For square \(J\), metric volume is the orientation quotient

\[
\det(J^{\mathsf T}GJ)=\det(G)(\det J)^2.
\]

The amplituhedron packet therefore adds an explicit row to the atlas:

| carrier | canonical observer | coefficient observer | metric observer | proof observer |
|---|---|---|---|---|
| positive lift quadrilateral | adjoint over four physical poles | raw and primitive wall Hodge circuits | fiber Gram form and projector | triangulation tetrahedra and pentagon 4-simplex |

The higher-corank reopening is now sharper.  A pentagon has relation-space
dimension two and adjoint degree two, so the successor must construct an
adjoint from the whole relation space rather than select one circuit.

## 16. Post–Theory-50 higher-corank observer row

The successor construction is now exact.  For \(r=\dim\ker W^{\mathsf T}\),
a Gale basis \(G\) and the determinant-line scalar \(\kappa\) satisfy

\[
\det W_I=\kappa\varepsilon(I,I^c)\det G_{I^c},
\qquad
\kappa^2\det(G^{\mathsf T}G)=\det(W^{\mathsf T}W).
\]

Complementing Gale minors into wall monomials constructs the degree-\(r\)
dual-cone adjoint.  The first equality carries canonical orientation and
projective scale; the second is its metric norm shadow.  Thus the
higher-corank packet strengthens the atlas without collapsing canonical and
metric observers.

The associahedral carrier now has three distinguished realizations:

| realization | retained data | forgotten data |
|---|---|---|
| flip proof complex | contextual four-wall cycles and square/pentagon shells | positive coefficients |
| positive presentation polytope \(P_W\) | every nonnegative adjoint decomposition | chosen triangulation name |
| secondary image \(S_W\) | normalized GKZ triangulation geometry | interior presentation-fiber directions |

Exact enumeration through the octagon gives the associahedron graph at the
vertices, while an explicit pentagon collision proves that
\(P_W\to S_W\) is noninjective in the interior.  This is the sought
metric/factorization fold: effective secondary geometry does not determine
the full positive realization.

Facet transport obeys the rank budget

\[
r_P=r_F+(f-1-q),
\]

and canonical residues cancel nonincident factors before exposing the facet
adjoint.  The canceled product, deleted relation directions, orientation,
and metric kernel are distinct residuals.  When the walls generate the unit
ideal, the Koszul identity \(d_K(a\wedge z)=z\) additionally turns every
contextual cofactor cycle into a proof-relevant filler.

The source adapter remains stratified.  Rank-one target kernels yield affine
Plücker walls and the exact \(\mathcal A_{5,2,2}\) and
\(\mathcal A_{6,3,2}\) positive fibers.  At target corank two, maximal
Plücker coordinates are genuinely quadratic.  A nonlinear divisor/Gale
complex is therefore the leading reopening; using an affine relation matrix
there is now a frozen counterexample rather than a tempting analogy.

## Theory 51 chart and ambiguity-link row

The associahedral family is now a packed inside/outside chart. A rooted
`n`-gon stores `n(n-1)/2` interval items and `choose(n,3)` split alternatives
while representing `Catalan(n-2)` triangulations. Inside and outside Catalan
counts multiply to the number of global triangulations using a selected
diagonal.

Removing two diagonals and grouping completions by common core recovers the
entire square/pentagon two-face census through the decagon. The induced
completion link, not endpoint equality, is the proof cell: independent flips
give a 4-cycle and interacting flips a 5-cycle. Open paths and figure-eight
links are frozen near-misses.

The metric row is enriched by residual energy and Schur transfer. The positive
row is enriched by a presentation-level correspondence, and the target-corank
two row is now a quadratic divisor hypergraph with explicit Plücker relation
cells. Identifying that hypergraph with a canonical amplituhedron boundary
object and making its metric/residue transport functorial remain open.

## Theory 52 smooth connection and Catalan-weight row

Square and pentagon ambiguity links now support exact discrete connections.
Potential transports (T_{uv}=P_vP_u^{-1}) telescope around each link, and a
gauge change conjugates the resulting holonomy. A one-edge defect preserves
the same endpoints and incidence while producing nonidentity holonomy and a
nonzero metric residual. Thus endpoint equality is weaker than a flat
associahedral filling.

The Catalan-weighted chart supplies a nontrivial flat example. With
(A_x(n)=\binom{2n+x}{n}) and convolution operator (L_C),

\[
L_CA_x=A_{x+1},qquad
(A_x*C)*C=A_x*(C*C)=A_{x+2}.
\tag{DAA.52.1}
\]

Parameter jets commute with this transport. On finite coefficient
truncations (L_C) is invertible, while the outside map is (L_C^{\mathsf T}),
not (L_C^{-1}). Moreover (L_C^{\mathsf T}GL_C-G) can be nonzero. The atlas
therefore distinguishes three independent conditions:

| condition | witness | failure residual |
|---|---|---|
| semantic coherence | equal weighted convolution | semantic mismatch |
| flat connection | identity loop transport | holonomy conjugacy class |
| metric compatibility | (T^{\mathsf T}G_vT=G_u) | Gram/isometry defect |

This machinery is available to the amplituhedron line, especially for
transporting determinant-line and residue data across triangulation changes.
No amplituhedron canonical-form or positivity theorem follows from the
Catalan fixture itself; that comparison remains an explicit reopening.

## Theory 53 coherence packing and metric residual search

Associahedral geometry now has a second role: it is a native packing shape for
the space of transformations. Independent rewrites form cubical cells;
interacting rebracketings form associahedral cells. The chart can therefore
retain a whole coherent family without storing every rewrite order as a
separate path.

Weighted route derivatives attribute first-order visibility to edges and
second-order interaction to pairs of edges. These jets do not turn geometry
into one importance score. Holonomy, transported Gram defect, vertical
energy, and combinatorial coherence remain separate observers and enter a
Pareto fingerprint.

For metric folds the exact case remains isometric descent. The new residual
principle describes a near case: retain the based metric/connection defect
for reconstruction, and only then pass to rank, spectrum, or norm for
comparison. This supplies a concrete search interface for future
associahedral realization and amplituhedron residue transports while making
no new canonical-form claim.
