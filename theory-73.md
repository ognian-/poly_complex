# Theory 73 — response jets are marked-forest information

Status: promoted scoped theory. Date: 2026-09-04.

## 1. The differentiated response object

Let \(G=(V,E,c)\) be a finite weighted undirected graph, let \(B\) be an
ordered boundary, and put \(I=V\setminus B\).  On a chart where \(L_{II}\)
is invertible,

\[
 L=A\operatorname{diag}(c_e)A^T,
 \qquad
 \Lambda_B=L_{BB}-L_{BI}L_{II}^{-1}L_{IB}.
\tag{73.1}
\]

Theory 73 enriches the Theory 72 response by its parameter jet, but retains
the boundary, gauge, coefficient domain, root-occurrence map, transition
frame, history, and deformation germ as independent typing data.  A jet is
always taken inside one fixed admissible chart; rank-changing fibres are not
silently crossed.

Let \(H_B\) be harmonic extension and
\(g_e=H_B^Ta_e\).  The first derivative remains

\[
 \partial_e\Lambda_B=g_eg_e^T.
\tag{73.2}
\]

If

\[
 S_{ef}=a_{e,I}^TL_{II}^{-1}a_{f,I},
\]

then differentiating the harmonic traces gives the mixed response jet

\[
 \boxed{
 \partial_f\partial_e\Lambda_B
 =-S_{ef}\bigl(g_fg_e^T+g_eg_f^T\bigr).}
\tag{73.3}
\]

The formula is symmetric in \(e,f\), kills the constant boundary vector in
each matrix slot, and is an edge-occurrence formula.  It does not identify
different occurrences carrying the same root label.

## 2. Directional curvature is negative, coordinate entries need not be

For a conductance direction \(\delta=(\delta_e)\), set

\[
 B_\delta=(\delta L\,H_B)_I
 =\sum_e\delta_ea_{e,I}g_e^T.
\]

Then

\[
 \boxed{
 D^2\Lambda_B[\delta,\delta]
 =-2B_\delta^TL_{II}^{-1}B_\delta\preceq0.}
\tag{73.4}
\]

Thus response is Loewner-concave in the positive conductances.  Its rank is
the rank of \(B_\delta\), hence at most
\(\min(|I|,|B|-1)\).  Individual mixed coordinate matrices may be
indefinite; (73.4) applies only after a single direction is assembled.
Degree-one homogeneity makes the radial direction a Hessian kernel.

The complete two-jet is natural under further admissible boundary folding:

\[
 J^2R_{B_0}=J^2\operatorname{Schur}_{B_1\to B_0}\circ J^2R_{B_1}.
\tag{73.5}
\]

Principal restriction without differentiated Schur correction fails.  The
chain rule, not endpoint equality, supplies the two-jet functor.

## 3. A singular fibre carries a deformation germ

Rank boundaries have several inequivalent local models.  Response may have
a removable limit while the interior Green operator diverges; it may cross
smoothly; or a signed coupled block may create a pole.  Even when two
families share the same singular fibre, their leading response slopes can
differ.

Therefore the singular datum is not only a fibre \(L_0\), but a typed germ

\[
 (L_t,\gamma,\operatorname{range},\operatorname{gauge},\operatorname{pole
 order}).
\tag{73.6}
\]

No universal ordinary jet is promoted across rank change.  Quotient jets,
meromorphic germs, and removable extensions remain separate future
adapters.

## 4. Root coordinates are a lossy diagonal pullback

For an occurrence-to-root map \(\rho:E\to R\), varying one root variable
varies all of its occurrences.  Consequently

\[
 \partial_{\rho}\Lambda
 =\sum_{e:\rho(e)=\rho}\partial_e\Lambda,
 \qquad
 \partial_{\rho}\partial_{\sigma}\Lambda
 =\sum_{\substack{e:\rho(e)=\rho\\f:\rho(f)=\sigma}}
   \partial_e\partial_f\Lambda.
\tag{73.7}
\]

This is exact, but it is not faithful.  Antisymmetric redistribution among
equally labelled occurrences can remain visible to the response while
vanishing in root-coordinate data.  Poly root labels and Coxeter packets
therefore index a pullback chart; occurrence incidence remains the parent.

## 5. Deletion/contraction differentiates response minors

Let a response minor be \(M=N/D\), where \(N\) is its typed signed forest
numerator and \(D=\Phi_B=\det L_{II}\) is the boundary-rooted-forest
partition.  Multiaffinity gives

\[
 Z=Z\setminus e+c_e Z/e,
\]

and hence

\[
 \partial_eM
 =\frac{N/e\,D-N\,D/e}{D^2}.
\tag{73.8}
\]

Deletion and contraction retain the boundary partition, orientation, and
edge occurrence.  General nonprincipal minors are signed forest objects and
are not probability distributions.

## 6. Tree partitions carry an information geometry

In logarithmic conductances \(\theta_e=\log c_e\), the spanning-tree
partition is

\[
 \tau(\theta)=\sum_T\exp\!\left(\sum_{e\in T}\theta_e\right).
\tag{73.9}
\]

Every derivative of its log is a joint cumulant of tree indicators:

\[
 \partial_{e_1}\cdots\partial_{e_k}\log\tau
 =\kappa_T(1_{e_1},\ldots,1_{e_k}).
\tag{73.10}
\]

At order two this is the covariance/Fisher metric.  Its kernel contains one
simultaneous log-scale direction for every graphic-matroid component, and
its rank is \(|E|\) minus the number of those components.  One-sums split
the metric and all mixed cumulants across components vanish.  At order three,
distinct-edge cumulants are oriented transfer-cycle sums; fourth and higher
orders retain information not determined by pair covariance.

After quotienting the scale gauges, this is a Hessian metric.  Its lower
Levi-Civita symbols satisfy

\[
 \Gamma_{ijk}=\tfrac12\kappa_{ijk}.
\tag{73.11}
\]

Finite panels show nonzero curvature built quadratically from third
cumulants.  The all-size curvature/Plücker intersection remains an open
frontier rather than a promoted part of Theory 73.

## 7. EML and Kähler jets meet the forest tower

An EML-derived positive edge potential can be pulled back along incidence.
For the exact two-edge fixture,

\[
 \Phi(u,x,v)=2e^{x-u}+8e^{v-x}
\]

has an interior critical section whose reduced potential is
\(F(v-u)=8e^{(v-u)/2}\).  Its Hessian equals the series response.  More
generally, incidence-factorized potentials have Laplacian Hessians and their
critical-section reduction is Schur response.

The same finite EML language represents a positive partition function by
log-sum-exp.  Its first through fourth jets agree with the corresponding
forest cumulants.  Nonlinear parameter maps contribute the acceleration
term in the second-order chain rule; it survives even when the radial
response Hessian vanishes.  EML supplies analytic macros, incidence supplies
gauge geometry, and positive finite ensembles supply information semantics.

## 8. Jets descend only with overlaps and transition germs

For two typed charts with common overlap, assemble before eliminating the
seam:

\[
 J^2R_{U\cup V}
 =J^2\operatorname{Schur}_{\rm seam}
  \bigl(J^2R_U+J^2R_V-J^2R_{U\cap V}\bigr).
\tag{73.12}
\]

Overlap subtraction is visible at second order.  If local response frames
are related by \(P(t)\), then

\[
 d(P^T\Lambda P)
 =P^T(d\Lambda)P+(dP)^T\Lambda P+P^T\Lambda(dP).
\tag{73.13}
\]

The last two terms are the transition connection.  Two frame germs can have
the same value and different tangents.  A covariant derivative cancels a
pure-gauge defect; a nonzero raw second frame jet is not by itself curvature.

## 9. ETP and Work2 resolve proof from information history

Differentiating the completion-of-squares identity coefficientwise produces
ETP response-jet proof cells without increasing ETP cell rank.  Jet order is
an enrichment, not geometric dimension.  The local syzygies remain exact.

Every admissible Work2 elimination history factors the rooted-forest
determinant into Schur pivots:

\[
 d^k\log\Phi_B=\sum_r d^k\log p_r
\quad(k=1,2\text{ in the frozen history panels}).
\tag{73.14}
\]

The total is history-independent, while its pivot-local allocation varies.
Those allocation differences have zero holonomy around the tested
permutohedral squares and braid hexagons.  The terminal jet descends to the
path graph associahedron; raw allocations need an additional quotient or
remain on the schedule cover.  Flatness does not erase histories or create a
parent event.

## 10. Representation-theoretic tests become constructive

A set-natural 0-Hecke action need not preserve a response metric.  A
fibre-symmetric blowup repairs the bounded panels: replace every macro edge
\(a-b\) by complete bipartite microedges of weight

\[
 \frac{w_{ab}}{|F_a||F_b|}.
\tag{73.15}
\]

For the fibre incidence matrix \(Q\), fibre-size matrix \(M\), and averaging
projector \(E=QM^{-1}Q^T\),

\[
 Q^TLQ=\bar L,
 \qquad LQ=QM^{-1}\bar L,
 \qquad EL=LE.
\tag{73.16}
\]

Boundary responses and their macro two-jets pull back exactly.  The raw
0-Hecke action remains nonmetric; the repair is a new realization, not a
retroactive identification.

For a positive Solomon fusion row with multiplicities \(n_i\), the same data
is the tree distribution of a two-vertex parallel-edge graph.  The potential

\[
 \Psi_n(z)=s\log\frac{\sum_i n_i e^{z_i}}s
\]

satisfies \(D^k\Psi_n=s\kappa_k\).  Its Hessian is the fusion-star response,
and associatively grouped histories obey total covariance and total third-
cumulant laws while retaining different conditional mixtures.

## 11. Grounded response is relative forest information

Let \(\Phi_B=\det L_{II}\) and let \(\tau_G\) be the spanning-tree
partition.  Ground any \(b\in B\).  The block determinant and matrix-tree
theorem give

\[
 \boxed{
 \det\Lambda_B^{\widehat b}=\frac{\tau_G}{\Phi_B}.}
\tag{73.17}
\]

Therefore, at every information order,

\[
 \boxed{
 \partial_{e_1}\cdots\partial_{e_k}
 \log\det\Lambda_B^{\widehat b}
 =\kappa_T(e_1,\ldots,e_k)
  -\kappa_{F_B}(e_1,\ldots,e_k).}
\tag{73.18}
\]

The response determinant is not a third unrelated metric.  It is the tree
information remaining after subtracting the boundary-rooted-forest ensemble
already absorbed by the fold.  Its radial first derivative is \(|B|-1\),
and all higher radial derivatives vanish.

## 12. Relative dimension carries an information cocycle

For nested admissible boundaries \(B_0\subset B_1\subset B_2\) with a
common ground, write

\[
 I_B=J^\infty_\theta\log\det\Lambda_B^{\widehat b},
 \qquad C(B_2\to B_1)=I_{B_2}-I_{B_1}.
\]

Then

\[
 C(B_2\to B_1)
 =J^\infty_\theta(\log\Phi_{B_1}-\log\Phi_{B_2})
\tag{73.19}
\]

and

\[
 \boxed{C(B_2\to B_0)=C(B_2\to B_1)+C(B_1\to B_0).}
\tag{73.20}
\]

This is the semantic law sought by object-per-dimension: a rank-skipping
attachment carries the information removed at that relative fold.  The
cocycle is signed—its Hessian increments are not universally positive.

The relative address is consequently refined to

\[
 O(D;a,b,e,q,r;j,p,k\mid C;\Gamma,\gamma),
\tag{73.21}
\]

where \(p\) is parameter rank, \(k\) information/cumulant order,
\(\Gamma\) chart guards, and \(\gamma\) a deformation germ.  At a
log-partition adapter \(j\) and \(k\) can correspond, but the grammar never
infers either from the other.  Along one observer flag \(b+e\) remains
constant.

## 13. The full response matrix is marked-grove information

For distinct \(i,j\in B\), let \(\Psi_{ij\mid B}\) be the weighted sum of
spanning groves whose boundary partition has one nonsingleton block
\(\{i,j\}\), all other boundary vertices being singletons.  The bordered
Schur determinant and oriented all-minors theorem give

\[
 \boxed{
 q_{ij}:=-\Lambda_B(i,j)=\frac{\Psi_{ij\mid B}}{\Phi_B}.}
\tag{73.22}
\]

On a positive chart with \(\Psi_{ij\mid B}>0\), logarithmic differentiation
gives the all-order marked-grove law

\[
 \boxed{
 \partial_{e_1}\cdots\partial_{e_k}\log q_{ij}
 =\kappa_{G_{ij\mid B}}(e_1,\ldots,e_k)
  -\kappa_{F_B}(e_1,\ldots,e_k).}
\tag{73.23}
\]

The off-diagonal bodies and jets determine the entire response because

\[
 \Lambda_{ii}=\sum_{j\ne i}q_{ij},
\tag{73.24}
\]

and differentiation commutes with the finite sum.  Diagonal logarithms are
mixtures of channels, not individual pair-grove cumulants.  If \(\Psi=0\),
the rational identity (73.22) remains valid while (73.23) is not formed.

This is the central unification of Theory 73: the matrix response is a
boundary-indexed atlas of relative forest-information channels.

## 14. Trees factor through a tree of groves

Regard \(\Lambda_B\) as the Laplacian of the effective complete boundary
graph, allowing zero edge weights, with conductances \(q_{ij}\).  Apply the
matrix-tree theorem to this effective graph and compare with (73.17).  The
denominators clear to give

\[
 \boxed{
 \tau_G\Phi_B^{|B|-2}
 =\sum_{T\text{ spanning tree on }B}
   \prod_{\{i,j\}\in T}\Psi_{ij\mid B}.}
\tag{73.25}
\]

This is a polynomial identity.  It says that a global tree can be refactored
as a boundary tree assembled from pair-marked grove channels, with
\(\Phi_B^{|B|-2}\) correcting the interior denominator shared by those
channels.  It is simultaneously:

- a poly identity between positive coefficient polynomials;
- a factorization through marked forest pieces;
- a fold identity for an eliminated interior;
- a metric identity for the effective boundary Laplacian; and
- an object-per-dimension composition law on boundary attachments.

A coefficientwise census checked all 435 boundary charts of all 43 connected
labelled graphs through four vertices and compared 1,881 coefficients.
The all-size claim follows from the two matrix-tree applications, not from
that census.

## 15. Reflection was an instrument, never the judge

Native work preceded search.  The response/forest proof forest retains twelve
routes and five exactly expandable macros.  The global chart was extended to
117 nodes, 204 adapters, 60 higher cells, and 49 residuals; its grammar had
93 productions, including six explicit review requests.  Seven mathematical
sieves rejected universal flag positivity and residual faithfulness,
redirected nonzero history holonomy to a flat connection, and kept marked
groves, information curvature, and Plücker jets live.

Blind ranking saw sixteen anonymous candidates and 1,417 compatible routes.
It selected `X011` with zero theorem authority.  Reveal identified marked
pair groves.  A standard-library clean room then checked all 937 boundary
pairs in the bounded graph census: 766 nonzero fourth-order jets, 171 zero
strata, and 435 full matrix reconstructions all agreed.  A structural proof
and fourteen hostile panels governed promotion.

Feedback produced a child atlas with 124 nodes, 221 adapters, 64 higher cells,
and 54 residuals, plus a 99-production grammar.  The historical unproved
request remains alongside its certified successor.  Information curvature,
Plücker jets, rejected candidates, attacks, and all proof paths remain
search-visible.

## 16. Exact boundary of the promoted theory

The response and tree-of-groves identities are algebraic on finite symmetric
undirected networks wherever \(L_{II}\) is invertible.  Their positive
information interpretation additionally requires positive weights and a
nonzero marked numerator.  Fourteen hostile panels establish that:

1. zero pair channels have no logarithmic chart;
2. signed weights retain ratios but lose probability and real-log semantics;
3. zero pivots require quotient or germ data;
4. repeated labels sum but do not recover parallel occurrences;
5. changing the boundary changes the grove ensemble;
6. nonlinear coordinates require acceleration terms;
7. directed nonsymmetric forms need another matrix-tree theory;
8. diagonal response is a channel mixture;
9. the exponent \(|B|-2\) in (73.25) is sharp;
10. determinant information is a boundary-tree log-sum, not a sum of all
    pair logs;
11. flag cocycles are not positivity orders;
12. nonprincipal minors retain orientation and sign;
13. a finite update is not determined by a truncated local jet; and
14. infinite graphs and hypergraph incidence remain open adapters.

These boundaries are frozen evidence, not permanent prohibitions.

## 17. Unified consequence and next frontier

Theory 73 strengthens every primary lineage without collapsing them.

- **Poly** supplies incidence and the coefficientwise grove polynomials.
- **Factorization** supplies deletion/contraction, rooted denominators, marked
  numerators, and the tree-of-groves identity.
- **Fold** supplies Schur response, relative functoriality, and the observer-
  flag information cocycle.
- **EML/Kähler** supplies finite analytic potentials whose higher jets become
  cumulants only after typed incidence and positivity adapters.
- **ETP** supplies local differentiated proof cells.
- **Work2** supplies global elimination histories and flat allocation
  connections.
- **Object-per-dimension** supplies independent boundary, elimination, jet,
  information, history, and deformation coordinates.
- **Coxeter/representation theory** supplies root aggregation, Solomon
  information ensembles, and guarded 0-Hecke blowup tests.

The most valuable next frontier is a **Grove--Plücker information geometry**.
It should combine the two retained runners-up: derive the Fisher connection
and curvature of marked grove channels on gauge quotients, and determine how
oriented response-minor Plücker identities organize those channels into
associahedral or cluster charts.  A transverse lane should test typed Čech
descent and boundary-fold transport of the marked channels.  Root/Cambrian,
Solomon, and lumpable 0-Hecke specializations should be used as pressure
tests; singular zero strata should be retained for later valuation,
completion, condensed, and perfectoid adapters.

The governing principle remains unchanged:

> **Freeze evidence, not ontology.**
