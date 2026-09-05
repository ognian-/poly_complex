# Theory 79 — Exact cotangent correspondence cells and oriented moduli folds

Status: proved in the stated exact small-graph, translation-conjugate,
four-brane generic-chamber, and source-transfer scopes. Date: 2026-09-05.

## 1. The comparison object

Let (Q=T^2),

\[
 f(x,y)=\cos x+\cos y,
 \qquad O_Q\subset T^*Q,
 \qquad L_t=\operatorname{graph}(t\,df).
\tag{79.1}
\]

For sufficiently small nonzero (t), with the declared Sasaki-type almost
complex structure, brane/orientation data, and genericity hypotheses, the
small-graph comparison supplies an oriented correspondence between the Morse
moduli of (tf) and the corresponding exact-graph Floer moduli. The semantic
object is not merely a chain complex. It is the typed packet

\[
 \mathfrak F_t=
 (O_Q,L_t,\operatorname{Crit}f,\mathcal A_t,\mu_t,
  \mathfrak o,\overline{\mathcal M},\Gamma,\mathsf A),
\tag{79.2}
\]

where (Gamma) retains every analytic hypothesis and (mathsf A)
distinguishes native calculation from source transfer. The Morse trajectory
and pseudoholomorphic strip are related by a guarded adapter; they are not
declared to be the same object.

## 2. The product-torus chain and filtration

The critical points (M,X,Y,m) have value/index pairs

\[
 (2,2),\quad(0,1),\quad(0,1),\quad(-2,0).
\tag{79.3}
\]

Each of the four adjacent index-one pairs has two rigid oriented trajectories
with opposite signs. The guarded strip comparison transports all eight, so

\[
 q_1=0,
 \qquad CF^*(O_Q,L_t)\cong (\mathbb Z,\mathbb Z^2,\mathbb Z)
\tag{79.4}
\]

as an oriented graded chain group in this chamber. For (t>0),

\[
 \mathcal A_t(p)=t f(p),
 \qquad E_t(p,q)=t(f(p)-f(q)).
\tag{79.5}
\]

Thus every adjacent rigid strip has energy (2t), while each broken
(M\leadsto m) route has energy (4t). The unfiltered differential forgets
this nontrivial action-energy coordinate.

There are four compactified index-two one-manifolds. Each oriented boundary
is the difference of its (X)-broken and (Y)-broken routes. Their signed
augmentations vanish and their boundary terms are precisely the contributions
to (q_1^2=0). Hence the chain differential is a fold of an oriented moduli
boundary, not a substitute for that boundary.

## 3. Continuation retains relative dimension

Base translations of (79.1) lift to exact symplectic conjugacies. One
translation parameter gives four generator tracks, eight rigid-strip
cylinders, and four compactified-moduli squares. Two commuting translation
parameters give twelve oriented squares and four six-faced cubes. Every
complete carrier satisfies

\[
 \partial^2=0.
\tag{79.6}
\]

The endpoint chain maps are units and the chain homotopy vanishes, but those
shadows do not reconstruct the carrier: deleting any one of the 72
codimension-one faces leaves a nonzero second boundary, and erasing signs
breaks all sixteen squares and cubes. Parameter dimension, moduli dimension,
Maslov index, and attachment rank are therefore independent relative
object-per-dimension coordinates.

This is an exact conjugacy theorem, not a proof for an arbitrary moving graph.
The affine non-conjugate history remains an open horn whose missing faces are
parametric regularity, energy/no-escape compactness, oriented gluing, and
boundary identification.

## 4. The first associahedral fold

Choose four exact graph branes from the explicit phase family and then a
generic perturbation in their common pairwise Morse chamber. There are six
forward pairs and four intersection generators per pair, each with degree
profile ((1,2,1)). The source-backed gradient-tree/polygon comparison applies
for sufficiently small common scale.

The finite degree census contains

\[
 60\text{ rigid }q_2\text{ ports},\qquad
 56\text{ rigid }q_3\text{ ports},\qquad
 28\text{ one-dimensional }K_4\text{ relation ports}.
\tag{79.7}
\]

The two endpoint species of the Stasheff interval have aggregate degree
multiplicity (44) each, but their pointwise multiplicities disagree at
sixteen ports. Degree data therefore cannot establish the relation.
Orientation and component counts are essential.

Because every pair complex is perfect, (q_1=0). The signed pushforward of
the compact oriented (K_4)-moduli boundary then gives the scoped (n=3)
(A_\infty) relation

\[
 q_2(q_2(-,-),-)-q_2(-,q_2(-,-))=0.
\tag{79.8}
\]

Thus (q_2) is strictly associative in this chamber. Equation (79.8) does
not imply (q_3=0); the 56 possible rigid (q_3) ports and their coefficients
remain separate data. The relative fold is the signed count map from moduli
to coefficients, not an identification of gradient trees, polygons, and
algebraic operations.

## 5. Filtered data reconstructs signed graph scale

For a closed (n)-manifold and (L_t=\operatorname{graph}(t\,df)), native
exact-graph calculation gives

\[
 \operatorname{ind}_{tf}(p)=
 \begin{cases}
 \operatorname{ind}_f(p),&t>0,\\
 n-\operatorname{ind}_f(p),&t<0.
 \end{cases}
\tag{79.9}
\]

A certified nonconstant strip of (f)-drop (delta) has energy
(|t|\delta), so energy plus one labeled extremal Maslov degree reconstructs
(t). Independently, if the primitive is (tf+C), then any labeled pair with
unequal critical values gives

\[
 \boxed{
 t=\frac{\mathcal A_t(p)-\mathcal A_t(q)}{f(p)-f(q)}.
 }
\tag{79.10}
\]

This action-gap route is invariant under a common primitive shift. On the
torus, (t=(\mathcal A_t(M)-\mathcal A_t(m))/4). Unfiltered ranks, energy
alone, and the unlabeled action multiset do not reconstruct the sign.

## 6. The fold is now analytic, filtered, and parented

The campaign establishes the following compatible but nonidentical views:

\[
 \begin{array}{c}
 \text{gradient tree / trajectory}\
 \downarrow\;\text{guarded oriented comparison}\
 \text{Floer strip / polygon moduli}\
 \downarrow\;\text{relative signed-count fold}\
 \text{filtered }A_\infty\text{ coefficient}\
 \downarrow\;\text{chain or cohomology shadow}.
 \end{array}
\tag{79.11}
\]

The compactified moduli space retains the parent histories erased by signed
counting; action and energy retain metric information erased by the
unfiltered chain; associahedral incidence retains composition history erased
by strict associativity. This is a native realization of the unified rule
that a fold can preserve its loss as an attached residual rather than delete
it.

## 7. Consequences for the unified lineages

- **Fold.** Signed integration over oriented zero-manifolds and their
  compactified one-dimensional boundaries is a relative fold with an actual
  geometric carrier.
- **Work2 and ETP.** Broken trajectories, parameter faces, and Stasheff
  parenthesizations are ordered parent histories. Equal endpoint operations
  do not erase their higher incidence.
- **Object-per-dimension.** Morse degree, Maslov index, moduli dimension,
  parameter dimension, associahedral dimension, and attachment rank coexist
  and transform relatively.
- **Metrics.** Primitive action, strip energy, and Maslov sign form a
  reconstructive observer packet strictly stronger than unfiltered homology.
- **Poly and factorization.** The finite trajectory products factor boundary
  terms, while signed summation kills their augmentation. The factorization
  is retained on the moduli side even when its polynomial coefficient is
  zero.
- **EML.** Analytic cells now have a working discipline of domains, branches,
  jets, and source authority, but Theory 79 proves no EML identity. It
  supplies an adjacent model for how analytic macros should enter without
  being reduced to scalar syntax.
- **Reflection.** One unchanged search kernel correctly requested action,
  energy, grading, and orientation observers on held-out carriers. It found
  candidate routes, while native formulas, source transfer, and clean-room
  reconstruction alone supplied theorem authority.

## 8. Exact boundary of Theory 79

Theory 79 does not prove generic non-conjugate continuation, construct the
generic perturbation explicitly, enumerate individual polygon components or
coefficients, prove (q_3=0), establish all-arity (A_\infty) equivalence,
handle wrapping or bubbling outside the exact small-graph chart, construct a
Floer spectrum, or supply a complete Floer rewrite theory. The finite checker
does not prove an analytic moduli theorem. These are retained as typed open
horns rather than inferred from the successful correspondence.

> **Freeze evidence, not ontology.**
