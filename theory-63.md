# Theory 63 — Residual Segal fibrations over an operadic associahedral carrier

Status: scoped synthesis through Work 978. Date: 2026-09-03.

## 1. What has been constructed

Theory 63 replaces the hope for one undifferentiated global complex by a
stronger and more usable object: one compositional carrier with several
typed semantic realizations and explicit residual fibres.

Let \(\mathsf{AssRot}\) have planar full binary trees as objects, elementary
rotations as arrows, and the declared square, pentagon, braid, hexagon, and
higher-coherence boundaries as relative cells. Tree grafting is its
nonsymmetric operadic composition. A residual packet over a presentation is

\[
 \mathfrak R=
 (Z,\Pi,\varphi,G,\mathcal F,\mathcal D,\nabla,\Omega,\Gamma),
\tag{63.1}
\]

where the coordinates respectively retain semantic value, proof provenance,
phase, metric, factorization, descent/multidegree, transport, curvature, and
guards. A realization supplies only the coordinates and maps it actually
owns.

The resulting object is a **residual Segal atlas**

\[
 \pi:\mathcal R\dashrightarrow\mathsf{AssRot},
\tag{63.2}
\]

where the dashed arrow emphasizes that some charts are partial sections and
some horns are intentionally unfilled. The theorem is an atlas theorem, not
a claim that all lineages have already been internalized in one complete
higher category.

## 2. Carrier theorem

### Theorem 63.1 — all-arity tree–triangulation operadic incidence

For every \(n\geq1\), planar full binary trees with \(n\) ordered leaves are
canonically bijective with triangulations of the convex \((n+1)\)-gon. Under
this bijection:

1. an associativity rotation is exactly one diagonal flip;
2. every flip comes from one rotation; and
3. grafting a tree into leaf \(i\) is insertion of its polygonal
   triangulation into boundary edge \((i,i+1)\).

The proof is recursive. The triangle incident to the distinguished base edge
recovers the root split, so the two recursions are inverse by structural
induction. The local quadrilateral proves incidence compatibility. The graft
formula follows by applying the recursion to the transformed outer triangles
and shifted inner triangles.

The finite executable panel checks 626 objects, 1,728 rotation/flip edges,
and 891 grafts through eight leaves. These checks audit the implementation;
they are not the source of the all-arity induction.

### Theorem 63.2 — fixed-slot product chart and residual collar

Fix trees with \(m\) and \(n\) leaves and an insertion slot. Grafting embeds
the Cartesian product of their rotation graphs as an induced chart in the
\((m+n-1)\)-leaf rotation graph:

\[
 \operatorname{Rot}_m\square\operatorname{Rot}_n
 \hookrightarrow \operatorname{Rot}_{m+n-1}.
\tag{63.3}
\]

Inner and outer rotations commute in squares. The image is not generally a
union of components: rotations crossing the marked subtree seam leave it.
Those transverse arrows form a residual collar. Thus substitution and path
composition have an exact local interchange law, while global decomposition
must remember seam-crossing transformations.

This distinction is essential. The carrier is locally product-like around a
chosen factorization but is not globally the product of its factors.

## 3. Segal structure and proof sections

### Theorem 63.3 — structural path-Segal base

A \(k\)-simplex is a composable string of \(k\) actual generators. Through
degree three, the Segal map to its consecutive edges is inverted exactly by
concatenation. This structural fact records paths; it does not create a
semantic arrow, proof comparison, or coherence filler.

On the five-leaf carrier, the declared square and pentagon fillers kill graph
\(H_1\) and retain the associahedral boundary \(H_2\) class. Parallel paths
outside those declared boundaries remain unfilled. Hence cardinality-level
Segal identities and semantic horn filling are different statements.

### Theorem 63.4 — native Work2 section with split depth

The frozen Work2 archive maps to the residual atlas as 900 provenance-bearing
witness objects and 508 directed history arrows in 392 components. Every
arrow retains its literal parent address and history digest and decreases
generation. The global archive is a height-one directed forest, so it has no
native composable pair.

A separately supplied common-parent three-event history does carry relative
dimensions \((4,6,4,1)\), with boundary ranks \((1,3,3,1)\), and is
contractible over the tested fields. Work2 therefore supplies degrees zero
and one globally, and degrees zero through three only for an actually
parented event. A formal shell without the common source parent is rejected.

### Theorem 63.5 — partial ETP two-cell section

Two of five requested ETP boundaries have native constructors: the E4
definition-expansion comparison and the oriented E46 Peiffer interchange.
Three remain open horns. The Peiffer cell and an unfilled square share the
same coarse boundary shape, proving that boundary type is not conservative
for proof realizability.

The lift fibre must retain constructor identity, path digests, address trace,
orientation, and signature. Reverses and higher coherences are not added by
groupoid completion.

## 4. Connection theorem

For a binary operation \(\mu\), evaluate every parenthesized tree using
\(\mu\). Then

\[
 \boxed{
 \text{the section is horizontal on every rotation for all inputs}
 \iff \mu\text{ is associative}.}
\tag{63.4}
\]

The three-leaf rotation proves necessity; contextual associativity proves
sufficiency. All sixteen binary operations on a two-element set split into
the same eight associative/horizontal and eight nonassociative/nonhorizontal
cases. Polynomial multiplication and Catalan convolution occupy the strict
horizontal sector.

Raw EML exposes a different phenomenon. If \(F\) is the value assigned to a
presentation and edge residuals are defined by

\[
 r(u,v)=F(v)-F(u),
\tag{63.5}
\]

then \(r=dF\). Its integral around every face is zero even when every edge
residual is nonzero. Raw EML is therefore a non-horizontal section of the
trivial flat connection, not evidence for curved transport. Genuine
curvature requires independently supplied proof, branch, braid, or nonlinear
transport. In a nonabelian Work2-style panel, 18 of 36 transport squares are
curved although all have the same abelian signed-edge shadow.

Thus four predicates remain independent:

1. strict semantic horizontality;
2. existence of weak transport;
3. vanishing face holonomy; and
4. existence of a semantic filler witnessing it.

This is the precise content of the campaign's residual connection principle:

\[
 \text{edge variation}\longrightarrow
 \text{face holonomy}\longrightarrow
 \text{higher filler},
\tag{63.6}
\]

with no reverse implication supplied for free.

## 5. Metric theorem

### Theorem 63.6 — conditional metric residual

For a finite positive weighted feature family \(X\) and deterministic
observer \(q:X\to Y\),

\[
 \operatorname{Cov}(X)=
 \operatorname{Cov}(\mathbb E[X\mid Y])+
 \mathbb E[\operatorname{Cov}(X\mid Y)].
\tag{63.7}
\]

The first summand is the effective observer metric; the second is a positive
vertical residual. For \(X\to Y\to Z\),

\[
 R_{X/Z}=R_{X/Y}+R_{\mathbb E[X\mid Y]/Z}.
\tag{63.8}
\]

This is an exact matrix reconstruction, not merely a rank comparison.

### Theorem 63.7 — residual-Gram projector law

For a full-column-rank nuisance matrix \(Z\), put

\[
 P_Z=Z(Z^TZ)^{-1}Z^T.
\]

Then

\[
 \boxed{
 \operatorname{Schur}_Z(\operatorname{Gram}[X\ Z])
 =X^T(I-P_Z)X
 =\operatorname{Gram}((I-P_Z)X).}
\tag{63.9}
\]

This theorem was not selected by lineage names. Blind reflection exposed the
common signature, and clean-room reconstruction supplied three independent
typed substitutions:

- observer indicators give within-fibre conditional covariance;
- interior columns of a graph incidence matrix give the harmonic
  Dirichlet-to-Neumann response; and
- the constant column over \(\mathbb Q\) gives the regular-action Reynolds
  projector.

These are now related by an explicit algebraic adapter. They are not the same
semantic construction: retained variables, minimization roles, and
coefficient inverses remain part of the type.

### Theorem 63.8 — smooth GKZ quotient and rank strata

The 42 heptagon GKZ vectors have affine rank four. The positive exponential
family factors through the four-dimensional quotient of \(\mathbb R^7\) by
the constant-pairing kernel, and its Jacobian is the covariance of rank four
throughout the positive interior. Boundary maximizer supports realize exact
ranks \(0,1,2,3,4\).

This gives a smooth interior chart and a stratified compactification, not a
claim that the global relation complex is a manifold or a categorical
Kähler space. On boundary strata, disappearing observer classes make an
indicator presentation singular; quotient/gauge data is then required.

## 6. Factorization and intrinsic ramification

### Theorem 63.9 — factor-orbit descent

An invariant product need not descend as a fixed labelled list of factors.
The conservative descended object is the factor orbit with its semilinear
action and permutation cocycle, equivalently an action groupoid or orbit
divisor. The example

\[
 (t-\sqrt2)(t+\sqrt2)=t^2-2
\]

has a descended unordered orbit and total polynomial but no individually
descended linear factors.

For three factors, \(S_3\) gives orbit/stabilizer pairs

\[
 (6,1),\quad(3,2),\quad(1,6)
\tag{63.10}
\]

on the distinct-, double-, and triple-root strata. The orbit set alone loses
inertia.

### Theorem 63.10 — intrinsic ramification divisor

For ordered roots mapped to elementary-symmetric coefficients, the zeroth
Fitting ideal of relative differentials is generated by the Jacobian
determinant. For three roots it is the Vandermonde

\[
 V=(a-b)(a-c)(b-c),
\tag{63.11}
\]

up to a unit, while the pulled-back discriminant and metric determinant are
\(V^2\). Hence ramification, discriminant support, stabilizer jumps, and
pullback metric degeneration meet on one intrinsic locus. The ramification
divisor has multiplicity one; the symmetric discriminant and Gram
determinant see multiplicity two and forget the sign.

This result is characteristic-zero symmetric quotient geometry. Wild
ramification is not covered.

## 7. Multidegree, nonabelian descent, and Witt reconstruction

### Theorem 63.11 — typed braided tricomplex

Amplitude, Čech, and refinement degrees remain separate. With a primitive
cubic phase \(q\), an axis order, and clocks satisfying

\[
 CA=qAC,\qquad RA=qAR,\qquad RC=qCR,
\tag{63.12}
\]

the total \(D=A+C+R\) satisfies \(D^3=0\) while \(D^2\ne0\). Removing the
clocks makes the cubic total nonzero. A root of unity is therefore a
coefficient resource, not a substitute for typed interchange laws.

Relative attachment, internal \(N\), Čech, refinement, and pro-index remain
independent axes. Their total degree is a forgetful observer, not an
identification.

### Theorem 63.12 — finite nonabelian action-groupoid descent

The regular \(S_3\) torsor has nerve sizes \(6,36,216,1296\) through degree
three. Its ordered transition functions satisfy the nonabelian Čech identity;
reversing the factors fails. Catalan convolution commutes with the action and
restricts to invariant data.

Over \(\mathbb Q\), averaging contracts positive-degree regular cochains. A
trivial \(\mathbb F_2\) control has nonzero \(H^1\). The group order's
invertibility is therefore load-bearing. Collision strata are action
groupoids with inertia, not torsors.

### Theorem 63.13 — additive Witt lift and integral action interchange

Integer-linear Catalan convolution lifts canonically to \(W_3(\mathbb Z)\)
through Witt addition and integer scalar multiplication. It commutes with
truncation and the \(S_3\) permutation action. More generally, every
integer-linear endomorphism of a coefficient abelian group commutes with a
finite permutation on an independent index and hence with the division-free
norm sum

\[
 N(x)=\sum_{g\in G}g x.
\tag{63.13}
\]

Invariant preservation requires no division. A Reynolds splitting and the
usual cohomological contraction still require \(|G|^{-1}\). Teichmüller
multiplication, coordinatewise addition, and integer action are different
operations; ghost coordinates are not conservative over arbitrary torsion
bases.

## 8. Paths, dynamics, and harmonic folding

### Theorem 63.14 — finite path integral and transfer dynamics

On the associahedral pentagon, multiplying edge weights and summing over
intermediate vertices is exactly transfer-matrix composition. Direct path
enumeration and matrix powers agree through length six, and every tested
split \(m+n\) obeys gluing.

For the positive transfer \(I+A(C_5)\), normalization gives a Markov operator
whose square has a Doeblin minorization \(5/9\) and two-step contraction
bound \(4/9\). It converges to the uniform stable alternative.

For cyclotomic edge phases, forward pentagon holonomy is \(q^5=q^2\), so it
cannot be gauged away. Positive and phase-weighted systems can have identical
support and unit edge norms yet different, even cancelling, path partitions.
Metric support does not reconstruct phase dynamics.

### Theorem 63.15 — harmonic residual and Green path sum

For the \(K_5\) rotation graph split into boundary and interior vertices,
every extension \(f\) of boundary data \(b\) has energy

\[
 E(f)=b^T(L_{BB}-L_{BI}L_{II}^{-1}L_{IB})b
 +(f_I-h_I)^TL_{II}(f_I-h_I),
\tag{63.14}
\]

where \(h\) is the harmonic extension. The first term is the folded boundary
metric; the positive second term restores exactly what the fold loses.
Shellwise elimination composes and the residuals add.

With \(T=I+A\), one has \(L=4I-T\), and the killed Green operator is the
convergent path fold

\[
 L_{II}^{-1}=\frac13\sum_{n\geq0}(A_{II}/3)^n.
\tag{63.15}
\]

Thus path integration, Schur elimination, harmonic minimization, and nested
metric residuals are linked by actual formulas.

## 9. Reflection and formal authority

The reflection corpus contains 80 anonymous rows in ten balanced families;
36 attacks were sealed separately. Blind search retained 22 requests and 88
derivation addresses, rejected six proposals from the anonymous data, and
promoted none.

Clean-room reconstruction decided every request:

| disposition | count |
|---|---:|
| new scoped theorem | 5 |
| verified existing scoped theorem | 8 |
| separation theorem | 2 |
| retained constructive request | 7 |

All 36 attacks were rejected with their missing guard. The residual-Gram law,
operadic product collar, and integral action/additive interchange were
independently rebuilt without importing campaign implementations. Search
made them visible; mathematical reconstruction made them admissible.

The finite algebraic spine is represented by 49 warning-free Lean 4.33.0
theorems in ten groups. This formal shadow does not claim the all-arity syntax
induction, analytic convergence, completed descent, or source conjectures.

## 10. Scoped unified theorem

The campaign establishes the following conjunction.

> **Residual Segal atlas theorem.** The associahedral tree/triangulation
> carrier is all-arity, incidence-preserving, and operadic. Its path computad
> is structurally Segal. Work2 and ETP supply native partial proof sections;
> associative poly/Catalan semantics supply horizontal sections; EML and
> nonabelian transports separate variation from curvature and filler
> existence. Positive observer metrics admit nested reconstructive residuals,
> and conditional covariance, harmonic elimination, and rational Reynolds
> splitting instantiate one residual-Gram projector law. Factor orbits descend
> through action groupoids and ramify along the intrinsic Vandermonde divisor.
> Clocked amplitude/Čech/refinement axes form a braided tricomplex; Catalan
> transport admits finite nonabelian and additive Witt adapters. Finite path
> integrals converge in the positive sector and reconstruct harmonic Green
> folds. Fixed-slot operadic substitution is locally a product, with a
> transverse residual collar recording transformations that cross the seam.

Every clause carries its own coefficient, domain, realizability, positivity,
and proof-authority guard. No clause promotes another clause's authority.

All nine independent campaign layers are earned. This does not close any of
the audited external Kähler conjectures.

## 11. Consequences for the original lineages

### Poly complex

The polynomial sector is no longer only a scalar state sum. Associativity
gives a horizontal operadic section; GKZ features give its smooth positive
metric chart; factor presentations give a ramified quotient; and proof
presentations occupy fibres over the same associahedral base.

### ETP

ETP gains a precise partial-section semantics. A boundary signature says
where a cell could attach, while provenance-rich constructor data says
whether it does. The open horns are now explicit targets rather than evidence
against the whole lineage.

### EML

EML becomes a semantic section and a possible refinement basis without being
misclassified as curvature. Its endpoint-derived residual is exact; genuine
branch curvature requires a local-system transport. This cleanly separates
universal expression syntax from global analytic continuation.

### Fold

The fold now has three mutually reinforcing forms: observer conditioning,
Schur/harmonic elimination, and path integration. The residual-Gram law is a
common algebraic engine, nested residuals compose, and operadic product charts
show where independent folds commute and where seam data must be retained.

### Factorization

Factorization gains an intrinsic geometric quotient rather than a list of
labels. Orbit, inertia, discriminant, metric degeneration, and ramification
are related without being collapsed. This connects algebraic factor data to
the same residual and metric atlas used by folds.

### Work2 and object-per-dimension

Work2's parented histories provide actual higher cells while the full archive
honestly remains height one. Object-per-dimension is now a relative typed
multidegree: attachment, proof, amplitude, Čech, refinement, and pro-directions
may interact through declared clocks or signs, but none is determined by
absolute cell dimension alone.

## 12. Kähler frontier

The framework materially sharpens the route toward the external Kähler
questions but does not solve them. The most developed route, toward Question
6.24 of *Towards Categorical Kähler Geometry*, has four gates:

1. compatible finite harmonic approximations and residual norms;
2. a uniform Green/contraction or replacement limit theorem;
3. descent of the minimizer using an additive coefficient carrier; and
4. identification with the paper's ramp-function harmonic equation.

Theory 63 supplies a finite model of gate one and part of gate two, plus
nonabelian/Witt prototypes for gate three. They do not yet act on the same
source norm space, and gate four is absent. All 29 audited source obligations,
the three conjectures, and the two questions remain open.

## 13. High-value frontier

The next frontier is no longer “find any connection.” It is to globalize the
strong local charts without erasing their collars or coefficient guards.

1. **Residual-Gram globalization.** Formulate the projector law for Hilbert
   modules, sheaves, and derived/solid coefficient objects, including
   singular nuisance subobjects through quotient or pseudoinverse data.
2. **Collared operadic descent.** Build a higher categorical composition law
   in which product-chart interiors and seam-crossing residuals glue, then
   test native Work2/ETP coherence against it.
3. **Branch-sensitive EML.** Replace principal-branch evaluation by germs or
   a logarithm/root local system and ask whether its monodromy transport
   couples to the operadic collar.
4. **Wild and derived ramification.** Extend the factor quotient beyond the
   characteristic-zero Vandermonde model and compare its cotangent/Fitting
   data with metric and descent residuals.
5. **Source harmonic comparison.** Place the finite Green approximations,
   additive Witt descent, and the source ramp-function norm in one typed
   comparison diagram; stop at the first map that cannot be constructed.
6. **Reflective higher-chart search.** Add product-collar, projector, and
   action/norm productions to the heuristic grammar, retaining every proof
   path and keeping independent reconstruction as the only promotion gate.

Theory 63 therefore marks maturity of the local unified mechanism, not the
end of discovery. The stable essence is now visible:

\[
\boxed{
\text{composition lives in the operadic base; meaning lives in typed fibres;}
\quad
\text{every nonconservative passage retains a reconstructive residual.}}
\tag{63.16}
\]

> **Freeze evidence, not ontology.**
