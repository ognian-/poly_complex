# Theory 47 — Effective–residual metric folds and orbital response

Status: promoted synthesis after Works 672–685. Date: 2026-09-01.

## 1. The metric question has changed

A nontrivial fold cannot preserve all ordinary source distances: two source
points in one fibre become one target point.  The correct question is not
whether geometry survives unchanged, but whether its loss has a typed and
compositional home.

The campaign establishes the following architecture in several independent
categories:

\[
\boxed{
S\longleftrightarrow(E_q(S),R_q(S))
\longrightarrow E_q(S).}
\tag{47.1}
\]

Here $S$ is a source with a declared fold $q$, $E_q(S)$ is the effective
object visible after elimination, and $R_q(S)$ is the residual needed to
reconstruct the declared source layer.  The first comparison is conservative
in its stated scope.  The second is an intentional forgetting.

This is not one new universal metric and $R_q$ is not one universal kind of
object.  The exact realizations found in the campaign include:

\[
\begin{array}{c|c|c}
\text{source}&E_q&R_q\\
\hline
\text{finite metric}&\text{quotient path metric}&\text{labelled fibre kernel/provenance}\\
\text{positive form}&\text{Schur form}&(G_{VV},A)\\
\text{semidefinite form}&\text{generalized Schur form}&(G_{VV},\ker G_{VV},[A])\\
\text{cellular operator}&\text{boundary energy response}&\text{interior presentation/harmonics}\\
\text{integral factor}&DD^{\mathsf T}&\text{lattice orbit and frame fibre}\\
\text{lifted path}&(\text{cost},\text{composite transport})&\text{edge word and face holonomy}.
\end{array}
\tag{47.2}
\]

The common theorem is therefore a calculus of **effective observation plus
typed residual**, not an identification of geometry, arithmetic, topology,
and computation.

## 2. Finite metric correspondence folds

Let $(X,d)$ be a finite metric space and $q:X\twoheadrightarrow Y$.  For
$F_y=q^{-1}(y)$, define the labelled fibre-pair kernel

\[
\mathcal K_q(y,z)=
\bigl(F_y\times F_z\xrightarrow{d}\mathbb R_{\ge0}\bigr).
\tag{47.3}
\]

The fibres partition $X$, so $\mathcal K_q$ reconstructs every labelled
entry of $d$.  This is the finite conservative baseline.  It is a
reindexing, not a compression.

The scalar release is obtained in two stages:

\[
w(y,z)=\min_{x\in F_y,x'\in F_z}d(x,x'),
\qquad d_q=w^*,
\tag{47.4}
\]

where $w^*$ is shortest-path closure.  Then $d_q$ is a metric and

\[
d_q(qx,qx')\le w(qx,qx')\le d(x,x').
\tag{47.5}
\]

Thus release is nonexpanding.  It is not conservative: quotient metrics,
unlabelled profiles, and even raw minima with their minimizing pairs have
explicit collisions.

Raw $w$ need not satisfy the triangle inequality.  The obstruction is a
phantom switch.  Two cheap consecutive quotient legs may use different
representatives of their shared fibre.  Path closure silently changes
between them at zero cost.

## 3. Provenance is the compositional metric residual

A lifted quotient path retains on each leg a source pair $(a_i,b_i)$.  Its
loose and charged lengths are

\[
L_0=\sum_i d(a_i,b_i),
\qquad
L_V=L_0+\sum_i d(b_i,a_{i+1}).
\tag{47.6}
\]

The difference is precisely the vertical metric information forgotten by
the scalar quotient.  Alternative witnesses combine idempotently and
sequential witnesses concatenate.  Loose and charged min-plus valuations are
both compatible with this finite provenance semiring.

Nested finite folds compose before and after valuation:

\[
\text{labelled kernel}
\longrightarrow
\text{path provenance}
\longrightarrow
\text{effective metric}.
\tag{47.7}
\]

The first object is conservative, the middle object explains the loss, and
the final object is small and compositional.  Composition of the last does
not reverse its loss.

## 4. Quadratic folds are exact completed squares

Let $C=H\oplus V$ and let

\[
G=\begin{pmatrix}G_{HH}&G_{HV}\\G_{VH}&G_{VV}\end{pmatrix}>0.
\]

Put

\[
A=G_{VV}^{-1}G_{VH},
\qquad
G_{\mathrm{eff}}=G_{HH}-G_{HV}G_{VV}^{-1}G_{VH}.
\tag{47.8}
\]

Then

\[
\boxed{
\|(h,v)\|_G^2
=\|h\|_{G_{\mathrm{eff}}}^2
+\|v+Ah\|_{G_{VV}}^2.}
\tag{47.9}
\]

Consequently $(G_{\mathrm{eff}},G_{VV},A)$ reconstructs $G$ exactly.  It
also identifies the optimum lift $v=-Ah$, the nonnegative correction on a
declared section, and the factorization laws

\[
\det G=\det G_{VV}\det G_{\mathrm{eff}},
\qquad
(G^{-1})_{HH}=G_{\mathrm{eff}}^{-1}.
\tag{47.10}
\]

The metric analogue of the finite switch cost is

\[
\Sigma=A^{\mathsf T}G_{VV}A\succeq0.
\tag{47.11}
\]

It records the energy lost when the declared section is used instead of the
optimal lift.

## 5. Nested folds and gauge

For $C=H\oplus M\oplus V$, staged and direct Schur elimination agree.  If
$A_V=(A_{VH}\ A_{VM})$ is the first coupling and $A_M$ the second, then

\[
A_{M\oplus V}=
\begin{pmatrix}
A_M\\ A_{VH}-A_{VM}A_M
\end{pmatrix}.
\tag{47.12}
\]

This composed residual reconstructs the same source as one-step elimination.

A section change $v_{\rm old}=v_{\rm new}+Sh$ acts by

\[
G_{\mathrm{eff}}'=G_{\mathrm{eff}},
\qquad G_{VV}'=G_{VV},
\qquad A'=A+S.
\tag{47.13}
\]

Thus coupling is a metric gauge field: it is necessary for reconstruction
relative to a splitting, but is not an absolute invariant.  Fold-preserving
block changes act covariantly; arbitrary mixing of retained and vertical
directions does not preserve the fold.

## 6. Singular folds retain a harmonic object

If $G\succeq0$ and $G_{VV}$ is singular, positivity forces

\[
\ker G_{VV}\subseteq\ker G_{HV},
\qquad
\operatorname{im}G_{VH}\subseteq\operatorname{im}G_{VV}.
\tag{47.14}
\]

Every solution of $G_{VV}A=G_{VH}$ gives the same effective form and the
same completed square, but solutions differ by a map into
$\ker G_{VV}$.  The intrinsic coupling is

\[
\boxed{
[A]\in
\operatorname{Hom}(H,V)/
\operatorname{Hom}(H,\ker G_{VV}).}
\tag{47.15}
\]

The minimizing lifts form $-Ah+\ker G_{VV}$.  Nested singular elimination
is associative at the effective level and on the quotient coupling class;
harmonic nullities add through the tower.

This is the first decisive metric gain for object per dimension.  A kernel is
not an implementation nuisance.  It is a residual object in its own degree,
required for coherent composition.

If the range condition fails, motion along a vertical null vector makes the
energy unbounded in one direction.  Printing a Moore–Penrose formula does not
repair the optimization problem.

## 7. Cellular response joins Morse and metric reduction

For a positive-semidefinite cellular operator $L$, retained boundary
values $u$, and eliminated interior values $v$,

\[
u^{\mathsf T}L_{\mathrm{eff}}u
=\min_v
\begin{pmatrix}u\\v\end{pmatrix}^{\!\mathsf T}
L
\begin{pmatrix}u\\v\end{pmatrix}.
\tag{47.16}
\]

On graph Laplacians this is the Dirichlet-to-Neumann/Kron response and
preserves effective resistance between retained vertices.

Discrete Morse reduction and metric elimination answer different questions.
A path of $n$ unit edges can collapse to the exact coarse incidence
$(-1,1)^{\mathsf T}$, but the surviving edge must receive conductance
$1/n$.  A new unit metric would give resistance $1$, not $n$.

Likewise, a chain isomorphism $F$ preserves Hodge geometry after metric
transport

\[
G_k'=F_k^{\mathsf T}G_kF_k,
\tag{47.17}
\]

not after silently replacing $G_k'$ by identity.  Subdivision provides the
same control: the refined top cell has effective metric $2$, while its
difference direction is the vertical residual.

## 8. Local metric geometry and attachment defects

For a Euclidean simplex based at vertex zero, squared distances reconstruct
the edge Gram form:

\[
G_{ij}=\frac{d_{0i}^2+d_{0j}^2-d_{ij}^2}{2}.
\tag{47.18}
\]

This one local object determines edge lengths, angle signatures, face
restrictions, and squared volume $\det G/(k!)^2$.  Cayley–Menger gives the
same volume, while Schur elimination factors it into effective and vertical
determinants.

When a cell metric and an interface metric do not attach isometrically, the
lost information is the symmetric defect form

\[
\Delta_J=J^{\mathsf T}G_{\rm cell}J-G_{\rm interface}.
\tag{47.19}
\]

It transforms by congruence.  Rank and inertia survive; an arbitrary scalar
norm does not.  This is the exact local answer to what a non-isometric fold
loses.

Curvature needs incidence.  Identical equilateral triangle metrics yield
positive, zero, or negative cone defect according to whether five, six, or
seven triangles meet.  Metric data and attaching data must therefore remain
adjacent but distinct.

## 9. Arithmetic metric fibres

For a full-rank integral factor $D\in\mathbb Z^{2\times3}$, set
$G=DD^{\mathsf T}$, let $\Gamma$ be the ambient signed-permutation group,
and retain the unmarked row-lattice orbit.  The marked factor orbits over this
base form

\[
\boxed{
\operatorname{Aut}_{\mathbb Z}(G)/H_D,}
\tag{47.20}
\]

where $H_D$ consists of metric frame automorphisms induced by ambient
signed permutations of $D$.

Thus $G$ is an effective real metric and the arithmetic residual is a
homogeneous frame fibre.  The Gram-plus-lattice observer is conservative
exactly when $H_D=\operatorname{Aut}_{\mathbb Z}(G)$.  This includes the
rigid primitive sector, but fixed-Gram collisions survive generally.

The explicit hidden partner outside the coordinate window proves that a
bounded census cannot turn absence into impossibility.  Arithmetic residuals
are often groupoid- or torsor-like, not matrices.

## 10. Metric-compatible transport and face holonomy

An oriented edge $e:u\to v$ carries

\[
(\ell_e,T_e),
\qquad T_e^{\mathsf T}G_vT_e=G_u.
\tag{47.21}
\]

Length adds and transport composes.  For a triangle,

\[
\epsilon_{012}=\ell_{01}+\ell_{12}-\ell_{02},
\qquad
H_{012}=T_{02}^{-1}T_{12}T_{01}.
\tag{47.22}
\]

The scalar excess and the conjugacy class of $H_{012}$ are independent
observers.  Edge compatibility does not imply flatness.  Under vertex gauge,
the raw holonomy conjugates at the basepoint.

For two oriented faces sharing an edge,

\[
H_{0123}=H_{023}H_{012}.
\tag{47.23}
\]

Nontrivial face holonomies may cancel, so outer flatness does not reconstruct
facewise flatness.  Here object per dimension is literal: edge transports
live on 1-cells, closed defects live on 2-cells, and incidence determines
their multiplication.

## 11. Orbital metric compression

Theory 46 classifies finite equivariant linear maps by diagonal orbitals.  A
metric specialization is immediate but nontrivial in practice.  If $H$
acts isometrically on $X$, then

\[
\boxed{
d(x,y)=\kappa([x,y]),
\qquad
\kappa:H\backslash(X\times X)\to\mathbb R_{\ge0}.}
\tag{47.24}
\]

The action plus $\kappa$ reconstructs the full labelled metric.  Unlike the
fibre kernel of Section 2, this can be a strict coordinate compression.  The
action remains essential; an unlabelled distance profile or guessed ordering
does not replace it.

For an equivariant chain complex with invariant positive forms $G_n$,

\[
d_n^\dagger=G_n^{-1}d_n^{\mathsf T}G_{n-1},
\qquad
\Delta_n=d_{n+1}d_{n+1}^\dagger+d_n^\dagger d_n,
\tag{47.25}
\]

and $\mathcal D=d+d^\dagger$ satisfies $\mathcal D^2=\Delta$.  Metrics,
incidence, adjoints, Hodge blocks, Dirac blocks, and harmonic kernels all lie
in the appropriate same- or cross-degree orbital modules.

Degreewise metrics alone still do not determine this package.  Signed
incidence and its coefficients are indispensable.

## 12. Orbital Schur theorem

The main new intersection combines the response fold of Section 7 with the
orbital compression of Section 11.

Let $H$ act on $C=R\oplus V$, let the splitting be $H$-stable, and let

\[
G=
\begin{pmatrix}G_{RR}&G_{RV}\\G_{VR}&G_{VV}\end{pmatrix}
\]

be an invariant positive form.  Each block is an equivariant kernel.  Its
inverse blocks remain equivariant, and

\[
\boxed{
G_{\mathrm{eff}}
=G_{RR}-G_{RV}G_{VV}^{-1}G_{VR}}
\tag{47.26}
\]

is an invariant kernel on $R$.  If $\star$ denotes orbital convolution,
then this computation can be performed without materializing the full
matrix:

\[
\boxed{
\kappa_{\mathrm{eff}}
=\kappa_{RR}
-\kappa_{RV}\star\kappa_{VV}^{-1}\star\kappa_{VR}.}
\tag{47.27}
\]

Hence orbital compression commutes with Schur elimination.

For a positive-semidefinite $G_{VV}$, the same statement holds under the
range condition using its invariant generalized inverse.  The remaining
coupling is the class modulo maps into $\ker G_{VV}$.  Nested elimination
and equivariant fold-preserving base change remain internal to the orbital
algebra.

This is the campaign's strongest compressed construction:

\[
\boxed{
\text{fold elimination}
+\text{ symmetry compression}
+\text{ cellular response}
+\text{ harmonic residual}.}
\tag{47.28}
\]

It does not apply to a non-$H$-stable splitting and does not license an
unchecked pseudoinverse.

## 13. Consequences for the lineages

The common adapter form (47.1) is exact in seven declared finite layers.

- **Poly complex.**  Incidence supports Schur/Kron response and transferred
  Hodge metrics; arithmetic labels and attaching geometry remain residual.
- **Fold.**  A fold is now simultaneously an effective observer and a
  residual transport law.  Nested folds compose in finite, quadratic,
  singular, cellular, and orbital sectors.
- **Factorization.**  Gram data becomes a metric shadow whose precise lost
  arithmetic object is the lattice/frame homogeneous fibre.
- **Object per dimension.**  Degree metrics, harmonic objects, cross-degree
  incidence, adjoints, and face holonomy now have distinct locations and
  composition laws.
- **ETP.**  Real Hodge geometry can be attached to its orbital chain layer,
  while integral boundaries retain torsion-born classes and Bocksteins.
- **EML.**  Jacobian pullback metrics give a first-jet shadow; value, domain,
  and logarithm sheet remain typed residuals.  Metric first jets do not erase
  branch topology.
- **Path/fold.**  Cost and composite transport coexist, but ordered witness
  provenance remains necessary.  This is compatible with Theory 46's path
  transfer rather than replacing it.
- **Reflection.**  The reflector may expose orbital tables, metric folds, or
  residual candidates.  An external checker remains the ingestion boundary.

These are gains in isolation as well as in unification: each lineage now has
a precise answer to what its metric observer preserves, what it forgets, and
how that loss composes.

## 14. The categorical shape

Equation (47.1) behaves like a scoped conservative presentation followed by a
forgetful observer.  Different realizations instantiate related categorical
patterns:

- finite provenance is a weighted witness object with idempotent valuation;
- positive quadratic folds are split extensions encoded by a completed
  square;
- singular folds replace a point-valued coupling by a quotient torsor;
- arithmetic factors form action-groupoid fibres;
- holonomy is a nonabelian closed-cell residual;
- orbital kernels form the equivariant relation algebra in which response
  can be computed.

No one of these descriptions is promoted as the ontology of all the others.
What is shared is a discipline:

\[
\boxed{
\text{type the fold}
\to\text{identify the effective observer}
\to\text{calculate its kernel}
\to\text{retain that kernel compositionally}.}
\tag{47.29}
\]

In a category where the observer is already conservative, the residual may
collapse.  In a category with symmetry, it may compress by orbitals.  In a
singular category, it may acquire a new harmonic degree.  The framework
therefore predicts the *shape* of missing information without prescribing
its substance in advance.

## 15. Validation boundary

The campaign froze 34 typed families and 321,433 literal records before any
cross-family property query.  The post-seal query identified cellular
boundary response and orbital-derived metrics as complementary routes and
led to the orbital Schur theorem.

Twenty-four scoped claims then survived 144 attacks covering hypothesis
deletion, residual erasure, converse inflation, variance erasure, adjacent
type substitution, and universalization.  A standard-library clean-room
reconstructed 34,467 mathematical panels and 43 compound checks without
importing campaign modules or replaying historical Works.

The following remain explicitly unpromoted:

- a universal metric or universal residual type;
- scalar conservativity of a nontrivial metric quotient;
- intrinsic unit metrics under arbitrary presentation changes;
- unchecked singular elimination;
- Gram classification of integral factors;
- curvature without incidence and normalization;
- action-free orbital coordinates;
- facewise flatness from an outer loop;
- recovery of ETP torsion or EML branch from a real first-order metric; and
- proof by reflective visibility.

## 16. Reopening frontier

The results point to a sharper successor than another metric census.  The
next problem is **residual transport beyond exact isometry**.

For a non-isometric attachment or fold, equation (47.19) already retains a
local defect form.  The open question is whether such defects admit a
compositional law compatible with:

1. nested Schur elimination;
2. orbital compression;
3. face holonomy and incidence;
4. arithmetic frame fibres;
5. Hodge transport across chain equivalences; and
6. quantitative bounds on lengths, angles, volumes, spectra, and condition.

A successful theory would not force a failed metric equality.  It would
produce a structured distortion residual—possibly a form, cocycle, or
higher cell—whose vanishing recovers Theory 47 and whose composition measures
exactly what a non-isometric fold loses.

That is the first frontier on which reflectivity can now search fruitfully:
the framework has enough internal effective/residual operations to propose
candidate defect-composition laws, while the external checker can test
positivity, congruence, incidence, and counterexamples before any ingestion.

> **Freeze evidence, not ontology.**
