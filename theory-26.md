# Theory 26 — Analytic Moser Realization and the Typed Fold

Status: additive theorem synthesis. Date: 2026-08-30. Predecessor:
`theory-25.md`.

## 1. The new result

Theory 25 constructed formal Gauss–Manin transport for

```text
f_t=x^3+y^4+t*x^2*y^2
```

but did not know whether that transport came from geometry.  Theory 26 proves
that it does.  The decisive identity is

```text
(1-t^2*x/3)*x^2*y^2
  =(y^2/3)*f_x-(t*x*y/6)*f_y.
```

The coefficient `U=1-t^2*x/3` is a local unit, so

```text
V_t=-(y^2/(3U)) partial_x+(t*x*y/(6U)) partial_y
```

satisfies `partial_t f_t+V_t(f_t)=0`.  Its flow exists formally to every
order, has an inverse and a cocycle law, and is holomorphic on a common local
chart.

More strongly, the inverse flow is algebraic on a selected fourth-root sheet:

```text
Psi_t(x,y)=(X,Y)
X=x+t*y^2/3,
Y=y*S^(1/4),
S=1-t^2*x/3-t^3*y^2/27.
```

Direct expansion gives

```text
f_0(Psi_t(x,y))=f_t(x,y)
```

with contact unit one.  On `|t|<=1/4`, `|x|,|y|<=1/2`, the unit deviation is
at most `1/96` and the radicand deviation at most `73/6912`.  Thus the
basepoint branch `S^(1/4)=1` is holomorphic and

```text
det(D Psi_t)=(1-t^2*x/3)*S^(-3/4)
```

does not vanish.  The theorem is a local analytic right-equivalence, not a
global polynomial automorphism or a continuation through every complex
parameter.

The governing rule remains:

> **Freeze evidence, not ontology.**

## 2. Coordinate transport is the Gauss–Manin gauge

Pullback by `Psi_t` commutes exactly with the relative operators

```text
d,
df wedge,
D_u=df wedge+u*d.
```

Top forms include the Jacobian determinant; it is not an optional scalar.
After applying the corrected HPL projection,

```text
p_t Psi_t^* i_0 = G,
p_0 Phi_t^* i_t = G^(-1),
```

where `G` is Theory 25's fundamental Gauss–Manin gauge and
`Phi_t=Psi_t^(-1)`.  This equality holds coefficientwise through the tested
window and is explained at chain level by

```text
Psi_t^* i_0-i_t G=D_t h_t Psi_t^* i_0.
```

The representative square is therefore homotopy-commutative and genuinely
non-strict.  There is no residual orthogonal gauge in the primary family.
Two unequal Moser vector fields have unequal coordinate jets but induce the
same minimal transport, so the contraction forgets level-set motion that is
homologically inessential.

## 3. The typed fold

Let

```text
(C_t,D_t)  <-->  (H_t,0)
```

be a strong deformation retract with inclusion `i_t`, projection `p_t`, and
homotopy `h_t`.  A coordinate-flow chain isomorphism `F_(a,b)` folds to

```text
Fold(F_(a,b))=p_b F_(a,b) i_a.
```

Then

```text
Fold(id)=id,
Fold(F_(b,c)) Fold(F_(a,b))=Fold(F_(a,c)),
```

while representatives satisfy

```text
F_(a,b)i_a-i_b Fold(F_(a,b))
  =D_b h_b F_(a,b)i_a.
```

This is an **equivariant homological fold**: it removes a contractible kernel
and retains a strict minimal groupoid action.  It is not automatically the
witnessed occurrence fold of the HDAG line.  A precise one-way bridge now
exists: a typed occurrence-fold chain map with a chosen section and
contractible kernel induces such an SDR fold.  The converse would require an
occurrence coproduct, joint-display witnesses, and a reconstruction map that
the E6 complex does not presently contain.

The shared essence is therefore not “all folds are quotients.”  It is:

```text
large structured carrier
  -> essential carrier
  + explicit witness for what was forgotten
  + coherence under composition.
```

## 4. Geometry carried by the coordinate complex

The coordinate germ transports two different metrics.

Before folding,

```text
g_Psi=(D Psi)^T(D Psi)
```

is the pullback of the flat complex-bilinear coordinate metric.  Its lengths
and angles vary and its off-diagonal entry is nonzero, but

```text
det(g_Psi)=det(D Psi)^2
```

and all formal curvature components vanish.  Coordinate distortion is not
intrinsic curvature.

After folding, the six-dimensional carrier has the higher-residue metric:

```text
partial_t K=A(u)^T K+K A(-u),
G(u)^T K_t G(-u)=K_0.
```

This is a coordinate-induced residue isometry, not the rank-two Euclidean
metric and not by itself a Frobenius-manifold structure.

The intrinsic divisors are also typed:

```text
R_Psi=div(U)   on the selected branch domain,
B_Psi=div(S)   for the fourth-root cover.
```

Neither meets the guarded chart, but neither is globally erased.  The control
`(x,y)->(x^2,y)` has ramification `[x=0]` and pullback-metric determinant
`4x^2`, demonstrating why a nonunit Jacobian blocks isomorphic fold
transport.

## 5. Local topology and the remaining thimble boundary

Choose a sufficiently small base Milnor tube `T_0` inside the image of the
coordinate chart and set

```text
T_t=Psi_t^(-1)(T_0).
```

Then `Psi_t` is a literal orientation-preserving analytic biholomorphism of
the pulled-back tubes and their fibers.  For this family it replaces the
formerly external generic `mu`-constant transport leg.  It preserves a
pulled-back boundary, not necessarily the same round Euclidean sphere.

At the diagonal basepoint, the twelve `C3 x C4` product rays and the 72
period entries for the six Jacobian modes are explicit:

```text
Gamma((i+1)/3) Gamma((j+1)/4)
u^((i+1)/3+(j+1)/4) / 12
```

times their cyclic characters.  Character orthogonality gives symbolic rank
six.  Each ray has a transported local sector germ, and compact chains obey
exact change of variables.

The coordinate germ is local, however.  It need not continue along an
unbounded rapid-decay ray without meeting `U=0`, `S=0`, or a branch change.
Complete transported thimbles are therefore still open.  The
Sebastiani–Thom join-to-base-fiber comparison and the Laplace
rapid-decay-to-finite-cycle comparison remain named theorem arrows.

## 6. Four representation charts of one germ

Adjoin a fourth-root variable:

```text
A=Q[t,x,y,z]/(z^4-S).
```

The relations

```text
X=x+t*y^2/3,
Y=y*z
```

give four compatible descriptions.

### Polynomial and constraint charts

In `A`,

```text
X^3+Y^4=x^3+y^4+t*x^2*y^2.
```

As a constraint cell, the three equations

```text
X-x-t*y^2/3=0,
Y-y*z=0,
z^4-S=0
```

have output Jacobian `4z^3`.  The algebraic relation has four sheets; the
basepoint condition `z(0)=1` chooses one analytic section.  The resulting
polynomial-DAG substitution preserves evaluation, but no face-incidence
isomorphism of the original polyhedral presentation is inferred.

### EML chart

On the real guarded chart, `S>=6839/6912>0`, so the selected root is the lazy
macro

```text
z=exp((1/4)log S).
```

All constituent operations lie in Work 127's safe-real EML panel.  Its
first-jet relation `4z^3 dz=dS` reproduces the coordinate Jacobian.  The macro
is retained without materializing an enormous EML tree.  It is not a complex
branch-aware compiler; that requires `LogLift` or equivalent continuation
data.

### Matrix-factorization chart

The strongest new cross-chart comparison is categorical.  Over `A[z^-1]`,
Work 389's

```text
K((x,y),(x^2+t*x*y^2,y^3))
```

is explicitly intertwined with the coordinate pullback of the diagonal
factorization.  The intertwiner is the exterior action of

```text
[[1,t*y/3],[0,z]]
```

composed with a nilpotent contraction shear

```text
1+c*iota_0*iota_1,
c=-t*x*y/3+t^2*y^3/9.
```

Every matrix equation is exact and the determinant is `z^2`.  The map is
therefore a literal local MF isomorphism after localization.  Equality of
potentials alone would not prove this, and descent to the unextended
polynomial ring remains unproved.

The outcome is a typed cospan through common germ semantics.  It is not an
identification of polynomial, constraint, EML, and MF objects.

## 7. Symbolic Moser lanes

The primary syzygy is not isolated.  For

```text
f_t=x^a+y^b+t*x^(a-1)*y^s,
q=partial_t f_t,
```

two algebraic reduction loops close.

If `2s>=b`,

```text
U=1-((a-1)s/(ab))*t^2*x^(a-2)*y^(2s-b).
```

If `a>=3` and `b=2s+1`,

```text
U=1+((a-1)^2s/(a^2b))*t^3*x^(a-3)*y^(3s-b).
```

In either case explicit `A,B` satisfy

```text
Uq=A f_x+B f_y,
U(0)=1.
```

The associated holomorphic parameter ODE gives a local analytic
right-equivalence.  The formulas pass 158 exact bounded instances and cover
the E6, E8-like, 4–5, and 5–5 Work-392 fixtures.  Only E6 currently has a
closed coordinate expression.  The two lanes are not claimed exhaustive.

The modal quartic control remains decisive:

```text
x^2y^2 != 0 in Q[x,y]/(x^3,y^3).
```

Finite Milnor rank or a higher-residue constructor does not imply analytic
right-triviality.

## 8. The emerging global form

The unified object is now better described as a **typed adapter fibration
over semantic germs** than as one privileged cell complex.

For the E6 germ, its local fiber contains:

```text
polynomial/DAG presentation
constraint and branch cover
coordinate and metric geometry
relative twisted complex
minimal Brieskorn carrier
finite Milnor topology
matrix factorization
safe-real EML macro.
```

The complex structure organizes relations among these carriers:

```text
dimension 0  representation objects,
dimension 1  typed adapters,
dimension 2  equations, naturality squares, and homotopies,
dimension 3  composition coherence.
```

Six semantic cells attach literally: coordinate/twisted/fold, flat metric,
local Milnor fiber, localized MF, constraint/poly/EML, and the folded
groupoid associator.  The join facet is theorem-backed, the occurrence-fold
facet conditional, and the periodic-HKR and complex-EML facets open.

This is real traction for object-per-dimension, but not a frozen law that one
operation must inhabit one rank.  Dimensions describe the role an object
plays in a particular comparison complex.

The lineages now relate as follows:

```text
main poly line      supplies evaluable presentations and occurrence data
ETP                 can store syzygies as external proof-relevant cells
EML                 supplies a lazy elementary-function section of a cover
factorization       supplies a curved categorical carrier and intertwiner
Work2 topology      supplies phase, join, monodromy, and Milnor carriers
HDAG fold           supplies the occurrence-rich quotient paradigm
homological fold    extracts the contractible-kernel essential carrier
object-per-dim      organizes adapters, equations, and coherences by rank.
```

The proposed global essence is therefore:

> Mathematical operations arranged in a complex acquire additional meaning
> from their interfaces, alternative presentations, transport maps,
> forgotten-kernel witnesses, and higher coherence.  Evaluation is only the
> lowest shadow of that structure.

## 9. Scope and frontier

The Work-395--406 rubric closes at `122/124` after an independent
standard-library reconstruction of 420 exact equations.  The two unawarded
points are exactly the global rapid-decay transport not justified by a local
coordinate germ.

The active frontier is:

1. continue the coordinate germ along complete decay sectors or prove an
   obstruction from `U`, `S`, and monodromy;
2. materialize the Laplace comparison between rapid-decay and finite cycles;
3. construct curved/Connes-corrected periodic MF/HKR chains;
4. build complex branch-aware EML with coherent lifts;
5. construct an actual occurrence-to-chain map with contractible kernel;
6. match any old tesseract facet by its exact oriented semantic boundary;
7. develop separate positive-characteristic and nonisolated/ICIS carriers.

The local analytic, homological, topological, and representation theorems are
promoted.  None is selected as the ontology of all computation.
