# Theory 68 — Determinant sections, overlap cohomology, and arithmetic coherence

Status: scoped synthesis through Work 1088. Date: 2026-09-04.

## 1. Central theorem

For a perfect complex of virtual rank zero and Tor-amplitude `[-1,0]`, locally
displayed as

\[
L=[P^{-1}\xrightarrow d P^0],
\]

the campaign constructs the typed determinant packet

\[
\mathfrak D(L)=
\bigl(L,\lambda_L,\delta_L,K(\delta_L),H^{-1}K,H^0K,
\operatorname{Obs},\operatorname{Overlap},\Gamma\bigr),
\tag{68.1}
\]

where

\[
\lambda_L=\det(P^0)\otimes\det(P^{-1})^{-1},
\qquad
K(\delta_L)=[\lambda_L^{-1}\xrightarrow{\delta_L}\mathcal O].
\tag{68.2}
\]

The line, section, derived zero, its homology, and its observers are connected
but not interchangeable. Locally, if the section coefficient is `s`, then

\[
H^0K(\delta_L)=R/(s),
\qquad
H^{-1}K(\delta_L)=\operatorname{Ann}_R(s).
\tag{68.3}
\]

Thus the section gives a derived rank-one discriminant in the eligible
sector. Its ordinary Cartier shadow exists exactly when the negative
Cartier-defect residual vanishes. Under arbitrary pullback, the complex
pulls back, while any newly created negative homology is retained as Tor.

The same campaign proves a second, complementary statement. For additive
commutative groups `A,M` and an arbitrary correction `C:A×A→M`, define

\[
(a,x)\star(b,y)=(a+b,x+y-C(a,b)).
\tag{68.4}
\]

Then

\[
\boxed{
\star\text{ is associative}
\iff
C(a,b)+C(a+b,c)=C(b,c)+C(a,b+c).}
\tag{68.5}
\]

The declared zero is an identity exactly when both zero faces of `C` vanish,
and commutativity is equivalent to symmetry of `C`. If

\[
C(a,b)=q(a+b)-q(a)-q(b),
\tag{68.6}
\]

then `(a,x)↦(a,x+q(a))` is a gauge equivalence to direct-product addition.
This theorem was proposed by blinded relation search and independently proved
in fourteen Lean theorems. It supplies an exact cohomological mechanism for
object-per-dimension: rank-1 potentials change rank-2 correction cells, and
the rank-3 associator boundary is their cocycle obstruction.

Together, (68.1)--(68.6) form the campaign's **determinant--overlap--arithmetic
coherence theorem**. It is not one universal cohomology theory. It is a typed
comparison theorem showing that several previously separate failures of
strictness become residual cells with compositional laws.

## 2. The determinant coefficient is a section, not a scalar

In chosen frames, `delta(L)` is represented by `det(d)`. If the target and
source frames change by `A` and `B`, then

\[
M'=A^{-1}MB,
\qquad
g'=\det(A)\det(B)^{-1}g,
\]

and `det(M')g'=det(M)g`. The coordinate and line generator change together.
This is why the intrinsic object is `(lambda_L,delta_L)`, not the polynomial
coefficient alone. Direct sums tensor lines and multiply sections.

Eligibility is load-bearing. Rank mismatch, extra negative amplitude, or
nonperfectness may leave a determinant line while destroying the canonical
section used here. Even inside the eligible sector, equal determinant
sections need not imply quasi-isomorphic complexes or equal cokernels.

## 3. The derived zero retains the failed Cartier condition

The two homology groups in (68.3) answer two different questions. `H^0`
defines the ordinary zero scheme. `H^-1` records multiplication killed by
the section. A nonunit can have zero annihilator, while a nilpotent or
zerodivisor can have large negative homology. Consequently

\[
K(\delta)\text{ is underived}
\iff
\delta\text{ is locally a nonzerodivisor}.
\tag{68.7}
\]

This turns a failed promotion into a mathematical object. The quotient is
rank-zero vanishing data, the section is the attaching arrow, and the
annihilator is a relative defect attached one level higher. None reconstructs
the parent cotangent complex by itself.

## 4. Pullback and descent act on the complex before its homology

Derived pullback preserves the section complex. Ordinary quotients commute
with base change, but kernels do not. For example, pulling an injective
integer multiplication map to a residue field creates a kernel measured by

\[
\operatorname{Tor}_1^{\mathbf Z}(\mathbf Z/s,\mathbf Z/n).
\tag{68.8}
\]

The safe rule is therefore

\[
\boxed{\text{pull the complex first; compare homology through Tor.}}
\tag{68.9}
\]

Transported local frames also form an honest finite Čech descent packet.
This is quasi-coherent descent for the line, section, and complex. It is not
by itself a `v`- or solid-hyperdescent statement.

## 5. Fold multiplies sections only through a guarded line comparison

For `A→B→C`, cotangent transitivity gives

\[
L_{B/A}\otimes_B^{\mathbf L}C\to L_{C/A}\to L_{C/B}.
\tag{68.10}
\]

The determinant functor supplies a tensor comparison of lines. If every term
is eligible and the triangle is locally a split strict sequence of two-term
complexes, then

\[
\delta_{C/A}=\delta_{B/A}|_C\otimes\delta_{C/B}.
\tag{68.11}
\]

This is the determinant-section shadow of nested fold and the Jacobian chain
rule. The line comparison can exist when the section does not, so (68.11)
is not promoted to arbitrary perfect triangles.

## 6. Classical and metric discriminants are typed observers

In a square flat quasi-finite lci chart, the section coefficient is the
Jacobian determinant. It generates `Fitt_0(Omega)` and the different; Tate
duality carries it to the trace section; norm/resultant sends it to the
target discriminant. Source different, trace section, target discriminant,
and ramification support occupy distinct sites in this route.

With a positive Hermitian metric on the determinant line,

\[
\|\delta(J)\|^2=\det(W)|\det J|^2=\det(J^*WJ).
\tag{68.12}
\]

This explains the doubled metric multiplicity without declaring the metric
observer faithful: sign and phase are forgotten. For a nonlinear section,

\[
\operatorname{Hess}\frac12\|s\|^2
=J_s^*WJ_s+\langle s,\operatorname{Hess}s\rangle.
\tag{68.13}
\]

The second summand vanishes on the zero section and survives away from it.
Metric degeneration therefore adds a curvature coordinate rather than
replacing the algebraic packet.

## 7. Factor overlap is homological higher incidence

For principal ideals `I=(a)` and `J=(b)`, the product-section zero sits in

\[
0\to\frac{I\cap J}{IJ}\to R/IJ\to R/I\oplus R/J
\to R/(I+J)\to0,
\tag{68.14}
\]

and

\[
\operatorname{Tor}_1^R(R/I,R/J)\cong\frac{I\cap J}{IJ}.
\tag{68.15}
\]

The same module measures derived intersection and the thickening between a
product zero and the scheme union. It can label the interior of an
overlapping rewrite square. It cannot create a common reduct, addresses,
orientation, certificates, or parent history. A coefficient cell and a
native higher-rewrite cell are adjacent representations with nontrivial
fibres between them.

## 8. ETP and Work2 acquire a guarded coherence interface

A joined critical branching constructs both an oriented ETP 2-cell and a
parented Work2 joint history. The first remembers cellular boundary; the
second remembers event ancestry. They share source and endpoint incidence
without becoming equivalent objects.

For the terminating presentation

\[
aa\to a,\qquad bb\to b,\qquad ba\to ab,
\]

all four critical branchings have decreasing joins. The standard
polygraphic/Squier theorem therefore promotes the oriented critical cells to
a homotopy basis. Without termination and confluence or decreasingness,
individual fillers do not imply coherent completion. Disjoint events retain
Peiffer squares separately.

Determinant holonomy is a useful check on these cells: exact line transports
have unit holonomy around every closed boundary. It is nonreflecting. Unit
holonomy can occur without a declared filler, and equal products can hide
different modules, overlaps, and histories.

## 9. EML folding becomes quadratic and provenance-aware

At the chart `x=0,y=1`, the EML gate has second jet

\[
d^2E=d^2x+(dx)^2-d^2y+(dy)^2.
\tag{68.16}
\]

When an occurrence tree folds to a shared DAG, first derivatives sum over
paths and second derivatives sum over ordered pairs of paths. In matrix form,

\[
v^THv=\sum_{i,j}v_iH_{ij}v_j.
\tag{68.17}
\]

The off-diagonal terms are a real residual: the tested macro has zero first
derivative and zero diagonal second contributions, yet a nonzero mixed
second derivative. This gives fold an efficient symbolic lift—a trillion
virtual path pairs can be represented by one bilinear form—while logarithm
deck sheets remain transverse to finite jets.

## 10. Frobenius--Witt arithmetic realizes nonlinear critical cells

For a prime `p`, put

\[
P_p(X,Y)=\frac{(X+Y)^p-X^p-Y^p}{p}.
\tag{68.18}
\]

The marked Frobenius--Witt extension uses

\[
(a,x)+(b,y)=(a+b,x+y-P_p(a,b)m),
\qquad
(a,x)(b,y)=(ab,a^py+b^px).
\tag{68.19}
\]

The plus-sign cocycle in (68.5) fills its additive associator, while
`P_p(ab,ac)=a^pP_p(b,c)` and the `p`-torsion guard fill distributivity.
These are coefficient-bearing critical cells, not analogies.

The minus-sign identity printed in the pinned Shimada v3 Remark 2.5 fails at
`p=3,(a,b,c)=(0,1,1)`. Both exhaustive small-ring models and the formal
association theorem force the plus orientation. This is recorded as a
localized source sign-error candidate; it does not invalidate the extension
definition.

The gauge theorem also has a sharp arithmetic boundary. Over `F_2`,
`P_2(a,b)=ab` is not a coboundary of any `F_2`-valued one-cochain. Its
corrected group has an element of order four, whereas the direct product is
Klein four. A rational formal primitive does not imply an integral split.

## 11. Arithmetic cotangent supplies fold, descent, and obstructions

Shimada's fundamental sequence has the typed stable-fold form

\[
F\mathbb L_A\otimes_A^LB\to F\mathbb L_B\to
F^*(\mathbb L_{B/A}\otimes_B^L(B/^Lp)).
\tag{68.20}
\]

It resembles ordinary cotangent transitivity but is not the same object: it
compares two absolute Frobenius--Witt complexes for one map and uses an
ordinary relative cotangent residual after derived reduction and Frobenius
pullback.

For the finite split fpqc cover `A→A^I`, the actual Čech nerve has

\[
(A^I)^{\otimes_A(n+1)}\cong A^{I^{n+1}}
\tag{68.21}
\]

and an explicit augmented contraction. Shimada's fpqc-sheaf theorem then
turns this finite model into a genuine ComparisonNerve chart for
$F\mathbb L$. No `v`- or solid promotion follows.

The deformation theory also realizes object-per-dimension directly:

| relative rank | native datum |
|---:|---|
| 0 | compatible delta-structures, if they exist |
| 1 | translations by the marked-arrow `Ext^0` group |
| 2 | the distinguished existence class in `Ext^1` |

When the obstruction vanishes, choices form a torsor. Selecting a solution
provides coordinates but not a canonical origin.

## 12. Perfectoid and prismatic zeros remain typed

The pinned sources provide two vanishing statements: Shimada's absolute
Frobenius--Witt object vanishes for a perfectoid ring, and Mao's relative
Frobenius--Witt object vanishes for a derived prism. A relatively perfect
base gives a guarded comparison. The two objects can therefore meet at a
common zero normal form without identifying their source categories.

Where a determinant functor is independently admitted, zero has the unit
determinant section and empty section-Koszul defect. This observer does not
imply vanishing of ordinary, prismatic, or solid cotangent complexes.

## 13. The Kähler tree discriminant now transports through presentations

For a connected weighted graph,

\[
\tau_G(w)=\det L_G^{(r)}
=\sum_{T\text{ spanning tree}}\prod_{e\in T}w_e.
\tag{68.22}
\]

This discriminant is invariant under gauge-root change and edge-orientation
reversal, obeys deletion--contraction, recompresses parallel edges by adding
conductances, and Schur-reduces a bivalent series vertex with the expected
prefactor. These moves connect metric, determinant, factorization, and poly
charts through actual local morphisms.

The result is bounded. It does not prove presentation independence for
arbitrary quivers with relations or resolve the Kähler paper's global
conjecture. The open port is now sharper: extend the five-move graph calculus
to categorical potentials while preserving the determinant section and its
derived residuals.

## 14. Residual cohomology is the common shape, not a forced identity

The campaign connects seven slots:

\[
(\text{carrier},\text{local arrow},\text{derived residual},
\text{linear shadow},\text{scalar shadow},
\text{higher incidence},\text{guards/provenance}).
\tag{68.23}
\]

Several exact instances now populate this shape:

- `Ann(s)` is the negative residual of a section zero;
- `Tor_1` is the excess residual of factor intersection;
- `delta C` is the associator residual of a corrected operation;
- `Ext^1` is the obstruction to a lift fibre;
- off-diagonal Hessian terms are the residual of quadratic folding;
- curvature is the residual between Gram and nonlinear Hessian observers.

They do not live in one coefficient category and are not canonically equal.
Their unification is operational: each is retained at the incidence where a
naive strict law would have discarded it, and each comes with its own
vanishing, transport, and nonreflection rules.

## 15. Reflectivity has completed a self-catalytic loop

The base atlas contained 19 nodes, 23 typed adapters, ten higher cells, and
ten productions, including a rank-5 cell with genuinely rank-skipping
boundary. Twelve guarded queries retained 15 routes. The blind corpus had 57
anonymous rows; search produced 18 review requests and retained five proof
strategies for each. It promoted zero statements.

The top request was (68.5). It was selected before the native
Frobenius--Witt reveal and before fourteen hostile attacks were opened. The
independent Work 1087 reconstruction then proved the universal theorem,
reviewed every attack, exhibited the nonsplit `F_2` boundary, and compiled a
fourteen-theorem Lean certificate without proof escapes.

Publication therefore adds one node, one adapter, one higher cell, and one
grammar production as an overlay. The original atlas, all 90 proof paths,
and every failed guard remain unchanged. Search made the theorem visible;
it did not certify it.

## 16. Questions that are now easier

- “Is a determinant intrinsic?” becomes a line-and-section transport query.
- “What fails when its zero is not Cartier?” returns `H^-1 K=Ann(delta)`.
- “What does nonflat base change create?” returns the appropriate Tor cell.
- “When does a product zero equal a scheme union?” becomes overlap-Tor
  vanishing.
- “Can overlap homology build a rewrite filler?” is answered no unless the
  join and native history data are separately supplied.
- “When do critical fillers generate all coherence?” becomes a termination
  and confluence/decreasingness obligation.
- “What does determinant holonomy prove?” becomes a necessary observer test,
  never a reflection principle.
- “How does a shared EML DAG carry Hessians?” becomes the ordered-path-pair
  codiagonal law.
- “Why is a corrected addition associative?” becomes exactly the cocycle
  equation, with normalization and symmetry checked on separate faces.
- “Is the correction removable?” becomes a coefficient-sensitive
  coboundary question.
- “Is a comparison nerve real?” now asks for an actual cover algebra and
  source descent theorem.
- “How are choices and obstructions arranged?” becomes the rank-0/1/2
  torsor--Ext ladder.
- “Can a graph discriminant survive presentation changes?” has five exact
  local moves and a clearly delimited global frontier.

## 17. Mature conclusion and frontier

All nineteen charter layers were earned, including an independently
reconstructed theorem not stipulated by the charter. The strongest synthesis
is

\[
\boxed{
\text{an arranged mathematical operation carries its failures of strictness
as typed residual cohomology, and its useful scalar invariants are guarded
observers of that richer incidence.}}
\tag{68.24}
\]

The next frontier should exploit, rather than merely enlarge, this result:

1. build a branch-sheaf higher-jet fold whose deck coordinate survives the
   quadratic codiagonal;
2. extend the determinant-section multiplication law beyond split strict
   triangles or produce the exact obstruction to doing so;
3. realize one completed-solid or `v` ComparisonNerve with actual objects and
   maps, rather than promote fpqc shape;
4. lift the five Kähler graph moves to quivers with potentials and compare
   their section-Koszul residuals;
5. test whether correction cocycles can coefficient ETP/Work2 completion in
   a nonabelian or braided setting without losing parent provenance; and
6. let the new `CorrectionCocycle` production search for a second theorem in
   a different lineage, again behind an independent proof gate.

These are mathematical openings, not a completeness score.

> **Freeze evidence, not ontology.**
