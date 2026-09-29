# Theory318 — sharp native ruler quartic rigidity and exact repair

Baseline `bd5b584933c11071ea4db19db7654c45ce461434`.
Receiver-local proof and exact executable certificate, advisory until root
adjudication. `automatic_promotions=0`. The sharp jet was discovered in the
frozen blind geometry pass before the source was read. Source-conditioned
work adds exact repair/positivity, equality reconstruction and sharper
scope controls; it is not independent discovery of the blind result.

## 1. The actual energy and its second-order obstruction

Use Theory306's genuine marked-ruler parameters
`R=1/2,rho=1,a=1/2,b=-3/2`, with positive squared circle radii 1/2,5/2.
In this section s is the ruler parameter, not a sphere-energy exponent.
For real X,Y,s put

    F1=(s-1/2)^2+3/4-(2s-1)X+Y,
    F2=(s+1/2)^2-5/4-X-(2s+1)Y,
    F3=X^2+Y^2-1,                 E=(F1^2+F2^2+F3^2)/2.

This is the declared constraint energy in ambient parameter coordinates;
points with nonzero F3 are not already exact unit ruler placements. It is
not asserted to be a canonical physical metric. The old raw squared-circle
equations differ by variable row operations and require metric transport
if the same off-stop energy is intended.

At p=(1,0,1), with v=(0,1,1), direct differentiation gives

    J=[[-1,1,-1],[-1,-3,3],[2,0,0]],
    r=D^2F_p(v,v)/2=(1,-1,1), ell=(3,1,2).

Since Jv=0, ell^t J=0 and ell^t r=4, the tangent has no second-order
zero-constraint correction. The new metric statement determines the size
of that obstruction after every transverse second-order correction.
For the path p+t v+t^2(a,b,0), its E coefficient at t^4 is

    e4(a,b)=((-a+b+1)^2+(-a-3b-1)^2+(2a+1)^2)/2
           =4/7+3u^2+2u v0+5v0^2
           =4/7+3(u+v0/3)^2+(14/3)v0^2,
    u=a+3/14, v0=b+5/14.

Here v0 is a scalar, distinct from the tangent vector v. Thus e4>=4/7, with equality exactly
`(a,b)=(-3/14,-5/14)`. Equivalently the residual orthogonal to im J is
`r_perp=(6,2,4)/7` and `||r_perp||^2/2=4/7`. Allowing a nonzero third
component of w adds only tangent gauge: equality corrections are
`(-3/14,-5/14,0)+q(0,1,1)`. Fixing s=1+t chooses q=0.

The explicit path

    X=1-3t^2/14, Y=t-5t^2/14, s=1+t

has residuals

    F1=6t^2/7+3t^3/7,
    F2=2t^2/7+5t^3/7,
    F3=4t^2/7-5t^3/7+17t^4/98.

Consequently E/t^4 tends to 4/7. This is a real curve in the actual
constraint-energy receiver, not a path of exact ruler solutions.

The transverse Hessian of E at p in coordinates X,Y is
`[[6,2],[2,10]]`, positive definite. The implicit function theorem applied
to the two transverse gradient equations therefore supplies a unique local
smooth stationary branch near p at fixed s, with positive transverse
Hessian after shrinking. Differentiating the stationary equations gives
the tangent above and the displayed equality correction. Thus its local
minimum has expansion `m(1+t)=4t^4/7+O(t^5)`. This is a local branch result,
not a global elimination algorithm. The next section does not rely on
choosing that stationary branch.

## 2. Universal all-points local modulus, with asymptotically sharp constant

Fix `0<d<=1/4` and the entire real box

    |X-1|<=d, |Y|<=d, |s-1|<=d.

Set l=1-d, h=1+d and define the exact rational constants

    U=(h+1/l)/2, V=d(2+d)/(2l), A=h+U, B=d+V,
    C1=((2h+1)A+B)/(4l^2), C2=(A+(2h-1)B)/(4l^2),
    M=1+C1^2+C2^2, k=(2+d)^2/(2h^2), c_d=k^2/(2M).

Then, for every real point in that box,

    E(X,Y,s) >= c_d (s-1)^4,                 c_d>0.       (1)

Proof. The first two equations are invertible linear equations in X,Y
for s>0. Their zero is

    x0=(s^2+1)/(2s), y0=(s^2-1)/(2s).

Writing z=(X,Y), z0=(x0,y0) and f=(F1,F2)^t gives the exact identity

    z-z0 = B_s f,
    B_s=[[-(2s+1),-1],[1,-(2s-1)]]/(4s^2).

Hence, with `(c1,c2)=(z+z0)^t B_s`,

    g(s):=(s^2-1)^2/(2s^2)=F3-c1 F1-c2 F2.             (2)

This follows by subtracting the squared norms of z and z0, so it is an
all-variable identity and not a numerical fit. In the box, |x0|<=U and
|y0|<=V; the displayed C1,C2 therefore bound |c1|,|c2|. Cauchy--Schwarz
gives `g(s)^2<=M ||F||^2=2ME`. Finally

    g(s)=(s-1)^2(1+1/s)^2/2 >= k(s-1)^2,

because 0<s<=h. Squaring proves (1), without any stationarity premise.

At d=1/4 the fully explicit constant is `4782969/77625625`.
As d decreases to zero, `(C1,C2,k,M)` tends to `(3/2,1/2,2,7/2)`, so
`c_d -> 4/7`. The explicit curve in section 1 lies in every box for all
sufficiently small |t| and has quotient E/t^4 tending to 4/7. Thus 4/7 is
the sharp limiting local modulus; no bound with a larger constant can
hold throughout any neighborhood of p. We do not claim c_d itself is the
optimal constant for a fixed nonzero box radius.

## 3. Exact coefficient repair preserves actual positivity

The quotient jet's target Gram matrix is `B=[[3,1],[1,5]]`. Its coefficient
map is

    T([[q00,q01],[q01,q11]])=(q00,2q01,q11).

For supplied rational symmetric Qhat, compute the exact residual
`e=(3,2,5)-T(Qhat)` and the explicit right inverse

    R(e)=[[e0,e1/2],[e1/2,e2]],       T(R(e))=e.

Thus `Qhat+R(e)=B` as an exact polynomial identity. Let eta be the maximum
absolute row sum of R(e). A supplied positive floor mu is accepted only
when exact leading-minor checks prove `Qhat-mu I` positive definite and
`eta<mu`. For any real vector x, the elementary estimate
`|x^t R(e)x|<=eta||x||^2`, obtained from `2|x_i x_j|<=x_i^2+x_j^2`, gives

    x^t B x >= (mu-eta)||x||^2.

This is actual coefficient repair plus a checked positivity reserve, not
rounding or a Boolean claim that an approximate identity is exact. The
example Qhat has diagonals 3001/1000,5001/1000 and off-diagonal 999/1000;
mu=2, eta=1/500 and the retained floor is 999/500. The correction, all
coefficient residuals and Sylvester minors are returned. False floors and
repairs exhausting the reserve are rejected. The repair rule is small and
fully explicit here; the source's large Coulomb correction operator is not
called or assumed to exist for this receiver.

## 4. Equality reconstructs geometry; controls prevent scope inflation

If E=0 in the box, (1) forces s=1. Then F1=F2=0 forces (X,Y)=(1,0).
Conversely this point is a zero. Its ordered marks are `(1/2,1/2)` and
`(3/2,1/2)`, with squared separation one. Their squared distances to the
centres (1,0),(0,1) are 1/2,5/2, the actual positive squared circle radii.
The lower bound therefore comes with native equality realization.

Three separate hostile controls matter:

- Enforcing F1=F2=0 gives E=g(s)^2/2 and quartic coefficient **2**, not 4/7.
  Away from s=1 near p its transverse X derivative is `2x0 g(s)!=0`.
  Exact constraint elimination is not energy minimization.
- At (2,0,1), the restricted one-variable family X=2,Y=0 has stationary
  s-energy with second derivative 14. The full gradient is (14,2,0), not
  zero. This control is outside the certified local box and refutes only
  promotion of family stationarity to full-space stationarity.
- The actual other native stop (-1,0,-1) has E=0. Therefore no positive
  global bound `E>=c(s-1)^4` can hold. Local rigidity is not global rigidity.

The Hessian's zero tangent does not imply a motion, strict Gram positivity
does not invent geometric equality, and repaired quotient-jet data do not
prove a global sphere or ruler theorem. Under the Theory306 redundant
presentation `G=L(x)F`, smooth pointwise metric transport with
`Q=(L^tL)^-1 L^t`, `W=Q^tQ+I-LQ` preserves E exactly. Freezing W at p
preserves the leading tangent jet but generally not the full nonlinear
energy. No arbitrary native metric, global marked-ruler selector, or
identification with the separate Theory317 integer lattice is supplied.

## 5. Executable and formal authority

`apoly/theory318_ruler.py` exposes `example_packet`, `receive_packet`,
`certificate`. The literal receiver is fixed to these native parameters;
inputs give an exact rational box radius, a point inside it, a symmetric
approximate quotient Gram and claimed positive floor. Booleans, floats,
wrong receiver/coefficient, extra claims, nonpositive/oversized radii and
out-of-box points reject. Rational literals have a 512-bit cap.
`theory318-ruler.json` is the deterministic exact receipt.

Twelve tests in `tests/test_theory318_ruler.py` check all-variable identities,
the sharp path, exact repair, equality geometry and hostile inputs. A small
grid corroborates (1) but is not its proof. The all-variable identity and
jet SOS are independently reconstructed symbolically in the tests.

`env-lean/EnvLean/Theory318Metric.lean` formalizes the actual quartic jet SOS,
the lower bound 4/7, its exact fixed-s equality correction, and the constant
obstruction pairing. It does not formalize the analytic local-box theorem,
the implicit function theorem application, source certificates or geometric
reconstruction. Its kernel results are a narrow reusable algebraic part of
the claim, not a shadow proof of the full geometry.
