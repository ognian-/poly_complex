# Theory 59 — Persistent proof geometry and guarded Kähler sectors

Status: scoped synthesis through Work 909. Date: 2026-09-03.

Theory 58 described witness transport as a stratified relation over the
global relation complex.  Works 897–908 asked two sharper questions.  First,
does finite witness ambiguity possess an intrinsic object which composes and
can audit reflective proof compression?  Second, can that stronger proof
geometry make honest progress on the open interfaces in *Towards
Categorical Kähler Geometry* without mistaking finite evidence for the
paper's conjectures?

The answer to both is yes.  The common object is a two-term witness complex;
the Kähler progress consists of three proved sectors, one strong phase
reduction, and a new metric-to-phase adapter.  None of the source paper's
global conjectures is declared solved.

## 1. Scoped persistent-witness theorem

Let

\[
w:W\longrightarrow T
\]

be any map of finite sets, interpreted as witnesses addressing typed
targets.  Over a field `k`, freely linearize it:

\[
\boxed{
\mathcal D(w)=
\bigl[k[W]\xrightarrow{\partial_w}k[T]\bigr],
\qquad e_x\longmapsto e_{w(x)}.}
\tag{59.1}
\]

If `m_t=|w^{-1}(t)|`, the fibre splitting of (59.1) gives

\[
\boxed{
\dim H_1\mathcal D(w)=\sum_t\max(m_t-1,0),
\qquad
\dim H_0\mathcal D(w)=|\{t:m_t=0\}|.}
\tag{59.2}
\]

Thus degree one is witness ambiguity and degree zero is target noncoverage.
The complex is acyclic exactly when every target has exactly one witness.
Its Euler index

\[
\dim H_1-\dim H_0=|W|-|T|
\tag{59.3}
\]

is compositional but strictly lossy: nonzero `H_1` and `H_0` can cancel.

For composable finite maps `q:X->Y` and `p:Y->Z`, the mapping-cone/snake
calculus supplies

\[
0\to\ker q\to\ker(pq)\to\ker p
\xrightarrow{\delta}\operatorname{coker}q
\to\operatorname{coker}(pq)\to\operatorname{coker}p\to0.
\tag{59.4}
\]

Writing `C=rank(delta)`, ambiguity and void obey the balanced laws

\[
\boxed{
A(pq)=A(q)+A(p)-C,
\qquad
V(pq)=V(q)+V(p)-C.}
\tag{59.5}
\]

The same correction occurs in both degrees, which explains why it disappears
from the signed index.  Equations (59.1)–(59.5), together with the requirement
that the actual typed witness map be retained, form the **scoped
persistent-witness theorem**.

The theorem is universal for finite set maps and their free linearizations.
It is not automatically a theorem about arbitrary ∞-categories, analytic
moduli, derived stacks, or semantic proof realizations.

## 2. Factorization and compression are native instances

For a direct lift set `D`, let `P` be the set of witnessed factorizations
through a chosen middle object.  Pasting supplies `P->D`; hence

\[
\mathcal D_{\rm fact}=\bigl[k[P]\to k[D]\bigr].
\tag{59.6}
\]

Its `H_1` records multiple middle factorizations and its `H_0` records direct
lifts which fail to factor.  In a finite torsor fibre, `H_1` is the
augmentation module.  An invariant average splits it only when the group
order is invertible in `k`; a basis section is not a canonical semantic
choice.

Proof compression has exactly the same audit.  If `R` is the append-only set
of discovered proof routes and `V` a family of compressed references, the
expansion map gives

\[
\mathcal D_{\rm comp}=\bigl[k[V]\to k[R]\bigr].
\tag{59.7}
\]

Then `H_1` detects duplicate references and `H_0` detects omitted source
proofs.  Compression is provenance-complete and unambiguous exactly when
(59.7) is acyclic.

Work 899 realizes the source `R` by an exact minimal acyclic proof forest.
A depth-twelve binary family has 4,096 routes but thirteen shared states;
every route still has a deterministic address and exact rank/unrank
reconstruction.  Certified, candidate, and obstructed paths occupy separate
typed fibres.  Higher comparison cells relate paths but never delete them.

Work 900 then makes proof macros transparent views.  Frequency proposes a
macro; a source-isolated checker verifies its exact expansion, typed
boundary, and guards.  Shortest, Pareto, and diverse proofs are simultaneous
views of the same retained carrier.  This is proof compression without proof
erasure.

## 3. Finite obligations are witness targets

A bounded theorem interface can be treated as a finite target set `T` of
typed obligations.  Constructed lemmas and models form a witness set `W`,
with each witness pointing to the obligation it discharges.  Equation (59.2)
then makes unfilled obligations a degree-zero cokernel, while redundant or
competing discharge routes live in degree one.

This interpretation does not make an obligation independent merely because
it has a name, nor does it turn a formal witness into a valid proof.  The map
is admitted only after the ordinary semantic checker verifies each edge.
Once admitted, however, the two-degree audit applies without inventing a new
bookkeeping formalism.

This is a substantial gain for reflectivity: the search system can identify
where evidence is missing or overdetermined while the rigorous layer remains
the only source of theorem admission.

## 4. Presentation independence becomes metric descent

Conjecture 5.8 concerns independence of the paper's `(pro-)C*`-algebra from a
quiver-with-relations presentation.  BGP reflection supplies important
guarded moves but not arbitrary presentation independence.

For a parallel-arrow operator family `A=(A_i)` with arrow metric `W`, define
the finite real matrix moment packet

\[
\mu_W(A)=\sum_{ij}W_{ij}(A_i^*A_j,A_iA_j^*).
\tag{59.8}
\]

If `B=UA`, direct expansion yields

\[
\boxed{
\mu_{U^{-T}U^{-1}}(B)=\mu_I(A).}
\tag{59.9}
\]

The canonical metric is therefore invariant under unitary frame changes;
for general invertible frames the missing datum is the Gram residual

\[
G_U-I=U^*U-I.
\tag{59.10}
\]

Rank-changing presentation moves satisfy the rectangular version of the
same law.  Adjoining a relation-forced zero arrow has zero receipt.  Replacing
one arrow by two constrained copies has incidence `T=(1,1)^T` and
`T^*T=2`; weighting the copies by `1/2` restores the original moment.

This does not settle Conjecture 5.8.  It sharpens it: a general proof must
descend the arrow metric, star structure, moment relation, universal
seminorm, and completion along a presentation groupoid.  The Gram packet is
an explicit obstruction/transport coordinate for that programme.

## 5. Harmonic endpoints have an analytic shell and linear core

In the paper's explicit one-vertex, rank-one harmonic-line model, let `x` be
the line position and `c` the translation coordinate.  The asymptotic
endpoint weights factor as

\[
x\xleftrightarrow{\ s=\pi\operatorname{arsinh}x\ }s,
\qquad
(s,c)\xleftrightarrow{\ \sim\ }
(\lambda_-,\lambda_+)
=\left(c-\frac{s}{2},c+\frac{s}{2}\right).
\tag{59.11}
\]

The first map is a bijection because its derivative is positive and its two
limits are infinite.  The second is rational-linear, with inverse

\[
s=\lambda_+-\lambda_-,
\qquad c=\frac{\lambda_++\lambda_-}{2}.
\tag{59.12}
\]

Thus the endpoint map in this explicit family has `H_1=H_0=0`.  Forgetting
`c` creates ambiguity; enlarging the target without adding paths creates
noncoverage.  This is a genuine rank-one endpoint bijection and a useful
symbolic lift: transcendental content is isolated in one monotone edge,
while factorization and fold reasoning occur in exact coordinates.

General Conjecture 7.10 still requires harmonic-path construction,
reconstruction, filtrations, subquotient metrics, area, and completeness for
arbitrary objects.

## 6. Source mass is monotone on a diagonal differential sector

For a one-vertex, finite two-term complex with simultaneously diagonal
differential and metric, let `z=r exp(i phi)`, where `r>0` and
`0<phi<pi`, and let `beta_j=|d_j|_h^2`.  The paper's source curvature packet
specializes to

\[
\Omega_{0,j}=ze^{-\beta_j},
\qquad
\Omega_{1,j}=-ze^{-\beta_j}.
\tag{59.13}
\]

On the continuous degree branches `phi` and `phi-pi`, the metric flow gives

\[
\beta_j(t)=\beta_j(0)e^{\pi t},
\]

and hence

\[
\boxed{
m(t)=2r\sum_j e^{-\beta_j(t)},
\qquad
m'(t)=-2\pi r\sum_j\beta_j(t)e^{-\beta_j(t)}\le0.}
\tag{59.14}
\]

The inequality is strict exactly on nonzero differential coordinates.  The
opposite branch reverses the sign, so branch orientation is indispensable.
Moreover

\[
\beta_j=-\log(m_j/2r)
\tag{59.15}
\]

makes mass an exponential observer of a metric fold receipt.  This answers
Question 5.18 only on the declared diagonal pure-differential sector; the
general noncommutative flow remains open.

## 7. Hessian minors control exact-graph phase

For the exact Lagrangian graph `graph(epsilon df)` with Hessian eigenvalues
`lambda_j`, the local phase is

\[
\theta_\varepsilon
=\arg\det(I+i\varepsilon\operatorname{Hess}f)
=\sum_j\arctan(\varepsilon\lambda_j).
\tag{59.16}
\]

Its determinant is the polynomial

\[
\boxed{
\det(I+i\varepsilon H)
=\sum_k(i\varepsilon)^k e_k(\lambda),}
\tag{59.17}
\]

whose coefficients are Hessian principal-minor sums.  This gives an exact
route

\[
\text{metric Hessian}\to\text{factor/minor packet}
\to\text{poly complex}\to\text{phase observer}.
\]

If the Hessian trace norm is uniformly bounded by `M`, then

\[
|\theta_\varepsilon|\le\varepsilon M,
\qquad
\operatorname{amp}(\theta_\varepsilon)\le2\varepsilon M.
\tag{59.18}
\]

This makes exact-graph phase arbitrarily narrow under scaling.  It closes
only one of the seven Work 901 slicing obligations.  Central-charge rays,
shift covariance, Hom vanishing, Harder–Narasimhan filtrations, local
finiteness, and support control remain categorical work.  Conjecture 3.4 is
not reduced to a Hessian estimate.

## 8. New adapter: presentation Gram residual to Lagrangian phase

Independent reflection discovered a direct composition of (59.10) and
(59.16).  Given an invertible real frame `U`, set

\[
H_U=U^*U-I,
\qquad
f_U(x)=\tfrac12x^TH_Ux.
\tag{59.19}
\]

Then `H_U` is the Hessian of `f_U`, and the exact graph
`graph(epsilon df_U)` has, in dimension two,

\[
\boxed{
\det(I+i\varepsilon H_U)
=(1-\varepsilon^2\det H_U)
+i\varepsilon\operatorname{tr}H_U.}
\tag{59.20}
\]

Unitary presentation changes give `H_U=0`.  General frame distortion becomes
a concrete phase-bearing geometry.  Yet phase is strictly below the Gram
packet: for

\[
U=\operatorname{diag}(7/5,1/5),
\qquad
H_U=\operatorname{diag}(24/25,-24/25),
\]

the residual is nonzero while (59.20) is positive real for every positive
`epsilon`, so its phase is zero.  Metric pullback removes the full residual;
the scalar phase cannot reconstruct it.

This is the campaign's strongest new cross-lineage adapter.  It directly
joins presentation geometry, metric distortion, exact Lagrangian graphs,
factorization minors, the polynomial complex, and phase—without identifying
their information levels.

## 9. The analytic-shell/algebraic-core pattern

Three sectors now share an exact decomposition pattern:

1. harmonic endpoints isolate `asinh/sinh` before a rational-linear fold;
2. mass isolates `exp/-log` around the metric receipt `beta`; and
3. exact-graph phase isolates `arg` after the Hessian-minor polynomial.

EML can compile the elementary analytic shells, while the poly, factorization,
fold, and object-per-dimension sectors manipulate the algebraic core.  Branch
and domain data remain attached to the shell.  This is a promoted pattern
with three realizations, not a theorem that every analytic computation has
such a factorization.

## 10. Consequences for the unified lineages

| lineage | new strength | retained boundary |
|---|---|---|
| poly complex | compiles Hessian-minor and Gram-phase determinant polynomials | scalar polynomial loses matrix, branch, and presentation fibre |
| factorization | supplies `H_1/H_0` witness defects and minor strata | factor data does not certify semantic realization |
| ETP | gains a uniform typed witness-to-target relation and obligation cells | a formal filler is not a proved semantic 2-cell |
| EML | can carry the `asinh/sinh`, `exp/log`, and argument shells | domains, branches, and conditioning remain explicit |
| fold | gains endpoint center/separation, proof macro expansion, and metric mass receipts | output alone does not recover attachment or path |
| object-per-dimension | degree one is ambiguity and degree zero noncoverage for every finite witness map | these are relative degrees, not absolute ontology |
| Work2 | higher comparison cells explain path coherence while persistent forests retain routes | equal endpoints do not create a higher cell |
| metrics | Gram distortion transports presentations and feeds exact-graph phase | phase and determinants are strict observers of the metric source |
| reflectivity | searches a compressed but provenance-complete relation carrier | visibility never promotes a theorem |

The unification is therefore operational: the same complex can store a
semantic target, all discovered witnesses, their factorizations, higher
comparisons, metric receipts, analytic shells, and lossy observers.  It is
not a collapse of all these objects into one scalar invariant.

## 11. Reflection and evidence

Work 906 froze 84 anonymous rows in nine families and 24 withheld attacks.
Work 907 read only that corpus, retained all 27 heuristic search paths, and
made twenty review requests with zero promotions.  Independent Work 908
reconstructed all requests, caught all attacks, promoted four grammar
extensions with explicit finite or realized scopes, and held two analogies
which lacked native morphisms.

The formal spine proves the stable algebraic shadows: local witness homology,
balanced corrections, endpoint inverses, branch-rate arithmetic, mass-sign
cores, two-dimensional determinant identities, the phase-zero Gram
collision, and typed non-identifications.  It does not formalize the paper's
analytic categories, C*-completions, harmonic moduli, or Bridgeland slicing.

## 12. Open frontier

The highest-value next problems are now sharper:

1. extend the finite witness-defect complex to groupoids, chain complexes,
   and homotopy-coherent witness spaces;
2. prove naturality of (59.4) inside the global relation complex and attach
   higher cells to independent correction maps;
3. make persistent proof forests incremental and cyclic without losing exact
   provenance;
4. generate arbitrary quiver-presentation changes and determine whether the
   Gram metric descends through universal C*-seminorms and completions;
5. extend the mass calculation to noncommuting differential blocks;
6. connect exact-graph phase concentration to actual microlocal objects,
   Hom vanishing, and Harder–Narasimhan filtrations;
7. construct the general harmonic-path/paired-filtration map and audit its
   `H_1/H_0` defect; and
8. find any genuine replacement for spherical completeness in Question
   6.24.

The resulting programme is more mature than an analogy engine: it can now
express its own proof paths and missing obligations as objects of the same
theory.  It remains deliberately incomplete where infinite, analytic, or
categorical realization has not been supplied.

> **Freeze evidence, not ontology.**
