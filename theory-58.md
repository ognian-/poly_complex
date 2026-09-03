# Theory 58 — Stratified witness descent and obstruction

Status: scoped synthesis through Work 896. Date: 2026-09-03.

Theory 57 organized curvature sources, metric observers, and categorical
witnesses as typed spans.  Works 877--895 asked the next question: when a
semantic base moves through the global relation complex, what—if
anything—moves above it in the retained witness fibre?

The answer is stronger than a collection of examples and weaker than one
global Grothendieck fibration.  Witness transport has an exact common
calculus, but its local species changes between strict maps, torsors,
relations, partial lifts, lax comparison cells, and arithmetic strata.

## 1. Scoped stratified-witness-descent theorem

Let

\[
q_i:W_i\longrightarrow O_i
\]

be typed observer maps and let $f:O_0\to O_1$ be a base arrow.  Before any
choice is made, its compatible lift object is the relation

\[
\boxed{
L_f=W_0\mathop{\times}_{O_1}W_1
=\{(w_0,w_1):q_1(w_1)=f(q_0(w_0))\}.}
\tag{58.1}
\]

For a fixed source witness $w_0$, the fibre $L_f(w_0)$ answers the lift
question exactly:

\[
\begin{array}{c|c}
L_f(w_0)&\text{transport status}\\
\hline
\varnothing&\text{obstructed or partial}\\
\{w_1\}&\text{unique at }w_0\\
|L_f(w_0)|>1&\text{choice-bearing relation or torsor}.
\end{array}
\tag{58.2}
\]

Thus $L_f\to W_0$ is surjective exactly when every witness transports and
bijective exactly when the transport is uniquely functional.  Neither
property follows from the base arrow alone.

For composable base arrows $f,g$, every pasted lift is a direct lift:

\[
\boxed{L_g\circ L_f\subseteq L_{gf}.}
\tag{58.3}
\]

Equality can fail because a direct endpoint lift need not factor through an
available middle witness.  Even when endpoint relations agree, distinct
middle witnesses remain as distinct paths.  Strict categorical transport is
therefore one stratum of the theory, not its definition.

Across the finite, Lozenge, EML, metric/Fitting, attachment, truncation,
categorical, and Work2 laboratories, the stable global approximation is

\[
\boxed{
\text{a typed stratified relation of witnesses, choices, and obstruction
cells over the global relation complex}.}
\tag{58.4}
\]

This is the **scoped stratified-witness-descent theorem**.  It does not claim
that all fibres live in one category, that every formal filler is semantic,
or that a global stack/equipment has already been constructed.

## 2. Composition failure is curvature, not noise

For an oriented triangle with additive comparison labels
$c_{01},c_{12},c_{02}$, define direct-minus-pasted transport by

\[
\boxed{\delta=c_{01}+c_{12}-c_{02}.}
\tag{58.5}
\]

A change of vertex trivializations

\[
c_{ij}\longmapsto c_{ij}+b_j-b_i
\]

leaves $\delta$ unchanged.  In every finite cyclic group tested in Work
879, $\delta=0$ is exactly strict composition, every obstruction value
occurs, and $\delta$ classifies the edge labels modulo vertex gauge.

A nonzero $\delta$ may therefore label a lax comparison 2-cell.  It is not
automatically a branch continuation, a categorical natural transformation,
or a Work2 proof cell.  Those interpretations require native realization.
The common law is the oriented coboundary formula; the semantic species is a
separate field.

## 3. Finite ramification becomes a two-degree homology profile

For a finite observer $q:W\to O$, set

\[
A(q)=\sum_{o\in O}\max(|q^{-1}(o)|-1,0),
\qquad
V(q)=|\{o:q^{-1}(o)=\varnothing\}|.
\tag{58.6}
\]

Then

\[
\rho(q)=A(q)-V(q)=|W|-|O|,
\qquad
\rho(pq)=\rho(q)+\rho(p).
\tag{58.7}
\]

Ambiguity and void are not separately additive: an empty target at one
stage can cancel a many-to-one collapse at the next.  The signed index is
therefore a compact compositional receipt, while $(A,V)$ and the full fibre
profile retain strictly more information.

Clean-room reflection found the native object behind this arithmetic.  For
any field $k$, freely linearize $q$:

\[
k[q]:k[W]\longrightarrow k[O],
\qquad e_w\longmapsto e_{q(w)}.
\tag{58.8}
\]

Splitting source and target by fibres gives

\[
\boxed{
\dim\ker k[q]=A(q),\qquad
\dim\operatorname{coker}k[q]=V(q).}
\tag{58.9}
\]

A nonempty fibre of size $c$ is the summation row $k^c\to k$, with
kernel dimension $c-1$; an empty fibre contributes one cokernel basis
vector.  Work 895 verifies this on all 5,699 maps of sizes at most five over
three characteristics, but the displayed fibre decomposition is the proof.

Equation (58.9) is a genuine cross-lineage adapter.  Finite witness
ramification is the homology of a canonical two-term object-per-dimension
complex.  The guard matters: a weighted matrix, a zero column, or a map over
an untyped semiring is not the basis linearization (58.8).

## 4. Torsor fibres satisfy exact cartesian descent

Suppose $p:X\to B$ carries a fibrewise free transitive action of a group
$G$.  For any $f:B'\to B$, the pullback

\[
X'=X\times_BB'\longrightarrow B'
\]

has the action

\[
g\cdot(x,b')=(g\cdot x,b').
\]

Each new fibre is the original torsor fibre over $f(b')$, so

\[
\boxed{\text{pullbacks of witness torsors are witness torsors}.}
\tag{58.10}
\]

This is proved abstractly in the Lean spine and tested on 2,964 finite cyclic
pullbacks.  Uniform cardinality is not enough: freeness, transitivity,
fibrewise invariance, and cartesianity are the operative hypotheses.

The theorem exposes one real structure in three lineages:

1. supplied full-matrix Lozenge curvature candidates form central-translation
   torsors over their inner derivations;
2. each fibre of
   $\mathbf F_2[t]/(t^M)\to\mathbf F_2[t]/(t^N)$ is a torsor under the
   additive truncation kernel; and
3. local logarithm sheets form a $\mathbf Z$-torsor.

The third case remains local.  Nonzero cycle holonomy prevents these local
EML torsors from gluing to a global branch.  The first case also presupposes
a supplied curvature object; a central torsor does not construct a Lozenge
square root $F=A^2$.

## 5. Lozenge transport separates chosen curvature from residual curvature

For full matrix algebras,

\[
\boxed{\operatorname{ad}_F=\operatorname{ad}_G
\Longleftrightarrow F-G\in Z(M_n).}
\tag{58.11}
\]

Thus the residual observer $F\mapsto\operatorname{ad}_F$ is precisely a
central-torsor quotient on its image.  Conjugation transports a chosen $F$
strictly, while the residual alone cannot recover its central coordinate.

Orthogonal corners preserve adjoints and positivity on the compressed
space, but brackets acquire the exact attachment receipt

\[
\boxed{
[pAp,pBp]-p[A,B]p
=-pA(1-p)Bp+pB(1-p)Ap.}
\tag{58.12}
\]

In the standard $\mathfrak{sl}_2$ fixture, the compressed adjoint pair
survives but the Lefschetz bracket fails by this crossing term.  Hence
“transport the operators” and “transport the algebra they generate” are
different lift problems.  Self-adjointness of $p$, invariant subspaces, or
vanishing crossing terms are genuine guards, not cosmetic conditions.

## 6. EML has strict local jet transport and global branch obstruction

At $x(0)=0,y(0)=1$, the EML gate $E(x,y)=e^x-\log y$ has third jet

\[
\begin{aligned}
z_0&=1,\\
z_1&=x_1-y_1,\\
z_2&=x_2+x_1^2-y_2+y_1^2,\\
z_3&=x_3+3x_1x_2+x_1^3-y_3+3y_1y_2-2y_1^3.
\end{aligned}
\tag{58.13}
\]

Hidden-coordinate rescaling is graded:

\[
u_k\longmapsto s u_k,
\qquad f_k\longmapsto s^{-k}f_k.
\tag{58.14}
\]

The uniform first-order contragredient rule is false beyond first order.
Thus EML gains a strict local jet lift, but the lift fibre is graded by
derivative order.

For logarithm sheets, overlap integers transform by vertex coboundaries and
global descent exists exactly when every cycle holonomy vanishes.  Sheets at
one nonzero input have identical derivatives through every tested finite
order, and exponentiation erases their displayed difference.  Therefore

\[
\boxed{
\text{finite local jets do not reconstruct global branch descent}.}
\tag{58.15}
\]

The complete EML packet must retain value, domain, graded jet, copy
incidence, local sheet torsor, and cycle class.  This is stronger than a
uniform EML tree and more disciplined than treating every elementary
identity as globally single-valued.

## 7. Metric formulas transport while nondegeneracy ramifies

For an incidence matrix $B$ and diagonal weights $W$, specialization
commutes exactly with

\[
H=B^{\mathsf T}WB
\tag{58.16}
\]

and with its reduced Matrix--Tree determinant.  The constant mode survives
because $B\mathbf1=0$.  But formula transport does not reflect rank.  For
one weighted edge over $\mathbf Z/n$,

\[
\boxed{|\ker(wB)|=n\gcd(n,w).}
\tag{58.17}
\]

Zero divisors create new kernel witnesses, and even a connected unit-weight
graph can become degenerate in a residue characteristic.

For the triangle tree map

\[
\tau(a,b,c)=ab+bc+ca,
\]

the critical locus is the origin in tested odd characteristics but the
diagonal line in characteristic two.  Lower Fitting ideals split determinant
fibres, yet equal Fitting profiles can still have different kernel sizes.
The correct observer ladder is

\[
\boxed{
\text{presentation matrix}
\longrightarrow\text{Fitting profile}
\longrightarrow\text{tree/determinant polynomial},}
\tag{58.18}
\]

with arithmetic strata attached to both arrows.

This strengthens both factorization and the polynomial complex.  The poly
complex compiles the tree polynomial exactly; factorization and gradient
ideals locate degeneracy; the metric/Fitting packet records what the scalar
polynomial forgot.  None alone reconstructs the source presentation.

## 8. Relative object degree can classify, but only at its native quotient

For pairs $A,B\subset\mathbf F_2^3$, Work 887 proves by complete orbit
census that

\[
(\dim A,\dim B,\dim(A\cap B),\dim(E/(A+B)))
\tag{58.19}
\]

classifies the pair up to $GL(3,2)$.  This is stronger than the Euler
shadow

\[
\dim(A\cap B)-\dim(E/(A+B))=\dim A+\dim B-3,
\tag{58.20}
\]

and weaker than literal embedded equality.

Object-per-dimension therefore gains two complementary readings in this
campaign:

- the kernel and cokernel of a linearized observer occupy two relative
  homological degrees; and
- intersection and surviving quotient can jointly classify a finite
  attachment orbit when the ambient symmetry group is fixed.

Relative degree preserves how an object attaches.  It does not assign one
universal kind of object to every absolute dimension.

## 9. Nested folds split into towers and transverse squares

The truncation rings

\[
R_N=\mathbf F_2[t]/(t^N)
\]

form a strict finite tower.  The fibre of $R_M\to R_N$ has
$2^{M-N}$ elements; every adjacent stage adds one unresolved bit.  A full
compatible prefix through level $M$ determines an element of $R_M$, but
every proper finite prefix leaves a higher-order fibre.  This is exact finite
descent, not yet an infinite completion or Barr--Beck theorem.

A different geometry appears for two transverse extension directions.  In
a cartesian finite square, pullback commutes with summation over fibres:

\[
\boxed{g^*q_!=q'_!g'^*.}
\tag{58.21}
\]

Removing one pullback point produces a comparison defect equal to that
point's weight.  Independent directions satisfy Fubini; replacing them by a
diagonal loses the off-diagonal contribution.  Thus a nested tower and a
paired filtration are not interchangeable pictures of the same fold.

## 10. Work2 supplies realized higher transport cells

The eight coefficient choices in $\mathbf F_2[t]/t^3$ form a literal
cube of truncation histories: twelve edges, six order-comparison squares,
and one three-way comparison cell.  An open square has one $H_1$ class;
its face kills it.  The six faces form an $H_2$ shell; the cube cell kills
that class.

\[
\boxed{
\text{pairwise comparison faces do not imply a three-way coherence cell}.}
\tag{58.22}
\]

This is a native Work2-style realization because its cells are actual
coefficient histories, not merely a commuting diagram imported from another
semantic category.  Reversing one incidence sign breaks
$\partial^2=0$.  Presence, orientation, and interpretation of a filler are
all data.

## 11. Obstruction homology is a sieve by relative degree

The campaign's finite obstruction complexes organize failures as

\[
\begin{array}{c|l}
\widetilde H_0&\text{disconnected witness choices},\\
H_1&\text{unfilled route loops or branch holonomy},\\
H_2&\text{shells of pairwise coherences lacking a 3-cell}.
\end{array}
\tag{58.23}
\]

Coefficient type is essential.  A loop filled by a degree-$m$ column is
rationally acyclic when $m\ne0$ but retains integral torsion
$\mathbf Z/m$, detected in the corresponding residue characteristics.

Zero homology is necessary evidence for closure in the chosen chain model;
it is never sufficient evidence for semantic realization.  The sieve can
reject an impossible candidate and prioritize a plausible one.  It cannot
manufacture an EML branch, stable-category comparison, or historical Work2
event.

## 12. Reflection now searches guarded relation schemas

Work 893 froze 81 anonymous typed rows from sixteen campaign archives and a
separate 26-attack deck.  Work 894 saw only the corpus.  It extracted nine
exact signals and issued twelve ranked review requests, each with a guard and
predicted failure; it promoted nothing.

Clean-room reconstruction admitted exactly two new theorems:

1. finite ramification is the kernel--cokernel profile (58.9); and
2. witness torsors are stable under cartesian pullback (58.10).

It also recovered three source laws, retained one coefficient-sensitive
sieve, exposed one guarded action adapter, and held five attractive
analogies for lack of a native map.  All 26 attacks were caught.

The self-catalytic loop is consequently

\[
\boxed{
\text{frozen typed evidence}
\to\text{anonymous signals}
\to\text{guarded review requests}
\to\text{clean-room construction or rejection}
\to\text{new grammar rules}.}
\tag{58.24}
\]

Reflection enlarges visibility; proof and realization control ingestion.

## 13. Consequences for the unified lineages

### Fold

Fold is now a transport problem, not only a quotient.  Its lost datum may be
a middle witness, a truncation coefficient, an off-diagonal fibre, a corner
crossing term, or a higher comparison cell.  Nested and transverse folds are
distinguished by strict tower composition versus Beck--Chevalley
cartesianity.

### EML

EML obtains a graded jet action and a precise local-to-global split.  Local
sheet choices are torsors; global branch descent is an $H_1$ condition.
The framework can optimize or compare EML representations without erasing
domains and monodromy.

### ETP

ETP gains a clearer admission test: an intended 2-cell must kill the native
oriented boundary in the coefficient theory it claims to inhabit.  The
campaign does not turn every formal acyclic patch into an ETP semantic
filler.

### Polynomial complex and factorization

The polynomial complex remains an exact value compiler for tree and
determinant formulas.  Gradient ideals, Fitting profiles, and
characteristic-dependent kernel strata now attach as richer observers.  A
factorization can diagnose where transport degenerates without being a
classifier of the original presentation.

### Work2

The topological line gains an actual cubical comparison object from
coefficient histories.  Its higher cells are precisely the data needed to
distinguish endpoint equality, path equality, and coherence of path
equalities.

### Object-per-dimension

Relative degree now simultaneously records kernel/cokernel, local
transport, composition curvature, and higher filler obstruction.  This is
substantial traction, but it remains typed by the operator and attachment
interface.

## 14. What is now easy to ask correctly

Several formerly vague questions have short workflows.

### Does a base equality transport a witness?

Construct (58.1).  Empty, singleton, and multiple fibres distinguish
failure, unique transport, and choice without guessing a global category.

### Do transports compose?

Compare pasted paths with direct lifts.  Compute (58.5) in the native
coefficient object and retain middle-path multiplicity.

### Is a many-to-one observer merely lossy, or homological?

If it is a finite set map, apply free linearization (58.8).  Ambiguity and
void become actual kernel and cokernel.  If the map is weighted or nonlinear,
construct a different adapter rather than reusing the index.

### Does a uniform fibre descend through base change?

First exhibit a fibrewise free transitive action.  Then (58.10) applies.  A
cardinality table alone proves nothing about torsor structure.

### Does an algebraic formula remain nondegenerate after specialization?

Transport the formula, then inspect annihilator, Fitting, critical, and
residue-characteristic strata separately.

### Do pairwise coherences imply total coherence?

Build the obstruction complex.  An $H_2$ shell asks for a native 3-cell;
acyclicity after formally adjoining one is not its realization.

## 15. Formal and evidential surface

[env-lean/EnvLean/StratifiedWitnessDescent.lean](env-lean/EnvLean/StratifiedWitnessDescent.lean)
contains 32 machine-checked theorems.  It formalizes compatible-relation
pasting, a direct-lift nonfactorization control, fibrewise ramification
balance, the local linearization profile, an abstract pullback-torsor
theorem, triangle gauge invariance, the corner commutator receipt, graded
coordinate covariance, coefficient controls, cellular boundary identities,
and typed distinctions.

The formal file deliberately does not claim analytic branch descent,
Matrix--Tree or Fitting theorems, stable categorical Beck--Chevalley,
infinite $t$-adic completion, or a global fibration.  Those remain in
their separately scoped evidence and theorem statuses.

The campaign archives contain 302 passing executable checks outside the
two structural reflection files.  The blinded search has zero promotions;
the clean-room reconstruction tests 17,097 basis-linearization panels,
2,964 torsor pullbacks, and all 26 withheld attacks.

## 16. Frozen conclusions and open frontier

Frozen within their declared scopes:

- pullback-relation semantics for witness lifts;
- pasted-lift inclusion and explicit nonfactorization;
- gauge-invariant triangle composition curvature;
- finite ambiguity/void balance and its basis-linearized homology theorem;
- cartesian stability of explicit torsor fibres;
- Lozenge central fibres and corner bracket receipts;
- EML third jets, graded gauge weights, and branch-holonomy descent;
- exact Gram/tree base change with arithmetic kernel ramification;
- critical and Fitting refinements of the tree observer;
- finite $GL(3,2)$ attachment-orbit classification;
- strict finite truncation towers and transverse Beck--Chevalley folds;
- a native Work2 coefficient cube and its $H_1/H_2$ fillers;
- a coefficient-sensitive nonpromoting obstruction sieve; and
- the blind-search/clean-room reflection loop.

Open:

1. construct the mature global envelope—relational equipment, partial
   fibration, stack of witness groupoids, or a stratified combination—and
   prove its coherence laws;
2. characterize when every direct lift factors through a chosen cover and
   when the inclusion (58.3) is equality;
3. develop nonabelian and higher obstruction classes beyond the additive
   triangle model;
4. construct Lozenge curvature sources for residuals not already presented
   by $F$, and transport the full star/trace/Lefschetz package;
5. build the full analytic EML branch sheaf, including branch loci and
   higher/operator-valued jets;
6. globalize metric/Fitting ramification as a scheme- or stack-valued
   transport object across arbitrary base change;
7. extend attachment-orbit classification beyond pairs of subspaces and
   finite fields to extension and exact-triangle witnesses;
8. connect the finite truncation torsors to an infinite completion and
   verify any claimed Barr--Beck hypotheses;
9. construct stable/derived Beck--Chevalley adapters for the finite fold
   formula;
10. import native Work2 histories from the external lineage and compare
    their higher cells with the coefficient cube;
11. prove semantic completeness bounds, if any, for the homological sieve;
12. let reflection search for native maps behind the five held index and
    degree analogies without promoting their numerical shadows; and
13. determine whether the stratified transport atlas admits a universal
    residual-transfer object or necessarily remains an atlas of local
    coefficient species.

Theory 58 therefore closes the strict-global-fibration question in its naïve
form and opens a better one: how do exact local transports, torsor choices,
partiality, curvature, and higher obstruction cells assemble without erasing
their native semantics?

> **Freeze evidence, not ontology.**
