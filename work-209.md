# Work 209 — branch-equivariant EML diagonal transport

Status: complete.

Date: 2026-08-28.

Fifth work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 209 decorates the EML occurrence diagonal with Work 196's two-sheet root
local system.  Simultaneous deck transport commutes exactly with duplication,

\[
(\tau\times\tau)\Delta=\Delta\tau,
\tag{209.1}
\]

but its action on the EML output is affine rather than a bare sign.  For a
root \(y\) on sheet \(s\), the lifted logarithm satisfies

\[
L(\tau y)-L(y)=(1-2s)\pi i.
\tag{209.2}
\]

Consequently the diagonal EML value

\[
h_s(y)=e^y-L_s(y)
\tag{209.3}
\]

transports by

\[
T_s(z)=z+e^{-y}-e^y-(1-2s)\pi i.
\tag{209.4}
\]

The derivative of this correction transports first jets exactly.  A
one-sided deck control reveals the main new obstruction: all tested first
tangents agree while values differ by \(\pm\pi i\).  Jets therefore do not
recover locally constant branch data.

## 2. The branch-aware diagonal

The finite carrier has sixteen states \((k,s)\), with base phase
\(k\in\mathbb Z/8\) and sheet \(s\in\mathbb Z/2\).  Its root and lifted log
are

\[
y_{k,s}=\exp\!\left(\frac{\pi i(k+8s)}8\right),
\qquad
L_{k,s}=\frac{\pi i(k+8s)}8.
\tag{209.5}
\]

The occurrence carrier is the fiber product \(B\times_XB\), not an untyped
Cartesian product.  The diagonal sends \((k,s)\) to the same sheet in both
occurrences.  Sixteen state checks and 48 tangent checks verify (209.1).

## 3. Affine EML deck action

On occurrence pairs define

\[
H(y_L,y_R)=e^{y_L}-L(y_R).
\tag{209.6}
\]

Componentwise deck transport toggles both sheets and negates both roots.  For
all 32 branch-aware occurrence states, adding (209.4), with the right sheet
supplying the logarithmic shift, gives the transported value.  Ninety-six
independent tangent comparisons also pass.

On the diagonal, differentiation gives

\[
dh=\left(e^y-\frac1y\right)dy,
\qquad
dT(q)=q+(-e^{-y}-e^y)dy.
\tag{209.7}
\]

Sixteen values and 48 first jets commute with deck transport.  Applying
\(T\) twice is the identity in all sixteen states.  The largest floating
residual is (10^{-15}); the formulas themselves supply the exact analytic
identity.

## 4. Compatibility with the EML resolution

Work 207's displayed tokens `uL`, `uR`, `joined`, and `diamond` remain
distinct under the branch decoration.  In split coordinates the occurrence
difference transforms as

\[
\tau(u_L-u_R)=-(u_L-u_R).
\tag{209.8}
\]

The diagonal kills it both before and after deck transport.  Thirty-two value
and 96 tangent checks verify this odd action, while sixteen copies of the
fold square retain their branch tokens.

This compatibility does not turn an integral chain-basis change into an
isomorphism of branch-semantic states.

## 5. The one-sided surprise

Apply \(\tau\) to the left occurrence only.  Every diagonal state leaves the
diagonal carrier.  Comparing that off-diagonal value with the genuinely
shared deck partner gives

\[
H(-y,y)-h_{1-s}(-y)=\pm\pi i,
\tag{209.9}
\]

with eight defects of each sign.  Yet the derivative of the locally constant
term vanishes, so all 48 tested tangent comparisons agree.

Thus

\[
\boxed{
\text{first-jet agreement does not imply branch-aware value agreement}.}
\tag{209.10}
\]

This is stronger evidence for the typed-complex architecture: value, tangent,
and branch transport must be separate fields with explicit compatibility
maps.

## 6. Erasure and discriminant controls

Erasing sheets collapses sixteen diagonal states to eight base states.  Root
squares survive, but EML values, the affine correction, and monodromy do not.
At \((x,y)=(0,0)\), the algebraic relation \(y^2=x\) remains defined, while
the étale root cover, lifted log, EML diagonal, first tangent, and deck
correction all fail.  No equivariance is extended across the discriminant.

## 7. Scope

This is a theorem about the supplied finite phase local system.  It does not
substitute a global principal logarithm, prove unrestricted analytic
continuation, select a preferred branch representation, or establish a
generic sheaf base-change theorem.

The report identifier is

```text
Coh_poly/work209-branch-diagonal-base-change/v1
```

with digest

```text
1f981d72a16024c9cc8345535ea2a1d9612de303db4fd56f27da1a7bb7398be8
```

Work 210 now tests the proof direction by adding exactly one constructor for
the already typed Peiffer boundary, without silently filling any other hole.
