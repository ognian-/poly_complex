# Guarded metric constraints, stop collisions, and signed quintic recovery

Theory299 metric lane; baseline `f6fd138c5`. This is a receiver-local
construction from the supplied Joseph Shipman, *General quintics and sextics
are solvable with marked ruler and compass*, September 2026, 17-page PDF.
The source SHA256 is
`0123d0bd13a9901edb68bde738e314bb5432e50d82225eef87b449f4362e378a`.
The entire PDF was read; the mathematical intake here is restricted to
Sections2.1–2.3 and3.1–3.3. AppendixC's deferred theorem and the broad
constructible-field/Galois statements are not promoted. No source download
or modification was made. `automatic_promotions=0`.

The new metric object is a **configuration constraint receiver**: a specified
tangent marked-ruler operation, exact Euclidean placements, and their local
constraint energy. It is not a metric on an arbitrary poly complex. Tangent
neusis is an explicitly supplied operation, not a free consequence of CW
incidence, an arbitrary algebraic root, or a chain degree. Integer degree,
Hilbert-module trace dimension, intrinsic geometric metric, and a local
constraint Hessian remain separate types.

## 1. Nonsingular stop reconstruction

Fix exact real parameters `R>=0`, `rho>0`, and
`rho²-a>0`, `rho²-b>0`. The mark circles have centres `(rho,0)`, `(0,rho)`
and those positive squared radii. Put

    u=s-1/2, v=s+1/2, q=uv+R²,
    A=u²+R²+a, B=v²+R²+b.

Use the oriented normal `n=(-Y,X)` to a unit ruler direction `(X,Y)`.
Its ordered marks are

    p1=(uX-RY,uY+RX), p2=(vX-RY,vY+RX).

The circle equations, after imposing `X²+Y²=1`, are

    A=2rho(uX-RY), B=2rho(RX+vY).

When `q!=0`, their unique solution is

    X=(vA+RB)/(2rho q), Y=(-RA+uB)/(2rho q).

Writing `Phi` for the source's monic sextic, direct expansion proves

    X²+Y²-1 = Phi(s)/(2rho²q²),
    2Phi=A²(v²+R²)+B²(u²+R²)+2RAB-4rho²q².

Hence in this chart real polynomial roots correspond bijectively to these
oriented placements, and both marks satisfy their original circle equations
and have squared separation1. Realness, positive radii, root equality and
`q!=0` are separately checked. The code rejects approximate input and
undecidable symbolic sign claims. It is an exact supplied-input service,
not a root finder or proof of global constructibility.

At `R=1/2`, direct coefficient comparison gives

    P=a+b+1-2rho², Q+S=(a+1/2)²,
    Q-S=(b+1/2)², T=(a+b+1)²/4,
    S²=4T(Q-T).

For a supplied principal sextic `y^6+A0 y^4+B0 y²+C0 y+D0`, with
`D0>0` and `4B0D0-C0²>0`, the positive scale squared is
`k=4D0²/(4B0D0-C0²)`. Square-root branch choices are checked against
the coefficient product and the actual scaled polynomial, then against
strict geometric positivity. The reference `G4` gives `k=12/11` exactly.
This inverse does not supply the source's general preparation/transport.

## 2. Singular controls and a corrected assessment

The denominator guard is not merely numerical conditioning. At
`R=rho=1/2,s=0`, `q=0` and polynomial elimination can forget unit direction.
Two different controls must be kept:

* `a=0,b=-1`: `Phi(0)=0` and the linear equations say `X+Y=-1`.
  There are two real unit lifts, `(-1,0)` and `(0,-1)`. The inverse service
  rejects the singular chart but does **not** assert nonexistence. This
  explicitly corrects an earlier informal/read-only description of this
  parameter tuple as having no unit lift; no old evidence is rewritten.
* `a=6/25,b=-31/25`: both circles are strict, with squared radii
  `1/100,149/100`, and `Phi(0)=0`; the equations instead require
  `X+Y=-37/25`. Cauchy–Schwarz forces
  `X²+Y² >= (37/25)²/2=1369/1250>1`. No real unit lift exists.

Thus positivity plus polynomial vanishing is insufficient on `q=0`.
Singular-chart analysis is a separate reopening, not automatic rejection of
every singular placement and not automatic acceptance of an eliminated root.

## 3. Exact collision, rank loss, and local energy

In the coordinate order `(X,Y,s)` define

    F=(A-2rho(uX-RY), B-2rho(RX+vY), X²+Y²-1),
    J=dF/d(X,Y,s).

The upper-left2-by-2 block has determinant `4rho²q`. Eliminate `(X,Y)`
along the first two equations. Its third residual is
`g(s)=Phi(s)/(2rho²q²)`. The block determinant identity gives, even off a stop,

    det J = 4rho²q g'(s)
          = 2Phi'(s)/q - 4Phi(s)q'(s)/q².

At a nonsingular stop this reduces to `det J=2Phi'(s)/q`. Because the
first block remains invertible, `rank J` is at least2. A repeated root
is therefore equivalent to rank2 (a one-dimensional infinitesimal kernel);
a simple root is equivalent to rank3. This proof concerns the fixed
parameter configuration, not a conjectural geometric similarity.

The actual squared-circle constraints differ from the first two entries of
`F` by `(u²+R²)F3` and `(v²+R²)F3`. At a zero, the associated Jacobians
differ by an invertible triangular row operation, so the rank criterion is
also valid for the original geometric equations.

For any positive definite fixed weight matrix `W`, the energy
`E=F^T W F/2` has, at a stop, Hessian `J^T W J`. Its kernel is exactly
`ker J` by positivity. The executable bounded service takes positive
diagonal `W`; the argument is valid for any positive definite `W`.
This is a local quadratic response with declared coordinate and constraint
weights, not a canonical cell metric.

There is a useful exact counterexample to promoting infinitesimal rank loss
to a nonlinear flex. At `R=1/2,rho=1,a=1/2,b=-3/2`,

    Phi=s²(s²-1)².

The stop `s=1` has direction `(1,0)`, `q=1`, rank2 and a Hessian zero mode.
Nevertheless the stop is isolated: nearby `s` must be one of the finitely
many roots of this nonzero polynomial, and its direction is uniquely
reconstructed. A zero mode is not a nonconstant path of exact solutions.
The regular control `a=-7/10,b=1/2,s=1` has direction `(3/5,4/5)` and
rank3. Both controls have strict positive circle radii.

## 4. A finite real quintic chart, with actual coefficient signs

For the source's second configuration put `D=U-V`, `W0=U+V` and
`tau=D/(D-2)`. In the chamber `R>0,0<D<2`, use

    X0=((tau²+tau-2)W0-2)/4,
    n=(-2z,1-z²)/(1+z²), v=(1-z²,2z)/(1+z²),
    p1=Rn+hv, p2=Rn+(h+1)v,
    C1=(X0+U,-R), C2=(X0+1+V,-R).

The squared radii are `U²+4R²,V²+4R²`. Subtracting the two circle
equations leaves a linear equation in `h`, whose coefficient is

    2[D+(2-D)z²]/(1+z²).

This is strictly positive for every finite real `z`. Eliminating `h` thus
creates no finite-real ambiguity in this chamber. Substitution in one
circle equation, removal of the designed `z=0` factor, and exact
coefficient checks provide the residual principal quintic. Degenerate
degree drops are explicitly rejected; the infinite half-angle direction
is not included in this service.

For `U=1/2,V=-1/4,R=1/2`, the independently eliminated result is

    X0=-16/25,
    h=-(70z²+125z+48)/(25(5z²+3)),
    f(z)=z^5+(1199/475)z³+(7484/11875)z-24/475.

At the same `U,V` and
`R=(3+4sqrt(3458))/1175`, `z=1` is an exact non-designed stop; direct
substitution checks both circles and unit spacing. These are explicit
local constructions, not a verification of the source's universal
parameter-selection claim. The source's free-parameter conditioning
optimization is deferred rather than assessed by candidate volume.

The invariants `J=Q/P²,K=S²/P^5` lose the sign of `S`. A supplied scale
must therefore satisfy **all three** equations

    Lambda² P_family=P, Lambda^4 Q_family=Q,
    Lambda^5 S_family=S.

For the displayed rational family, replacing target `S` by `-S` leaves both
invariants unchanged, but `Lambda=+1` fails and `Lambda=-1` succeeds.
This repairs the source's positive-square-root shorthand without claiming
that invariant equality alone supplies every missing branch condition.

## 5. Preparation must skip an already-principal quintic

For `f=x^5+x³+x/4+1/100`, no quadratic transform is needed. The source's
displayed preparation equation would nevertheless reduce to

    -5sigma²+(5/4)sigma-1/2=0,

with discriminant `-135/16`; it has no real root. The executable repair
first centres the quintic and skips the transform if the squared term is
already absent. Otherwise it requires a supplied exact real preparation
root, checks the equation and resultant coefficients, and rejects a
noninjective root map. The inverse is constructed by an actual five-by-five
linear solve in the quotient algebra, not an assertion that nothing is lost.
A supplied `sigma=0` control on
`x^5+x³+x²-(23/10)x+1` verifies the recovery identity modulo the input.
Repeated-root input is rejected by this bounded service, not covered by
an implicit squarefree-reduction claim.

## Evidence and authority

`apoly/theory299_metric.py` contains the source-independent symbolic
identities and guarded supplied-input functions. `tests/test_theory299_metric.py`
has18 exact tests, including all controls above. `theory299-metric.json`
is the deterministic serialized `evidence()` packet. The first development
run had one syntactic test-comparison failure: expanded factors
`(s-1)²(s+1)²` were compared structurally with `(s²-1)²`; the corrected
test compares the exact expanded difference. It was not a mathematical
counterexample and no failed receipt is promoted.

The verified runtime is the existing `apoly-audit4` environment via
`glibc-local-run`, with `PYTHONDONTWRITEBYTECODE=1` and absolute paths.
SETUP.md's older conda activation instructions were read but do not identify
the currently callable interpreter. The main campaign owns publication,
cross-lane gluing/Schur integration, and recurrent-lane receipts. This packet
does not modify the atlas or grammar and makes no global constructibility,
arithmetic, Hodge, canonical-metric, or nonlinear-flex claim.
