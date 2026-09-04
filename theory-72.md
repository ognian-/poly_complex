# Theory 72 — Dirichlet--Stasheff networks and harmonic sensitivity

Status: promoted scoped theory. Date: 2026-09-04.

## 1. Elimination has a typed boundary value

Let `N=(V,E,c,rho)` be a finite weighted graph, where `rho` may label edge
occurrences by roots or other semantic generators.  Choose an ordered
boundary `B` and write `I=V\B`.  Its Laplacian and boundary response are

\[
 L_N=A\,\operatorname{diag}(c_e)A^T,
 \qquad
 \Lambda_B=L_{BB}-L_{BI}L_{II}^{-1}L_{IB}.
\tag{72.1}
\]

The promoted object is not the bare matrix.  It is

\[
 \mathcal R(N,B)=
 (B_{\rm ordered},\ k,\ \langle\mathbf1\rangle,
  \Lambda_B,\Gamma,\mathcal H,\mathcal P),
\tag{72.2}
\]

where `k` is the coefficient domain, `Gamma` contains invertibility,
positivity, domain, and branch guards, `H` retains elimination history, and
`P` retains root/occurrence provenance.  Boundary permutations conjugate the
matrix; they are not silent equalities of typed response objects.

For a positive connected network and nonempty boundary, `L_II` is positive
definite and

\[
 u_B^T\Lambda_Bu_B
 =\min_{u|_B=u_B}u^TL_Nu.
\tag{72.3}
\]

Consequently `Lambda_B` is symmetric positive semidefinite, kills the
constant boundary vector, and has rank `|B|-1`.  Five rational networks and
twenty-five independent energy evaluations verify this exact convention.

## 2. Schur folding is strictly functorial, histories are not identified

For nested admissible ordered boundaries

\[
 B_0\subseteq B_1\subseteq B_2,
\]

block Gaussian elimination gives

\[
 R(B_2\to B_0)
 =R(B_1\to B_0)\circ R(B_2\to B_1).
\tag{72.4}
\]

Thus response is a partial contravariant functor from the boundary-inclusion
poset to quadratic forms with Schur morphisms.  It is partial because every
ordinary eliminated block must be invertible.  A rank-`k` fold equals every
admissible chain of `k` rank-one folds.

The response equality is strict, but elimination paths remain distinct.
Completing a positive star produces the star--mesh weights

\[
 c_{ij}=\frac{c_i c_j}{\sum_kc_k},
\tag{72.5}
\]

and grounded determinants factor through the eliminated pivot.  These are
semantic identities.  A path's pivot order and intermediate forms are
history data and require their own cells.

## 3. Singular response is a quotient theorem, not an automatic inverse

If an interior component floats, `L_II` is singular.  On compatible boundary
forcing, any generalized solution gives the same quotient response, with one
gauge line per floating component.  A coupled signed singular block can
instead fail the range condition, so no response exists for arbitrary
boundary data.  Moreover, an invertible block may admit an elimination order
with a zero scalar pivot.

Therefore ordinary inverse, range-compatible quotient, scalar-pivot history,
and Moore--Penrose choices are separate types.  Theory 72 promotes no
unconditional pseudoinverse formula.

## 4. Root-labelled Cambrian networks exceed scalar impedance

Type `B3`, `B4`, and `I2(m)` Cambrian cover graphs carry edge occurrences
whose relative inversion packet agrees with the edge-root support.  In type
`B`, roots can repeat across occurrences, so incidence cannot be recovered
from a root monomial alone.  Nested full, branch, and endpoint boundaries
obey (72.4); a prime-weight chart can make root identities observable, but
those primes are not intrinsic Coxeter lengths.

Boundary response is deliberately nonfaithful.  Series label order, parallel
decomposition, dangling rooted branches, and star--mesh interiors can have
the same response.  Full-boundary response reconstructs a fixed simple
weighted graph only after its vertex set, port order, graph class, and
injective weight encoding have been supplied.

The root-labelled network is therefore the parent object.  Scalar
impedance, response, root monomial, and packet cardinality are different
observers with explicit kernels.

## 5. Elimination has four nearby coherence geometries

Four hidden vertices have `24` raw pivot schedules.  Adjacent transpositions
form the three-dimensional permutohedron boundary with `36` edges, six
commutation squares, and eight braid hexagons.  Its Euler characteristic is
two.  This is the geometry of **order**.

Four series modules in a fixed order have five binary bracketings.  Series
conductance

\[
 a\star b=\frac{ab}{a+b}
\tag{72.6}
\]

is associative on its guarded domain, and the five equal evaluations occupy
the Stasheff pentagon.  This is the geometry of **bracketing**.

Quotienting raw schedules by recursive elimination trees produces the graph
associahedron: `P4` gives the associahedron, `C4` the cyclohedron, `K1,3` the
stellohedron, and `K4` the permutohedron.  This is the geometry of
**dependence**.  Only the vertex quotient and one-skeleton were independently
reconstructed; a full face-lattice theorem is not claimed.

Finally, forgetting three optional boundary observers gives eight response
objects, twelve cover folds, six commuting squares, and one Boolean cube.
This is the geometry of **observation**.  Order, bracketing, dependence, and
observation cells must not be identified merely because their terminal
responses agree.

## 6. Work2 and ETP retain complementary elimination information

Completion of one quadratic pivot is the identity

\[
 Q(u,x)=Q_{\rm Schur}(u)
       +p\left(x+p^{-1}b^Tu\right)^2.
\tag{72.7}
\]

This is a declared ETP proof cell.  Two pivot orders have different residual
decompositions whose totals agree, giving an exact syzygy and a square cell.
The series associator similarly fills the declared ETP pentagon.

Work2 records a different layer.  Its 24 parented schedules, 36 swaps,
fourteen square/hexagonal faces, and one top cell form a cellular ball.  The
unfilled boundary has rational homology `(1,0,1)`; the parented top event
kills the sphere and gives `(1,0,0,0)`.  ETP retains why adjacent calculations
are equal.  Work2 retains the common source, event order, intermediate states,
and global filler.  Neither is reconstructed by `Lambda_B`.

## 7. Response minors are signed forest objects

For equal-size ordered boundary subsets `P,Q`, with interior `I`,

\[
 \det\Lambda_B[P,Q]
 =\frac{\det L[I\cup P,I\cup Q]}{\det L[I,I]}.
\tag{72.8}
\]

Expanding the numerator through oriented incidence gives a signed sum of
boundary-rooted forests.  The denominator is the boundary-rooted forest
partition function, and the maximal principal numerator is the spanning-tree
polynomial.  In the three-port fixture, 195 contributing forest terms include
88 negative terms.  Sign and boundary partition are therefore load-bearing.

Forest supports form the graphic matroid independence complex.  Their
exterior face algebra is associative and graded commutative, giving a guarded
adjacency to Hochster support, not an identification with Hochster Tor.
One-sums factor their spanning-tree polynomials.  Substituting repeated root
labels can merge distinct occurrence monomials and change coefficients; a
collision receipt is required.

## 8. Boundary response composes and descends

To glue two black-boxed networks, embed their response forms on the pushout
port set, add them, and Schur-eliminate the common interface.  This agrees
with direct gluing and is associative wherever the interface block is
admissible.  Parallel networks add response forms.  A finite-conductance
identity wire is not inferred, so the proven chart is guarded and nonunital.

For overlapping charts, private interiors may be eliminated locally, but a
shared seam must remain until Čech assembly.  In the two-chart theorem,

\[
 Q_{U\cup V}=Q_U+Q_V-Q_{U\cap V},
\tag{72.9}
\]

and only then is the seam Schur-folded.  Omitting the overlap term duplicates
conductance.  If the overlap has automorphisms, its transition is part of the
descent datum: the overlap edge is port-swap invariant, yet the wrong swap
changes the outer response.  Conjugacy scalars do not determine stacky
descent.

## 9. Representation and Kähler charts attach through Hessians

A true network automorphism supplies five compatible maps: stable splitting,
Laplacian intertwining, boundary projection, inclusion, and harmonic
extension.  Natural 0-Hecke quotient maps in five bounded Coxeter panels are
idempotent but fail Laplacian intertwining and Dirichlet isometry.  Set
naturality is not metric covariance; weighted lumping or correspondences
remain open repairs.

Solomon fusion multiplicities `n_i` form a conductance star.  Its full
boundary sees all multiplicities, while eliminating the center gives

\[
 \operatorname{diag}(n)-\frac{nn^T}{s}
 =s\bigl(\operatorname{diag}(p)-pp^T\bigr),
 \quad s=\sum_i n_i,\quad p_i=n_i/s.
\tag{72.10}
\]

This is the scaled Hessian of log-sum-exp and a canonical covariance metric
on the fusion ambiguity.  Fusion associativity is not electrical series
composition; their carriers remain distinct.

More generally, for an edge-separable potential

\[
 \Phi(z)=\sum_e\phi_e(z_u-z_v),
 \qquad
 \operatorname{Hess}\Phi
 =A\operatorname{diag}(\phi_e'')A^T.
\tag{72.11}
\]

Along a nondegenerate interior critical section, the reduced Hessian is its
Dirichlet response, and a grounded Hessian determinant is the weighted tree
polynomial.  This is an exact local Kähler-compatible chart, not a global
Kähler, curvature, or source-conjecture theorem.

## 10. EML gains metric geometry only through incidence

For `E(x,y)=exp(x)-Log(y)`,

\[
 dE=e^x dx-\frac{dy}{y},
 \qquad
 d^2E=e^x(d^2x+dx^2)-\frac{d^2y}{y}+\frac{dy^2}{y^2}.
\tag{72.12}
\]

At `(0,1)` the raw Hessian is `diag(1,1)`: it is full-rank and does not kill
the constant vector.  It is not a graph Laplacian.  The derived symmetric
edge macro

\[
 \psi(t)=E(t,1)+E(-t,1)=e^t+e^{-t}
\tag{72.13}
\]

changes this only because `t=z_u-z_v` is an incidence pullback.  Summing the
edge macros gives (72.11); at the zero section the Hessian is exactly `2L_c`
and its reduced Hessian is `2Lambda_B`.  EML supplies an analytic potential;
incidence supplies gauge geometry; Schur supplies the relative fold.  Domain
and logarithm-branch packets remain separate.

## 11. Object-per-dimension becomes a relative multi-axis address

The network campaign refines the earlier address to

\[
 \boxed{O(D;a,b,e,q,r,j\mid C)},
\tag{72.14}
\]

where `D` is support colour, `a` operation arity, `b` boundary rank, `e`
cumulative eliminated rank, `q` chain degree, `r` coherence degree, `j` jet
order, and `C` the coefficient carrier.  On a fixed observer flag,

\[
 b+e=\text{constant}.
\tag{72.15}
\]

Gluing and forest minors obey different laws: gluing along `g` ports changes
`b` and `e` by the interface formula, while a `k`-minor numerator has forest
degree `|I|+k`.  Jet order two enriches coefficients but does not become cell
dimension.  The conservation law is local to a fixed carrier; it is not a
master grading.

## 12. Reflection exposed harmonic sensitivity

The global atlas now has 98 nodes, 163 adapters, 48 higher cells, 40 residual
species, and 67 grammar productions.  Seven matrix-valued sieves retain 29
pass, reject, and redirect cases.  Blind search ranked fourteen anonymous
candidates and retained 184 compatible routes.  It selected `X006` with no
theorem authority.  Only afterward did reveal identify edgewise response
sensitivity.

Let

\[
 H_B=\begin{pmatrix}1_B\\-L_{II}^{-1}L_{IB}\end{pmatrix},
 \qquad g_e=H_B^Ta_e.
\tag{72.16}
\]

On a fixed-boundary invertible Schur chart,

\[
 \boxed{
 D\Lambda_B[\delta c]
 =\sum_e\delta c_e\,g_e g_e^T,
 \qquad
 \partial_{c_e}\Lambda_B=g_e g_e^T.}
\tag{72.17}
\]

Indeed `Lambda_B=H_B^TLH_B`.  When differentiated, both terms containing
`dH_B` vanish: `dH_B` has zero boundary trace and `LH_B` has zero interior
part.  The surviving term is `H_B^T(dL)H_B`.

The standard-library clean room reconstructed the formula by dual-number
Schur differentiation on all 43 connected labelled simple graphs with two
through four vertices, all 601 nonempty boundaries, and 2,226 edge tests.
No discrepancy occurred.

Over ordered real coefficients, every coordinate derivative is positive
semidefinite of rank at most one and kills the constant boundary vector.
Degree-one homogeneity gives

\[
 \sum_e c_e\partial_{c_e}\Lambda_B=\Lambda_B.
\tag{72.18}
\]

If `B0` is obtained by a further admissible fold from `B1`, the fine harmonic
drop covector pulls back to the coarse one.  Hence (72.17) is natural under
the relative response functor.  This connects differential jets directly to
fold, rather than merely comparing their final values.

## 13. The determinant shadow is a tree-information metric

Ground one vertex and let

\[
 \tau(c)=\det L_{\rm grounded}
        =\sum_T\prod_{e\in T}c_e.
\tag{72.19}
\]

Jacobi differentiation and the matrix-tree theorem give

\[
 c_e\partial_{c_e}\log\tau
 =c_eR_{\rm eff}(e)
 =\Pr_c(e\in T).
\tag{72.20}
\]

With logarithmic conductances `theta_e=log c_e`,

\[
 \operatorname{Hess}_{\theta}\log\tau
 =\operatorname{Cov}_c(1_{e\in T},1_{f\in T}).
\tag{72.21}
\]

Thus the same arranged incidence has three compatible second-order readings:
rank-one boundary sensitivities, forest/minor factorizations, and a
positive-semidefinite information metric on spanning trees.  The clean room
checked all 154 edge-leverage identities and 592 covariance entries in its
bounded graph family.

## 14. Exact hostile boundary

Eight tempting extensions fail.

1. A joint edge direction can have rank greater than one.
2. A repeated root label sums occurrence derivatives and can have rank two.
3. A dangling edge can have zero sensitivity and remain unreconstructed.
4. A decreasing nonlinear parameter multiplies the outer product by a
   negative derivative.
5. Finite response differences contain nonlinear residuals.
6. A rank-changing interior can create a response pole.
7. Complex transpose symmetry does not imply Hermitian positivity.
8. Changing the boundary changes matrix type and requires a relative adapter.

The algebraic factorization (72.17) survives signed real weights while the
interior block is invertible, but the minimizing-energy interpretation may
fail.  Positive-semidefinite and Loewner conclusions require an ordered real
domain.  Singular quotient sensitivity and topology-changing families are
not promoted.

## 15. Unified consequence and next frontier

Theory 72 realizes the frontier proposed by Theory 71.  A single arranged
complex now supports four transformations without collapsing them:

\[
\begin{array}{ccl}
\text{incidence}&\longmapsto&\text{Hessian/Laplacian},\\
\text{interior elimination}&\longmapsto&\text{boundary response},\\
\text{determinants}&\longmapsto&\text{signed forests},\\
\text{rewrite choices}&\longmapsto&\text{higher history cells}.
\end{array}
\tag{72.22}
\]

Differentiation makes this structure active: an individual incidence
occurrence leaves a rank-one boundary trace, and determinant folding turns
the same trace into tree inclusion probability.  Poly supplies the
coefficient and incidence algebra; factorization supplies forest and tree
supports; fold supplies Schur functoriality; EML and Kähler charts supply
analytic Hessians; ETP supplies proof syzygies; Work2 supplies parented
coherence; object-per-dimension supplies the relative address; Coxeter roots
and Solomon fusion supply labelled and representation-theoretic tests.

The next campaign should develop a **response-jet and forest-information
connection**.  It should classify mixed second response derivatives, compare
them with tree-edge covariance and deletion/contraction, test Čech descent of
jets, and ask whether the connection/curvature of the response bundle is
encoded by Work2/graph-associahedral history cells.  Singular quotient jets,
weighted 0-Hecke lumpability, higher Čech cocycles, and global Kähler,
condensed, or perfectoid realizations remain guarded frontiers.

> **Freeze evidence, not ontology.**
