# Theory328 — an ambient Abel-strip membrane and an anchored native relative action

Baseline `be948d40a09af157bb23d0d8cbea1f9b420e8962`; conditioning began only
after the combined blind freeze `theory328-blind-halo.json`, SHA256
`e2854bf7ba2a86b97a114e4ecaf14ecf1f68e01f0b809e09e232304d56d4d000`.
This is advisory receiver-local mathematics. Root adjudication is the sole
publication boundary; `automatic_promotions=0`. The mirror was read in place
without modification. Source hypotheses, computations and written geometric
arguments retain separate authorities.

## 1. The actual fixed cut has a product-elliptic lift

Work on the simply connected half-sector

`U={a:0<|a+1|<1/8, Im(a)>0}`.

Retain exactly the fixed paired functions, negative-axis branch, attachment
orientations and smooth Kummer resolution of Theory327. On the D arc use

`x(s)=(a s²+1)/(s²+a)`,
`z(s)=-i s(a²-1)/(s²+a)`, `y(s)=(x(s)-1)z(s)`, `-1<=s<=1`.

In the actual product model put `x1=x(s)`, `x2=1/x(s)` and
`F_a(x)=x(x-1)(x-a)`. Direct substitution gives

`z²=(x-a)(a x-1)`, `y²=x² F_a(x) F_a(1/x)`.

The real s interval has no denominator or x-zero on U: either would force
a to be real. In the open interval F_a(x(s)) is nonzero. Indeed x=0 forces
a=-1/s², x=1 forces s²=1 since a!=1, and x=a forces a²=1. Choose its square
root w1 continuously from s=0, analytically in a on a local simply connected
subsector, and extend evenly in s. Define **from the actual product relation**

`w2(s)=y(s)/(x(s)w1(s))`.

Then `w1²=F_a(x1)`, `w2²=F_a(x2)`, and `x1 w1 w2=y`. The first elliptic
path is even under s->-s and the second has x2 even, w2 odd. At s=0,
x2=a; its w2 zero is simple in s, so dx2/w2 has a removable zero-over-zero,
not a singular entered forcing. At the endpoints x1=x2=1 and both w's
vanish. The substitution s=-cos(theta), 0<=theta<=pi, makes their endpoint
square-root behavior smooth. Thus the path

`c_a(s)=((x1(s),w1(s)),(x2(s),w2(s))) in E_a x E_a`

is an actual closed product-elliptic path based at the two-torsion point
`P=((1,0),(1,0))`. Its quotient on the regular part is exactly the original
D cut, not an arbitrary loop with the same winding. Its two endpoint
directions become the two marked Eold attachments; the inherited Eold cut
closes them on the resolution.

Use the Abel covering of each E_a with the **unnormalized actual** holomorphic
form eta=dx/w. Translate the origin to (1,0) and write

`u_j(s)=integral_-1^s dx_j/w_j`, `Lambda_a={integral_closed eta}`.

The odd first derivative implies `u1(-1)=u1(1)=0`. The second path closes,
so `u2(-1)=0`, `u2(1)=lambda2(a) in Lambda_a`. Lambda2 is an actual closed
elliptic path period defined by this lift, not a freely supplied number or
a claimed numerical value. Its lattice marking is constant on a local
subsector. No global single-valued marking around a=-1 is asserted.

In fact lambda2 is nonzero. As s² runs from0 to1, the map
`x2=(s²+a)/(a s²+1)` traces an injective Möbius arc from a to1 avoiding
the other branch points0,infinity. Its two-sheet elliptic lift is the
simple closed second path above. Its complement is connected: after cutting
the sphere along this arc, the remaining two branch points still connect
the two covering sheets. The loop is therefore nonseparating and represents
a primitive nonzero class in H1(E_a,Z). The elliptic period embedding
`H1(E_a,Z)->Lambda_a subset C` is injective, proving lambda2!=0 without
assigning it a numerical period value.

## 2. A concrete ambient membrane recipe, with resolution caps

The product Abel coordinates give a global strip, rather than a contraction
inside the obstructed W_a. With c(s)=(s+1)/2 define on the universal cover

`H(r,s)=(1-r)(u1(s),u2(s))+r(0,c(s)lambda2)`, `0<=r<=1`.

The two end edges s=±1 are fixed points of the torus after lattice quotient.
Consequently its boundary is the actual c_a path minus the closed comparison
loop `l_a(s)=(P1,P2+c(s)lambda2)` if the rectangle has orientation ds wedge dr.
This is a legitimate torus strip precisely because the lifted endpoints and
lambda2 are retained. Scalar contraction of a torus **without** these lattice
endpoint data is ill-defined: replacing u by u+lambda changes r u by r lambda,
which is not generally a lattice element. That tempting producer is rejected,
not repaired by an entered regular scalar.

The comparison loop is contained in the actual rational Kummer branch curve
`R_a=({(1,0)} x E_a)/±1`. Its strict transform is P1. In fact it has a
particularly explicit cap: in t=(s+1)/2 coordinates its quotient satisfies
`l(1-t)=l(t)`, since P is two-torsion and lambda2 is a lattice period. Put
`b(t)=min(t,1-t)` and contract by
`(r,t) -> quotient(P1,P2+r b(t)lambda2)`. This is the literal backtracking
loop cap, continuous in the strict transform of R_a; its torsion passages
have the fixed tangent direction [0:1]. No sphere point-selection is needed
for this cap. For the other exceptional loops below, use a Möbius chart
omitting a point outside their analytic image and cone in that affine chart.
That omitted point is a declared geometric choice, not an effective
rational-point search claim.

For completeness, the quotient strip must also be treated at the sixteen
Kummer points. The following is the precise native chain construction, not
a claim that the service printed a triangulation. First collapse the constant
end edges s=±1 to their marked boundary vertices. Perturb the strip's interior
by a homotopy relative to its actual boundary to avoid the finite torsion set
(real codimension4 exceeds the real strip dimension2). Since the product
holomorphic two-form is closed, this homotopy preserves the strip integral.
The fixed analytic boundary hits are finite after these collapses: the cut
has only its marked torsion endpoints, and lambda2!=0 makes the comparison
edge nonconstant with isolated torsion hits. Excise small half-disks at those
hits and lift the remaining compact
surface through the resolution, which is an isomorphism off the exceptional
curves. Its new link paths may be closed by radial collars in the local
resolution neighborhood, the disk bundle of O_P1(-2). Contract fibre radii
onto its zero-section; any resulting loop in that P1 caps by the same affine
sphere recipe. At P, include the **prescribed** Eold function-cut arc. The
difference between it and the strip-induced exceptional path is a loop on
Eold, so an exceptional sphere cap adjusts the boundary exactly. This proves
that the finite chain has boundary the original `gamma_a=gamma_D+gamma_Eold`,
not a merely homologous unmarked boundary. All maps, strip coordinates and
cap recipes are native to the actual product quotient/resolution.

Equivalently this constructs an explicit relative chain class from the strip
in `(S_a, union(exceptional curves) union R_a)` and then applies the specified
rational-curve caps. Changing those caps changes an ambient closed two-cycle;
the integral-period ambiguity is retained. The code checks the product lift,
parity, exceptional-scope and normalization guards; it does not construct
the real-analytic subdivision, choose cap coordinates or evaluate elliptic
quadratures. These are geometric construction versus executable-output
authorities, not missing inputs concealed inside a scalar fixture.

This construction supplies the geometric **ambient** membrane input absent
from the fixed-W_a attempt. It does not contradict winding one in H1(W_a):
the rational comparison branch curve and the ruled strip leave that domain.
For literal multiplicity m use m times this chain; its fixed-cut orientation
and signed integral multiplicity are not replaced by positivity.

## 3. A native iterated-elliptic raw holomorphic integral, not regular data

Under the quotient map, `Omega_a=dx wedge dt/y` pulls back to
`eta1 wedge eta2=du1 wedge du2`. A primitive on the universal-cover strip is
`alpha=u1 du2`. Its integral on the comparison loop is zero because u1=0;
the two end edges are constant. Stokes, with the boundary orientation above,
therefore gives the raw holomorphic membrane representative

`I(a)=integral_-1^1 u1(s,a) (dx2(s,a)/w2(s,a))`.

One can check the same sign directly: integrating du1 wedge du2 on H with
the opposite dr wedge ds orientation gives
`(1/2)integral(u2 du1-u1 du2-lambda2 d(c u1))=-integral u1 du2`,
since u1 vanishes at both ends. Rational and exceptional caps annihilate the
holomorphic two-form. In the excision formulation their shrinking collars
have integrals tending to zero: the lifted form is smooth, the analytic
strip has locally integrable square-root parametrizations, and conical
collar areas shrink to zero. The limiting membrane current represents the
constructed integral chain class. This justifies I(a) modulo the actual K3
period lattice without assigning a zero integral to an arbitrary finite
neighborhood cap.

The branch-fixed KLM n=1 formula then gives `AJ(xi_(a,m))(Omega_a)=-m I(a)`
in its **raw homological Tate convention**, modulo periods. Both curve-log
holomorphic tests still vanish by dimension. This is a geometric iterated
elliptic integral of the actual path, not a free analytic germ. It is not an
effective quadrature, a full real regulator evaluation, or fixed-parameter
nonvanishing in the required quotient.

On a compact local subsector, the actual smooth reparametrized paths and
fixed branches allow differentiation under these integrals. Thus actual
moving-boundary data now exist; however no globally patched de Rham eta with
`L(D_a)Omega=d eta` is constructed here. No forcing coefficient, uniform bound
through the center, numeric rho/M, or regularized same-family jet is produced.
Matching this raw representative to Asakura's F2-adjusted lift still requires
the prescribed sign/Tate identification, an integral-period gauge, and the
subtraction of `m Z log(a+1)/(2*pi*i)` in that convention. The source's km12
permits an F2 adjustment but does not numerically provide it. Do not infer
these data from the closed homogeneous matching period or from I(a)'s name.

## 4. Transfer the all-arity action to the actual native Čech cone

Here the native source is the full infinite Laurent Čech relative cone C of
`(P1_Q,{0,infinity})` from Theory324/325, with its actual ordered AW/right-cone
product. It retains the point restrictions, diagonal contractible pair,
Hodge F, inherited complex W and the actual compact-support sheaf kernel
`K=Omega(log A)(-A)`. It is not a finite DGA newly labelled a sheaf.

Use the necessary inherited all-arity coalgebra SDR from Theory325:

`Pbar_q=p_T sum_k>=0(-b2 h_T)^k`, `Ibar=i^tensor`,
`Jbar_q=Ibar Pbar_q`, `b_C Ibar=Ibar b_B`,
`Pbar_q b_C=b_B Pbar_q`, `Pbar_q Ibar=id`.

Every series is finite on a finite input word, and Laurent exponents are
never window-truncated. Theory327's fixed-gauge degree-one suffix operator R
on B satisfies `b_B R+R b_B=0`, `R²=0`, and
`Delta R=(id tensor R)Delta` with its Koszul sign. Define the new native
all-arity operator

`Rhat_q=Ibar R Pbar_q : T^c(sC)->T^c(sC)`.

This is explicit on every actual Laurent word, not a cohomology-only
existence statement. The composition identities prove in all arities

`b_C Rhat_q+Rhat_q b_C=0`, `Rhat_q²=0`,
`Pbar_q Rhat_q=R Pbar_q`, `Rhat_q Ibar=Ibar R`,
`Delta Rhat_q=(Jbar_q tensor Rhat_q)Delta`.

For the square, insert `Pbar Ibar=id`; for the chain identity use the two
chain comparisons; for the coproduct use that Ibar/Pbar are coalgebra maps.
Each is a complete algebraic proof, not an inference from finite tests.
On the finite comparison image, tensorwise Tate scaling commutes with R:
both the degree-one generator v and the supplied log input ell receive
`tau^-1`, where `tau=2*pi*i`. Every nonzero core trades one ell input for
one v output, so the two scalings agree. Combining
that finite comparison with Pbar/Rhat retains the period-normalized finite
receiver; it does not construct a Tate-scaled full singular-cochain map.
There is no rational substitution for tau=2*pi*i. Hodge-F compatibility is
inherited; the old W-preserving obstruction is not erased or relabelled DecW.

The last displayed formula is **anchored**. It is not the stronger
`Delta Rhat=(id tensor Rhat)Delta`. For example, on the actual word
`sf0[1] tensor sc0`, the native left prefix has `Jbar(sf0[1])=0`, but
Rhat(sc0)=-s b[-1] is nonzero. Replacing the anchor by identity gives the
nonzero tensor `sf0[1] tensor s b[-1]` (with the displayed Koszul sign), while
the actual coproduct is zero. This is a precise obstruction to the attempted
identity-prefix promotion of this producer, not a bounded failure to find
some other enhancement. The construction is an honest native **J-relative
bar action/comparison**; eliminating the anchor requires a new coherent
acyclic correction.

## 5. Native wedge matching and an actual singular-comparison obstruction

On compact-support K, let r_K be the suspended **actual wedge** action by
dlog z: `r_K(sa)=(-1)^|a|s(a wedge dlog z)`. Its native Laurent formula is
the one from Theory325; it is not an ordinary relative class substituted for
the log input. P_q intertwines its unary action with the finite action. Let
`h=-sH_q` be the inherited suspended native contraction. Then on K

`r_K-Rhat_(q,1)=(id-IP)r_K=b1(h r_K)-(h r_K)b1`.

The equality follows from `b1 h+h b1=id-IP` and `b1 r_K+r_K b1=0`.
It gives a literal native compact-support **unary homotopy** between the
transported action and actual wedge, including arbitrary Laurent exponents.
It does not identify Rhat's anchored higher stages with a freely asserted
full module-algebra structure on K. Gauge q is retained; native C, K and B
have different boundaries and products even when their cohomology agrees.

For the missing singular Betti multiplicative producer, attempt the actual
smooth de Rham integration map into ordered singular cochains. On the standard
oriented interval take f(t)=t and omega=dt. Integration of f wedge omega is
1/2. Its strict AW product after integration evaluates f at the initial
vertex and integrates omega, hence gives 0. Reversing the vertex convention
gives 1, still not 1/2. Consequently ordinary integration is not a strict DGA
map. This is an exact falsifier to a concrete candidate, not an objection to
de Rham's chain quasi-isomorphism, to an A-infinity integration map with
iterated-integral corrections, or to an E-infinity comparison. Native sheaf
Rhat and finite Tate maps do **not** supply those missing singular corrections.

There is a second concrete strict-producer obstruction. A multiplicative map
from B into smooth compact-support forms on connected C* sends e to an
idempotent compact-support smooth function. Such a function is identically0
(its only pointwise values are0,1 and it is continuous). Since c0 e=c0 and
ci e=ci, both degree-one images vanish. Hence it cannot be a quasi-isomorphism.
This explains why a noncommutative AW/cone enhancement or higher maps are
mathematically necessary, not optional terminology. No universal prohibition
on native comparison follows.

## 6. Sources, checks, authority and remaining inputs

After the blind freeze, Asakura `1402.0074v2` main.tex, km12--km14 and
e-km1--e-km4 (lines570--780), and KLM `math/0409116v1` AJKLM.tex, n=1 example
and current/map-of-complexes conventions (lines790--850,1040--1156), were read
in the read-only mirror. Exact SHA256 pins and mismatch conditions are in
`theory328-hodge-source-review.json`. KLM's regulator theorem and Asakura's
admissibility remain source-scoped. The Abel lift, strip/cap recipe, integral
reduction, native anchored transfer and strict-producer falsifiers above are
new local derivations. No new official source-version audit is claimed.

`apoly/theory328_hodge.py` exposes `fixture(mode='membrane'|'relative')`,
`receive_packet(dict)` and `certificate()`. Seven focused tests pass via
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory328_hodge.py -v`.
They check seven exact Gaussian-rational lift samples at a=-1+i/16, parity,
product equality, all584 native words through arity3,64 crossed arity4 words,
changed rational gauges, native large Laurent exponents, both intertwining
identities, the anchored coproduct and its hostile identity-prefix replacement,
the unary wedge homotopy, period/authority/schema guards and non-aliasing.
These are bounded companions to the full proofs, not geometric cap evaluation
or formal verification of the analytic construction.

New output: a geometric ambient fixed-cut membrane recipe and its actual raw
iterated-elliptic holomorphic functional; a full-native-Cech anchored all-arity
comparison with explicit native unary wedge homotopy; exact obstructions to
naive torus contraction, identity-prefix promotion, strict singular integration
and strict compact-support multiplicativity. Remaining: executable cap/chain
coordinates, actual regularized regulator normalization and effective bounds,
global Gauss–Manin primitive, identity-prefix correction, full singular-Betti
multiplicative/higher comparison, and the same-carrier categorical arrow and
nonlinear moment relation. All seven assigned broad benchmark gates remain
open. No atlas/grammar/search/manifest edit or commit is performed by this lane.
