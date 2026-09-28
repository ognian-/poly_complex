# Theory299 independent operator and metric review

Advisory skeptical review; `automatic_promotions=0`. Baseline
`f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd`. Reviewed scope is the local
mathematics in theory299-transport.md and theory299-metric.md and their
exact companions, not the supplied source's global constructibility claims.
This reviewer did not reread the external PDF or mutate the corpus.
The source digest and intake report remain the source lane's evidence;
the checks below reconstruct the receiver-local mathematics independently.

**Verdict:** the bounded written conclusions withstand reconstruction.
One executable domain hole was found and repaired by the main agent before
this review froze: triangle(p,h) now rejects nonreal, nonfinite and floating
parameters. No remaining mandatory mathematical repair was identified.
These are written proofs plus exact algebra, not formal verification or
automatic atlas promotion.

## 1. Actual cell metric and the information lost under elimination

For nodal values a,l,r at (p,h),(0,0),(1,0), the affine interpolant has
gradient `(r-l, (a-l-p(r-l))/h)`. Multiplying its squared length by area h/2
independently gives exactly the submitted energy. Its two rank-one terms
are nonnegative for real p and h>0. Their common kernel consists precisely
of constants, and the principal2-by-2 minor on apex/left is1/4, providing
an exact rank2 cross-check.

For two triangles glued at the addressed unit edge, summing the literal
energies and minimizing over the two apices gives `(h+k)(r-l)^2/2`.
The two eliminated scalar squares are independent, so staged and joint
elimination agree directly; the general Schur theorem is not needed to
guess this geometric adapter. The discarded interpolation coordinates
and vertical weights are real geometric information. The same static
boundary stiffness cannot recover p, even with h known.

The finite-element choice is declared rather than intrinsic to incidence.
The half-radius stop-to-triangle bridge is sound only with R>0: after
mapping the ordered marks to0 and1, the tangent center is at horizontal
coordinate1/2-s and height±R. Reflection chooses the positive side. The
metric lane permits R=0 in its constraint receiver, but that degenerate
case is correctly excluded from this nondegenerate triangle construction.

The initial triangle helper checked only height positivity. For example
`triangle(I,1)` returned a complex symmetric, non-Hermitian matrix, which
cannot certify this Euclidean positive energy. I reported that issue;
the main agent added exact finite-real checks and tests rejecting I,0.5,
and infinity. The reviewed implementation now respects the geometric guard.

## 2. Addressed frequency inversion is stronger than static inversion

For the one-apex model, A=1/(2h)>0 and
`B=-A(1-p,p)`. The rational response has a pole at A with nonzero residue
`-B^tB`: its residue cannot vanish because B*1=-A. Thus the pole determines
h. If R_B=B^tB is the unsigned residue matrix, then

```
B=-(R_B*1)^t/A,    p=-B_2/A.                        (1)
```

This reconstructs the sign without guessing an orientation of a rank-one
factorization. The independent test verifies (1) identically. The theorem
assumes the supplied one-apex unit-base model, boundary addresses and the
displayed spectral pencil zI-K; it is not unknown-incidence reconstruction,
not a spectrum-only result, and not an undeclared finite-element mass matrix.
Permuting the two boundary addresses exchanges p and1-p and must not be
silently identified in the addressed inverse problem.

For the inherited cellular two-triangle model, I built d1 and d2 directly
from the edges01,02,12,13,23 and faces012,123. The weighted edge Laplacian
is `d1^t d1+d2 diag(w1,w2)d2^t`. On retained edges01,13,23 its first two
diagonal entries are2+w1,2+w2. Since hidden elimination contributes only
negative powers of z, the high-frequency constant term really recovers
both weights. This proves the fixed-incidence statement and nothing about
recovering an unknown complex.

## 3. Full-gauge image invariance is not original equivariance

For the isometry T(a)=(c_i a), its orthogonal image projector has blocks
left multiplication by c_i c_j*. Full simultaneous conjugation preserves
the image iff it commutes with this projector: unitary invariance includes
invariance under the inverse and hence of the orthogonal complement.
Commutation of each block with every conjugation is equivalent to
`g(c_i c_j*)g*=c_i c_j*` for every unitary g, namely scalarity of that block.

The submitted classification follows without a hidden invertibility premise.
Choose a nonzero c_k. Scalarity of c_k c_k* makes it alpha I with alpha>0,
so c_k is invertible. From c_i c_k*=scalar I, every c_i is a scalar
multiple of c_k. Mass normalization then produces one common unitary u
and scalars lambda_i with sum|lambda_i|²=1. The converse is immediate.

Equivariance with the original source conjugation action is stricter:
T(gag*)=gT(a)g* for every a,g forces each c_i to commute with all g,
so every c_i must itself be scalar. When c_i=lambda_i u, the action
transported through the invariant image instead is

```
a -> u* g u a g*,   mu(a)=u aa* u* -a*a.             (2)
```

I checked both the group law of this action and the left-minus-right
moment formula. It is generally not the original action or moment.
The endpoint example u=X (Pauli) and g=Z gives target conjugation of
T(I) equal to-X, whereas T of source conjugation of I is X. At the
selfadjoint a=diag(1,0), the original moment is0 but (2) is diag(-1,1).
Thus the distinction is concrete, not only terminology.

For the interior rational frame c1=(3/5)X,c2=(4/5)Z, target conjugation
by Z of T(I) would require source preimage-I from the first block and+I
from the second. Its image is therefore genuinely not invariant. The
commutant dimension2,1,2 at the family endpoints/interior is consistent
with this classification; endpoint image invariance does not repair the
failure of original equivariance there.

The moving projection formulas are correct: differentiating T*T=1 gives
skew A, and the horizontal part B yields `dot(P)=BT*+TB*`. Since
P dot(P) P=0, `K=[dot(P),P]` is skew-adjoint and `[K,P]=dot(P)`.
The independent rational rank-one family checks this identity. Unitary
transport of P preserves its rank but says nothing about constant rank of
the coefficient commutant, which is a different family of equations.
Transporting the differentials as specified preserves a chain; keeping
them fixed still needs the stated compatibility and separate acyclicity.

## 4. Stop Jacobian and original circle equations

I reconstructed F and its Jacobian from the displayed circle placement,
then independently specialized generic exact parameters while leaving s
symbolic. Solving the first two linear equations and substituting gives

```
det J = 2Phi'/q -4Phi q'/q².                         (3)
```

The off-stop term in (3) is necessary. This identity is on the **linear
elimination graph** (X,Y)=(X(s),Y(s)), not at an arbitrary off-constraint
pose. The submitted code performs that substitution, and the proof text
introduces the identity after elimination. At a stop Phi=0, it reduces
to2Phi'/q. The upper-left block is invertible when rho>0 and q!=0, so
rank can only be2 or3; repeated root and rank2 are equivalent there.

Expanding the actual squared-circle equations independently gives
`circle1=F1+(u²+R²)F3` and `circle2=F2+(v²+R²)F3`. At a zero their
Jacobians differ by an invertible triangular row operation, proving
that the criterion concerns the original geometry, not only simplified
constraints. Positive fixed W then gives ker(J^t W J)=ker J.

The singular controls are both correct and must not be conflated. At
R=rho=1/2,s=0,a=0,b=-1 the two unit lifts are(-1,0),(0,-1).
At a=6/25,b=-31/25 the strict squared radii are1/100,149/100, but
X+Y=-37/25 implies squared norm at least1369/1250>1. A polynomial root
there has no real lift. The q!=0 service rightly refuses both cases,
without declaring both impossible.

The isolated double-root example provides a particularly sharp hostile
control. At its stop, the Jacobian kernel is spanned by(0,1,1). Along the
affine zero-mode path `(X,Y,s)=(1,epsilon,1+epsilon)`, exact substitution gives

```
F=(epsilon²,-epsilon²,epsilon²),  E=3epsilon^4/2.      (4)
```

Thus the zero Hessian mode has a nonzero quartic constraint energy. The
nonzero stop polynomial and unique q!=0 reconstruction exclude a local
nonconstant exact solution path. Infinitesimal rank loss is not a flex.

## 5. Local quintic repairs and source authority

The finite-real chamber0<U-V<2 makes the linear h-elimination coefficient
strictly positive for every finite real half-angle coordinate. I rebuilt
the rational sample directly from both squared-circle equations, obtaining
the stated h and monic residual quintic after removal of the designed
zero factor. A fresh independent Newton-sum calculation shows that the
displayed preparation cubic is exactly `-25/3` times the trace of the
cube of the centered quadratic transform; vanishing removes the intended
coefficient. The inverse quotient-algebra construction is checked by the
submitted tests and remains guarded by squarefreeness and root-map
injectivity.

The already-principal skip is necessary: the supplied example really
has preparation discriminant-135/16. Squared invariants lose the sign of
the quintic constant term; checking all three signed scaling equations
is the right receiver-local repair. Neither repair proves universal
parameter selection, the source's broad constructible-field statement,
or the deferred sextic transport and Galois claims.

Helpers such as quintic_lift consume the structured packet returned by
quintic_family. This review does not authenticate an arbitrary caller-made
dictionary as that constructor's output, and does not recommend treating
such an internal dictionary helper as a standalone search service without
its producer/receiver contract. The local source claims have been kept
strictly narrower than a global exact polynomial solver.

## 6. Validation and remaining guards

The independent suite imports neither submitted Theory299 implementation.
Its13 tests pass in0.782s. The reviewed submitted suites also pass:
7 transport tests in0.698s,18 metric tests in8.583s. The metric run emitted
only the existing mpmath bitcount deprecation warning. A review-test
development comparison initially compared two equal rational expressions
structurally; replacing it with exact zero of their factored difference
fixed the harness, not a mathematical claim.

No positivity, full-gauge original equivariance, unknown-incidence inverse,
nonlinear flex, canonical-metric or global source claim is inferred beyond
its stated premises. The only code-domain issue found was repaired. Main
receiver-local adjudication remains the promotion boundary. Reviewed file
hashes are in the JSON companion; a later changed hash requires checking
the changed dependency rather than silently inheriting this receipt.
