# Independent reconstruction of the old-CI marking comparison

Status: the mathematical route passes, conditional on the root proof retaining
these exact maps, projector and boundary arguments. The root service has not
been reviewed by this receipt. No automatic promotion occurs.

I reconstructed the intersection from `apoly/theory291_hodge_cycles.py` and
`apoly/theory293_hodge.py`, rather than using a norm or inferred period basis.
Write the dense cylinder as
`(lambda*x,lambda,lambda*z,r,1,w)`, where `z^8=x^8+1` and `w^8=r^8+1`.
The actual three CI equations give

```
lambda=w^2/a,   z^2*w^2=omega*x*r,
(R^2+1)(X+i)-2(R+i)=0,   X=x^4, R=r^4, a^2=omega.
```
The curve equations and second relation imply
`G=(X^2+1)(R^2+1)-4XR=0`. If
`H=(X+i)R-(1+iX)` and `F=(R^2+1)(X+i)-2(R+i)`, then
`G=(X-i)F-2H`. On the dense open `X^2+1 != 0`, this identifies the
scheme intersection with the single graph

```
R=(1+iX)/(X+i),  v*v'=omega,  W'=2iW/v^4.
```
The alternative root `R=-i` of F forces w=0 and is boundary. The cylinder
ratio is unique. Since the actual degree-eight map h to the smooth genus-three
curve is generically étale, the graph pullback is generically reduced on every
horizontal component. Its horizontal multiplicity is therefore one.

The global mixed-class comparison requires a localization argument. The old
CI meets each blowup center in only finitely many points (on the left,
`x2=0, x0^4+i*x1^4=0`, and the analogous right equations). Delete these and
the coordinate zeros from each curve. Over the product of the remaining
opens, the intersection avoids both exceptional cylinder sections, so the
adjoint divisor agrees with the graph above. The difference of the global
adjoint and its closure is supported on the removed vertical/horizontal factor
divisors, by localization. Such divisors have zero H1 tensor H1 component.
This establishes the needed mixed comparison without assigning uncomputed
exceptional multiplicities.

For forms beta0=v^2 dv/W and beta1=dv/W, direct differentiation gives

```
tau^* = [[0,i*omega/2],[-i*omega,0]],
rho_q^* = diag(-i,i),  rho_x^* = diag(zeta,zeta^3).
k^* eta = beta0-c beta1,  k_* = [1,-1/c].
```
Here the row for k_* follows from `k^* k_*=1+sigma^*`, not from a normalized
complex basis. The middle genus-three differential is orthogonal to k*H1(E).
All relevant tau blocks are off diagonal, so their pairings with the pulled
elliptic graph are precisely the four characters retained by the actual e.
The e projector can therefore be inserted without changing these pairings.

To fix signs and variance, restrict `(k x k)^* Gamma_alpha` to `Gamma_tau`.
Its intersection is `deg(alpha k-k tau)`. Removing the two factor components
leaves `-Tr(lambda*conjugate(k_* tau^* k^*))`. Pullback by h x h multiplies
by64. Dividing by the actual Gram diagonal32 gives the marked coefficient.
This derives the sign from actual graph intersections. In particular, with
cup(h,l)=1 and the usual Koszul tensor convention, the mixed diagonal is
`l tensor h-h tensor l`; the opposite sign in the earlier normalized graph
vector does not affect its norm but should not be used to calibrate a class.

The independent Sage computation gives contractions `(omega,-omega,0,2)`
for c=1+i, hence coordinates `(-8n,8n,0,-8m)`. The original m=-2,n=1
therefore gives `(-8,8,0,16)` and square12288. All four c sheets were checked:

| c/(1+i) | Original coordinates (A,B,C,D) |
|---|---|
| 1 | (-8,8,0,16) |
| i | (-8,-8,-16,0) |
| -1 | (8,-8,0,-16) |
| -i | (8,8,16,0) |

Each lies in V1. An initial hand calculation held the B contraction fixed
incorrectly on the i sheet; exact multiplication corrected it before this
receipt. There is no remaining branch contradiction. For the first sheet,
Z=-8v1+8v2 and rho_q*Z=-8v1-8v2, so
`v1=-(Z+rho_q*Z)/16`, `v2=(Z-rho_q*Z)/16`.

This is equality of rational cohomology classes of the explicit signed cycles.
It does not prove an equality of Chow classes with the old representatives,
ambient integral saturation, an effective positive representative, or a
coordinate-free choice of sheet.
