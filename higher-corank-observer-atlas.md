# Higher-corank relation-space observer atlas

Status: Theory 50 atlas. Date: 2026-09-02.

This atlas is the compact operational map of Works 723–736. It records which
object each lineage sees, which arrow is exact, and what information remains
in the residual. It is not a claim that the observers are isomorphic.

## 1. Core packet

For a full-rank wall matrix \(W\) with \(r=\dim\ker W^{\mathsf T}\), retain

\[
\mathfrak R(W)=
(R_W,L_W,A_W,P_W,S_W,B_W,K_W,M_W),
\]

where:

| symbol | observer | role |
|---|---|---|
| \(R_W\) | \(\ker W^{\mathsf T}\) | all linear wall relations |
| \(L_W\) | \(\det R_W\) plus \(\kappa\) | orientation and complementary-minor normalization |
| \(A_W\) | degree-\(r\) adjoint | canonical numerator |
| \(P_W\) | positive presentation polytope | alternative nonnegative factorizations |
| \(S_W\) | secondary image | effective triangulation geometry |
| \(B_W\) | deletion/residue packet | boundary transport and nonincident cancellation |
| \(K_W\) | Koszul complex on the walls | algebraic cycles and fillers |
| \(M_W\) | Gram/projector data | metric shadow and collapsed directions |

The principal arrows are

\[
R_W\xrightarrow{\Lambda^r/\mathrm{Gale}}A_W,
\qquad
P_W\xrightarrow{\pi_{\mathrm{sec}}}S_W,
\qquad
B_W(\text{proof})\to B_W(\text{canonical}),
\]

with kernels, orientation lines, and proof shells retained rather than
discarded.

## 2. Formula atlas

| relation | exact formula | scope |
|---|---|---|
| Gale complement | \(\det W_I=\kappa\varepsilon(I,I^c)\det G_{I^c}\) | full-rank linear algebra |
| adjoint | \(A_W=|\kappa|\sum_{I\in T}|\det G_{I^c}|\prod_{j\in I^c}h_j\) | known dual-cone theorem plus typed adapter |
| Gram normalization | \(\kappa^2\det(G^TG)=\det(W^TW)\) | full-rank linear algebra |
| local flip | \(-\Delta_{bcd}h_a+\Delta_{acd}h_b-\Delta_{abd}h_c+\Delta_{abc}h_d=0\) | generic four-row identity |
| contextual flip | \(A_{T'}-A_T=\pm(\prod h_{\rm spectator})z_{abcd}\) | convex polygons |
| presentation fiber | \(P_W=\{\alpha\ge0:B\alpha=\operatorname{coeff}A_W\}\) | defined whenever a monomial presentation is chosen |
| facet budget | \(r_P=r_F+(f-1-q)\) | full-rank wall restriction schema |
| adjoint restriction | \(A_P|_F=\gamma_FA_F\prod h_{\rm nonincident}|_F\) | verified normal-crossing fixtures; canonical residue principle |
| Koszul filler | \(d_K(a\wedge z)=z\), \(d_Ka=1\) | affine wall ideal containing one |
| linear residual | \(0\to\ker f\to\ker(gf)\to\ker g\cap\operatorname{im}f\to0\) | composable linear maps |
| rank-\(q\) lift | \(\deg\Delta_I(C+UG^T)\le q\) | determinant multilinearity |
| finite jets | \(f=g\Rightarrow D^\alpha f=D^\alpha g\) | common differential localization |
| metric pullback | \(\det(J^TGJ)=\det G\det(J)^2\) | square Jacobian |

## 3. Lineage map

| lineage | strengthened native object | exact outgoing adapter | retained boundary |
|---|---|---|---|
| poly complex | degree-\(r\) dual-cone adjoint | Gale complement products | triangulation provenance |
| ETP | `constraint-syzygy:2` and declared `constraint-coherence:3` | addressed circuit and shell boundaries | no global completeness claim |
| EML | lazy guarded macro and finite jets | strong-real source compiler | raw syntax, domains, complex branches |
| factorization | \(P_W\) | coefficient equation and positivity cone | kernel directions between presentations |
| fold | \(P_W\to S_W\) | normalized GKZ projection | noninjective interior fibers |
| Work2 topology | associahedral flip/shell carrier | tetrahedral and 4-simplex boundary dictionary | native realization type remains separate |
| amplituhedron | positive lift constraint system | source circuit to Plücker to selected walls | relations lost at affine extension and physical selection |
| object per dimension | relative/internal bigrading | attachment boundary plus Koszul grade | no operation fixed by absolute dimension |
| metrics | determinant and kernel Gram packets | pullback/congruence | orientation and observer normalization |
| equations | equality/inequality solution object | elimination, projection, or restriction | closure, domain, and proof information |

## 4. Proof tower

For a polygon triangulation complex:

| relative degree | object | internal degree |
|---:|---|---|
| 0 | canonical value or presentation | adjoint degree \(r\) |
| 1 | facet deletion, residue, fold arrow | \(r\to r_F\) plus canceled factors |
| 2 | contextual four-wall syzygy | local \(1\) plus spectator \(r-1\) |
| 3 | square or pentagon coherence declaration | simplex-chain shell |

The Koszul exterior degree is an independent coordinate. A relation-rank-five
octagon still uses relative degree-two flip cells. Conversely, a relative
degree-three coherence cell need not carry a cubic polynomial.

## 5. Positive and secondary geometry

The tested polygon presentation rows are:

| \(n\) | variables | coefficient rank | presentation dim | vertices | secondary dim | dimension drop |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 3 | 1 | 2 | 1 | 0 |
| 5 | 10 | 6 | 4 | 5 | 2 | 2 |
| 6 | 20 | 10 | 10 | 14 | 3 | 7 |
| 7 | 35 | 15 | 20 | 42 | 4 | 16 |
| 8 | 56 | 21 | 35 | 132 | 5 | 30 |
| 9 control | 84 | 28 | 56 | 429 | not enumerated here | not frozen here |

Through \(n=8\), the normalized secondary image has the associahedron's
exact graph. The pentagon contains an explicit nontrivial interior fiber.
The vertex classification through \(n=9\) is finite evidence only.

## 6. Source-to-wall dimensional atlas

| fixture | target kernel | lift dim | Plücker functions | affine relation rank | active wall relation rank | fiber shape |
|---|---:|---:|---:|---:|---:|---|
| \(\mathcal A_{5,2,2}\) | 1 | 2 | 10 affine | 7 | 1 | quadrilateral |
| \(\mathcal A_{6,3,2}\) | 1 | 3 | 20 affine | 16 | 0 | tetrahedron |
| \(n=6,k=2,q=2\) control | 2 | 4 | 15 quadratic | nonlinear | no affine packet | not classified |

The last row is the decisive guard. Rank-one source kernels produce affine
Plücker walls. Higher source corank produces higher-degree divisors and needs
a different relation object.

## 7. Residue and fold atlas

| operation | effective output | residual retained |
|---|---|---|
| delete a parent wall | all restricted-wall relations | later nonincident/physical split |
| take a canonical facet residue | boundary canonical form | canceled nonincident wall product and orientation |
| project presentations by GKZ | secondary associahedron | coefficient kernel and its Gram observer |
| select physical Plücker walls | active chamber | inactive positive certificates and discarded relations |
| compose linear adapters | composite image | \(\ker f\) and \(\ker g\cap\operatorname{im}f\) via the exact sequence |
| compile to EML | uniform target syntax | source proof, strong domain, branch chart, finite jets |

The residual-transfer theorem is universal only for the linear rows. A
nonlinear divisor map, positive inequality fiber, or partial analytic
compiler needs a tangent, derived, or sheaf-like replacement before the same
language applies.

## 8. Metric gates

| change | canonical observer | metric observer | verdict |
|---|---|---|---|
| projective coordinate map | signed Jacobian and determinant line | pulled-back Gram | compatible, not identical |
| orientation reversal | sign retained | determinant square unchanged | sign is residual |
| coefficient reparameterization | exact semantic point | Gram congruence if metric transported | qualified covariance |
| Euclidean reset after reparameterization | exact semantic point | generally changes Gram | not invariant |
| secondary fold | same adjoint | kernel metric survives only if retained | lossy fold |

## 9. Proof and evidence levels

| label | meaning |
|---|---|
| general algebra | proved symbolically and, where proportionate, in Lean |
| external theorem | named published theorem consumed with source boundary |
| polygon structural | argument uses polygon flip or facet structure |
| finite exact | rational enumeration; no family classification inferred |
| declared extension | new typed constructor whose verifier and boundary are explicit |
| split | one subclaim proved and another blocked by a concrete obstruction |
| open | exact missing map and cheapest reopening retained |

## 10. Strong controls

- Raw EML is nonassociative even though its derived polynomial macros can
  share an associahedral proof carrier.
- The A522 positive fiber is a quadrilateral, rejecting the proposed
  \(\mathcal A_{k+3,k,2}\) simplex ladder.
- Target-corank-two Plücker divisors are quadratic, rejecting reuse of an
  affine wall matrix.
- A full second-stage kernel need not be reached; residual transfer uses
  \(\ker g\cap\operatorname{im}f\).
- Positive presentation restriction is not termwise divisible in its natural
  monomial basis.
- A Gram form changes when the ambient metric is reset rather than pulled
  back.

## 11. Reopening atlas

| priority | missing relation | cheapest decisive probe |
|---:|---|---|
| 1 | nonlinear divisor/Gale object | polarize the exact target-corank-two Plücker system and test a relation complex rather than affine rows |
| 2 | relative/Koszul double complex | construct one nontrivial boundary-secondary chain map and test the signed total square |
| 3 | relation-aware positive residue | use a 3-polytope facet whose presentation space is nontrivial |
| 4 | secondary boundary naturality | compare parent and facet secondary maps in the same higher-dimensional fixture |
| 5 | all-polygon presentation vertices | seek a structural proof or a non-cyclic oriented-matroid counterexample |
| 6 | residual Gram bundle | transport a nontrivial facet kernel with its normalization and metric |

The first two are the widest-impact frontier: one extends amplituhedron
geometry beyond affine fibers; the other turns the newly discovered Koszul
direction into a genuine relative proof calculus.

> **Freeze evidence, not ontology.**
