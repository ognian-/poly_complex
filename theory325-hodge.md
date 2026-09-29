# Theory325 — effective matching period and the two-fibre exactness wall

Baseline `c9a958f1e9db27dd32656d8d73c841dfdacd670d`. This conditioned
construction starts after the blind halo was frozen at
`a322781b701f3937fc34349a9b0244b1c535f87e7bc96dc732405bc35f594148`.
The source versions, exact anchors, hypotheses and authority distinctions
are recorded in `theory325-corpus-hodge.md/json`. Root alone adjudicates;
`automatic_promotions=0`.

The outcome is an actual effective period bound on the entire complex disk
`0<|a+1|<=1/8`, and a geometric obstruction to transporting the isolated
Kodaira-fibre Weinstein model over the common two-fibre domain with its
given holomorphic symplectic form. This is **not** an effective regulator
nonvanishing bound. We derive the homogeneous period equation and explain
precisely why it does not determine the normal-function regular term.

## 1. A fixed actual domain and its smooth transport

Retain the smooth resolved Kummer family, including its central fibre:

    S_a=Km(E_a x E_a), E_a: w^2=x(x-1)(x-a), epsilon=a+1,
    f_a:S_a -> P1, y^2=t(x-1)(x-t)(x-a)(a*x-t),
    Omega_a=dx wedge dt/y.

The source supplies the smooth projective family over `a notin {0,1}`.
The simultaneous Kummer construction can also be made directly: label the
sixteen two-torsion sections on this simply connected parameter disk, blow
up their product fixed points, and take the involution quotient. This
preserves a smooth proper family and its nowhere-zero descended two-form.

Set `D={|t-1|<=1/2}` and `W_a=f_a^-1(D)`. For `|epsilon|<=1/8`,

    |a^2-1| <= 2|epsilon|+|epsilon|^2 <= 17/64 < 1/2,
    |a-1| >= 2-|epsilon| >= 15/8 > 1/2.

The other singular values `0,infinity` are outside D. Thus at `epsilon!=0`
the domain contains exactly the two I2 fibres at `1,a^2`; at zero it
contains the single I4 at 1. The boundary contains no critical fibre.
This is a fixed two-critical-value domain, not a uniformly isolated I2
disk. The discriminant is the inherited literal factorization

    Disc_x=t^8(a-1)^4(t-1)^2(t-a)^4(t-a^2)^2.

Here is the differential-topological transport argument, including the
boundary. The projection of the total smooth K3 family to the a disk is a
proper submersion. On `|t-1|=1/2`, the vertical differential of f is
surjective; a lift of a parameter tangent vector can therefore be corrected
by a fibre tangent vector to stay tangent to this boundary. The restricted
projection on the boundary is a submersion too. The proper-submersion
theorem for manifolds with boundary gives a smooth bundle `W -> {|epsilon|<=1/8}`,
with compatible collar transport. The parameter disk is contractible, so
its homology local systems are trivial. This is not a symplectic-triviality
or Liouville assertion.

For small central t-radius the I4 neighborhood retracts onto its four
rational components. This local-plumbing fact is also part of the pinned
Kodaira source. Extending the radius to 1/2 adds only a regular annular
fibration: a horizontal lift of the radial direction identifies that
annular region with a boundary collar. It changes no homotopy type.
Consequently each W_a has

    H2(W_a,Z)=Z^4, H1(W_a,Z)=Z, H0(W_a,Z)=Z,
    Hk(W_a,Z)=0 for k>2.

The basis of H2 transported from the center is ordered
`(E_old,C_plus,E_new,C_minus)`. Its intersection matrix is the I4 matrix,
with diagonal -2 and adjacent entries 1. Statements about exactness below
use this full H2, not only the visible nearby algebraic components.

## 2. The actual missing matching coordinate and boundary monodromy

Let `F=(1,1,1,1)`. The specialization formulas already reconstructed in
Theory324 give the four nearby I2 component classes, in the above flat
central basis:

    t=1:   e=(1,0,0,0), d=(0,1,1,1),
    t=a^2: n=(0,0,1,0), h=(1,1,0,1).

Their one relation is `e+d=n+h=F`, the geometric equality of fibre classes.
Their image V has rank three and is **saturated**:

    V = ker(q:Z^4 -> Z), q(x0,x+,xn,x-)=x+-x-.

Indeed q is surjective, kills e,d,n, and a vector with x+=x-=k equals
`x0*e+k*d+(xn-k)*n`. Thus the quotient `H2(W_a,Z)/V` is Z. It is not
permissible to identify the full two-fibre domain with a disjoint sum of
the two local I2 neighborhoods: their four component classes satisfy a
relation and omit a matching coordinate.

For the actual boundary class `beta=C_plus-C_minus`, `q(beta)=2`.
The integral transported class `gamma=C_plus` maps to 1; beta is twice
this primitive quotient generator. Equivalently `V+Z*beta` has index two
in H2. This is the **local domain** lattice statement, not a full K3
Neron–Severi saturation computation. Beta itself is primitive in Z^4.

The outer torus-bundle boundary has monodromy conjugate to `T^4`, where
`T=[[1,1],[0,1]]` and loops are positive. It is transported through the
smooth boundary family. Choose distinguished paths to the two nearby
critical values. Their positive I2 monodromies are squared Dehn twists
about primitive torus cycles delta1,delta2, and their product is the outer
monodromy. With `k=intersection(delta1,delta2)`, the transvection identity
is

    trace(T_delta1^2 T_delta2^2)=2-4*k^2.

The outer trace is 2, hence k=0. Primitive zero-intersection cycles in a
rank-two symplectic lattice agree up to sign. In a common marked basis
the two matrices are both `T^2` and their product is `T^4`. This fixes a
genuine cohomological/boundary constraint on any later gluing. It supplies
neither contact-boundary data nor a wrapped-category functor.

## 3. The exact period of beta, with its Kummer normalization

At the center define the automorphism of E_-1

    g(x,w)=(1/x, i*w/x^2), g^*(dx/w)=i*dx/w.

It differs from the square-lattice CM automorphism by a two-torsion
translation, which acts trivially on H1. In the product model the graphs
of g and -g map to C_plus and C_minus respectively: for t=x1*x2=1,

    y=x1*w1*w2=+i*(x1^2-1) or -i*(x1^2-1),

which is precisely the component labeling used in the actual cycle.
The quotient map from the blown-up abelian surface sends each strict
graph to its rational component with degree two. The exceptional classes
have zero holomorphic period. Moreover

    pullback(Omega_a)=(dx1/w1) wedge (dx2/w2),

with coefficient exactly one, by the displayed change of variables.
Transport these cycle identities in the smooth families over the disk.

Choose an oriented symplectic basis alpha,b of H1(E_-1,Z) so that
`g_*alpha=b`, `g_*b=-alpha`, with periods `A(-1)>0` and `B(-1)=i*A(-1)`.
Continue it flatly. If a closed graph class induces the matrix g_* on
H1, the wedge pairing is

    integral_Graph(g) omega1 wedge omega2
       = A*period(g_*b)-B*period(g_*alpha)=-(A^2+B^2).

The opposite graph has the negative value. Dividing their difference by
the quotient degree two therefore gives the exact flat period

    Z(a):=integral_beta Omega_a = -(A(a)^2+B(a)^2).       (1)

No factor of two, Tate factor or period-lattice quotient has been omitted.
Reversing beta reverses Z. These are closed-cycle periods of the actual
holomorphic form, not the membrane normal function.

There are convenient literal integral representatives on the whole disk.
Write `mu(u)=du/sqrt(u*(1-u))` and take the square roots positive at epsilon=0:

    A(a)=2 integral_0^1 mu(u)/(1+u-epsilon*u)^(1/2),
    B(a)=i*C(a),
    C(a)=2 integral_0^1 mu(u)/(1+u-epsilon)^(1/2).       (2)

A is the doubled lifted interval `[a,0]` after x=a*u and B is the
appropriately oriented doubled interval `[0,1]`. Their intersection is
one. The two periods are positive-real and positive-imaginary at the CM
point, respectively. All radicands avoid zero on the disk. Thus the
chosen branches analytically continue the marked periods without a
moving-endpoint ambiguity. Equations (1)-(2) yield `Z=C^2-A^2`.

## 4. A certified complex period disk, using positive integral coefficients

Let `c_n=binom(2n,n)/4^n` and `J0=integral_0^1 mu/(1+u)^(1/2)`.
Absolute uniform convergence for `|epsilon|<=r<=1/8` allows integration
term by term. Write

    C-A = sum_(n>=1) d_n*epsilon^n,
    d_n=2*c_n integral_0^1 mu*(1-u^n)/(1+u)^(n+1/2),
    d_1=integral_0^1 mu*(1-u)/(1+u)^(3/2)>0.

Since `1-u^n <= n*(1-u)` and `1+u>=1`,

    0<d_n <= 2*n*c_n*d_1.

Consequently

    |(C-A)/(epsilon*d_1)-1|
       <= (1-r)^(-3/2)-1 <= (1-r)^(-2)-1.             (3)

Each of A,C differs from `2*J0` by at most
`2*J0*((1-r)^(-1/2)-1) <= 2*J0*r/(1-r)`. Hence

    |A+C| >= 4*J0*(1-2*r)/(1-r).                     (4)

Use the elementary beta integrals `integral mu=pi` and
`integral mu*(1-u)=pi/2`, together with `sqrt(2)<=3/2`:

    J0>=2*pi/3, d_1>=pi/(4*sqrt(2))>=pi/6.

Combining (3)-(4) gives the explicit all-complex estimate

    |Z(-1+epsilon)| >= L(r)*pi^2*|epsilon|,
    L(r)=(4/9)*(2-(1-r)^(-2))*(1-2*r)/(1-r).          (5)

For r=1/8, `L=272/1029>1/4`. In particular

    |integral_beta Omega_a| >= (pi^2/4)*|a+1|
       for 0<|a+1|<=1/8.                             (6)

This is a produced analytic certificate from actual integrals, not a
user-supplied period bound. Z has a simple zero at the center and no
other zeros in this disk. Its derivative there is
`Z'(-1)=4*J0*d_1>0`. Since `2*gamma-beta` belongs to V and every nearby
component is algebraic, `integral_gamma Omega=Z/2` on the entire disk.

For real epsilon in this punctured interval, A and C are real positive;
the integrands show `sign(C-A)=sign(epsilon)`. Therefore Z is real and
has precisely the sign of epsilon. No numerical elliptic-integral value
or truncation assumption is needed for any of these conclusions.

There is also an effective refinement of the actual Hodge coefficient.
Put `h=Im(conjugate(A)*B)>0`. The Riemann bilinear pairing on E gives
`integral_E omega wedge bar(omega)=-2*i*h`; the product wedge order and
degree-two Kummer quotient then give

    D=(Omega,bar(Omega))=2*h^2.

The same integrals show `|A|,|B|<=2*pi/sqrt(1-r)`, whence
`D<=32*pi^4/(1-r)^2`. In the Theory324 normalization this yields

    c(a)=1+|Z|^2/(2*D)
        >=1+[L(r)^2*(1-r)^2/64]*|epsilon|^2
        >=1+(49/65536)*|epsilon|^2   on r=1/8.        (6a)

The last weaker rational bound uses (6). This sharpens the supplied
residue coefficient using actual global-form normalization; it still
does not estimate the unrelated regular extension term.

## 5. The exactness wall, with all phase qualifications

Every class of V is represented by a nearby complex curve, so the
holomorphic two-form has zero period on V. The sole remaining period is
`integral_gamma Omega=Z/2`. De Rham theory on the compact domain with
boundary therefore gives the equivalence

    Re(lambda*Omega_a) is exact on W_a
            iff Re(lambda*Z(a))=0                    (7)

for any nonzero complex scalar lambda at that parameter. These forms are
symplectic; exactness is the missing Liouville prerequisite, not a claim
about nondegeneracy. For the given normalization lambda=1, exactness fails
on every real `0<|epsilon|<=1/8`. It fails at generic complex parameters
too. Thus the exact isolated-I2 models do not assemble, by mere smooth
transport, into an exact model on this full domain with the given form.

Precise limits of this obstruction:

- A fixed phase cannot make (7) hold on the whole complex disk: the
  nonconstant holomorphic function Z has open image.
- A nowhere-zero holomorphic rescaling on the whole disk cannot do so
  either; its product with Z has a simple zero and is nonconstant.
- On the punctured disk a continuous unit phase **can** make every real
  period zero: take `lambda=i*conjugate(Z)/|Z|`. This proves pointwise
  de Rham exactness, not convexity, Weinstein structure or an equivalence.
- No continuous nowhere-zero scalar choice accomplishing (7) extends
  over the whole disk including zero. Its unit phase must equal one of
  `+/-i*conjugate(Z)/|Z|` on the connected punctured disk. It has winding
  -1 because Z has a simple zero, whereas a map extending to the disk
  has boundary winding zero. A phase along a single real ray or interval
  is not obstructed by this argument.
- Changing the symplectic form by more than scalar phase/rescaling,
  introducing other domain/stop data, or constructing a different
  symplectic deformation is not excluded. The smooth domain bundle,
  homology transport and boundary monodromy already exist.

This is a new, scoped geometric obstruction. It is not an impossibility
theorem for all two-fibre Fukaya comparisons. Bulk coordinates must be
characters on the full H2=Z^4; the nearby component coordinates satisfy
one fibre relation and miss one free bulk coordinate. If a bulk character
is specified only on V, its extension requires a value on gamma. A value
on beta determines its square, not gamma itself. This index-two ambiguity
persists even after the real-period problem is addressed.

## 6. Deriving the actual period equation; why it does not bound the regulator

Put `omega=dx/sqrt(x(x-1)(x-a))`. Differentiation with respect to a gives
`partial_a omega=omega/(2(x-a))` and
`partial_a^2 omega=3*omega/(4(x-a)^2)`. Direct differentiation in x proves

    [a(1-a)*partial_a^2+(1-2a)*partial_a-1/4] omega
       = d_x [x(x-1)/(2(x-a)*sqrt(x(x-1)(x-a)))].       (8)

The common rational coefficient is
`[-x^2+2(1-a)x+a]/[4(x-a)^2]`. Thus all closed elliptic periods A,B
satisfy the displayed second-order homogeneous equation. Taking its
symmetric square gives, for Z and every product period,

    a^2(1-a)^2 Z''' +3*a(1-a)(1-2a) Z''
       +(1-7a+7a^2) Z' +(a-1/2) Z = 0.               (9)

For example the Wronskian satisfies
`W'=-(1-2a)/(a(1-a))*W`, and (1) gives `Z'(-1)=-2i*W(-1)`.
The explicit positive derivative above independently verifies that this
Wronskian is nonzero. This is an actual derived equation, not a guessed
Picard-Fuchs label. Its coefficients are regular at a=-1.

For a membrane integral the same differentiation has boundary and
moving-chain terms. Equations (8)-(9) do not set those terms to zero.
Computing their inhomogeneous forcing and fixing branch/period-normalized
initial data are necessary before a rigorous remainder enclosure follows.
Even if the forcing were supplied, adding any homogeneous period solution
preserves it; a third-order scalar equation still needs three compatible
initial values. The real projected regulator additionally requires the
complete quotient-compatible lift, not merely a holomorphic membrane
test. No normal-function forcing or those initial data are supplied here.

The inherited actual cycle has

    b_m(a)=m*c(a)*log|epsilon|/pi+r_m(a),
    c(a)=1+|beta.Omega|^2/(2*Omega.barOmega)>=1,
    r_m=m*r_1.

Equations (5)-(6) do not bound r_1: their left side is a closed-cycle
period, not the regular extension data. Multiplicity cancels exactly:
`b_m=m*b_1`, so all nonzero multiples have the same scalar zero locus.

There is a sharp falsifying family for attempts to infer a uniform numeric
regulator radius from residue, admissibility and homogeneous periods
alone. In the constant Tate variation, the admissible normal functions

    nu_K(epsilon)=log(epsilon)/(2*pi*i)+constant_K

have the same nonzero residue and the same trivial underlying period
equation; choose the imaginary constant so their real projected scalars
are `log|epsilon|/pi+K`. For any prescribed `0<r0<1`, choosing
`K=-log(r0)/pi` makes the scalar vanish at r0. The constants remain
holomorphic at zero and preserve admissibility. Thus no positive
nonvanishing radius uniform over such extension data is determined by
those inputs. This is not a counterexample to the fixed geometric cycle.

More directly, on the actual underlying variation a flat complex section
defines a horizontal, nonsingular normal-function translation. Adding a
constant multiple of the flat beta section preserves the singular
residue and admissibility; choose its imaginary coefficient to shift the
real projection by `K*c(a)`. At any specified nonzero parameter this can
cancel the scalar of a given extension. Such translated extensions need
not be regulators of the given algebraic cycle. They demonstrate exactly
which data the cycle normalization must supply. A closed membrane change
by an integral period is a different, discrete quotient ambiguity, not
license for an arbitrary continuous translation of the fixed cycle.

The remaining effective-regulator obligation is therefore narrowed to
**the actual cycle's regular horizontal extension data**: produce either
its inhomogeneous Gauss-Manin equation with normalized initial data and
certified analytic continuation/error control, or directly bound its
quotient-compatible regulated integrals. Neither an entered remainder
constant, the new disk (6), nor the period ODE certifies it. The source
qualitative nonvanishing survives; no numeric M or regulator radius, and
no assertion at a=3, is added. The nearby-NF versus full-NS/non-CM guards
from Theory324 remain in force.

## 7. Executable and authority boundary

`apoly/theory325_hodge.py` provides strict literal `fixture(mode)`,
`analysis(spec)`, `receive_packet(spec)` and `evidence()` interfaces for
`geometry`, `period`, and `regulator`. The exact rational service checks
the domain inequalities, component-map relation and saturation witness,
index-two quotient, transvection trace identity, rational lower-bound
constant, binomial majorants and the rational differential identity.
It does not numerically evaluate an elliptic period or a normal function.
The all-parameter analytic arguments are the convergent integral bounds
above, not an inference from finite samples. No cache or large artifact
is used. Unknown/injected certificate fields, wrong orientation, quotient,
family, coefficient, cut data and booleans as integers reject.

The smooth K3 family and local-plumbing/deep Floer results retain their
source scopes. The integral identification, bounds, local lattice,
monodromy constraint, exactness/phase obstruction and ODE derivations are
receiver-local arguments with finite exact companions. No kernel-checked
geometric or analytic proof is claimed. No standing Hodge/Kahler hard
gate is discharged, no native old-octic arrow is supplied, and no
categorical equivalence follows from the topology or monodromy.
