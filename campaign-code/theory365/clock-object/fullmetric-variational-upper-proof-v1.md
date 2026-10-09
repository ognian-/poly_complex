# Two full-metric variational ceilings for the actual entropy rate

Advisory receiver-local proof after the frozen full-metric question and saved
fresh spectral source query. Returned flat/finite source spectral-gap claims
do not provide the actual receiver metric, eigenpair or constant convention.
The following argument reconstructs the precise bound locally. Root alone
adjudicates; no optimal constant is identified.

Retain the actual angular coordinates theta in R^3/Z^3, all three branches,
r=epsilon^3 with0<3r<1,

    h=1+r sum_j exp(6pi i theta_j),
    c_j=r exp(6pi i theta_j)/h,
    H=I+Re(c)Re(c)^T+Im(c)Im(c)^T,
    g=(2pi)^2 H,  mu=sqrt(det H),  dm=mu dtheta/Z.

The real-positive branch fixes log h; h does not vanish. The same full
metric appears in the actual crossed algebra and in its smooth Dirichlet
form. All coefficients H,H^-1 and mu are1/3-periodic in each theta_j.
Let C=sqrt(3)r/(1-3r). The rank-two determinant identity gives the improved
explicit volume operand

    1<=mu<=D:=1+C^2/2,

since `det H=1+|Re c|^2+|Im c|^2+|Re c wedge Im c|^2`
and `|Re c wedge Im c|^2<=|c|^4/4<=C^4/4`. Also H^-1<=I.
These are statements about the actual nonconstant metric, not a flat
replacement or an eigenvalue calculation.

## A general smooth linearization ceiling

On the actual normalized crossed trace tau let
`A=L_geo+q L_deck`, q>0, and `L=Psi(A)` for the SAME original Psi.
For any nonzero smooth real base-algebra coefficient f with E f=0,
the densities rho_delta=1+delta f are bounded faithful for
`|delta| ||f||_infinity<1`, with E rho_delta=1. Taylor expansion of the
smooth logarithm on this interval gives

    D_E(rho_delta)=(delta^2/2)tau(f^2)+O(delta^3),
    I_L(rho_delta)=delta^2 tau(f Psi(A)f)+O(delta^3).

Smoothness puts f in Dom A and Dom Psi(A); the finite trace production
formula is used ONLY on this domain. Therefore any relative/complete rate
c satisfying I>=cD, or the corresponding all-normal-state decay bound,
must satisfy

    c<=2 tau(f Psi(A)f)/tau(f^2).

The spectral measure of A at normalized f is a probability with finite
first spectral moment (a smooth f has finite energy). For each x>0,
`log(1+3a/(4x^2))` is concave in a>=0. Integrating this scalar concavity
and applying Jensen to that spectral probability yields

    tau(f Psi(A)f)/tau(f^2)
                            <=Psi(tau(fAf)/tau(f^2)).

This spectral first moment is not a first moment of the clock law; the
clock's infinite mean remains intact. Jensen goes in this direction, so
an ordinary A-Rayleigh UPPER bound supplies an entropy-rate ceiling.

## The first angular harmonic keeps the exact deck contribution

Choose f_1(theta)=cos(2pi theta_1), identical on every branch. Averaging
over theta_1 shifts by1/3 proves mean_dm f_1=0 and norm_dm^2 f_1=1/2,
because mu is1/3-periodic and both frequencies1 and2 average to zero.
The actual angular C3 deck generator satisfies

    L_deck f_1=3 f_1.

The generator marking is part of the receiver. The literal inherited native
action in `campaign-code/theory361/root-crossed-carrier-proof.md:12–21` is
`theta_i->theta_i+g_i/3`, `k->k+g4`, in the independent AFFINE rotations
of z1,z2,z3,z4 on `1+sum zi^3=0`. The fourth generator moves only the
retained cube-root branch k. The complex harmonic has character
`omega^(plus-or-minus g1)` (the sign depends on pullback convention),
trivial in all other coordinates. This same marking and cost3q are explicit
in `campaign-code/theory362/rdic-smooth/root-chiral-proof.md:27–39`.
The other three deck coordinates therefore leave f_1 fixed. The full geometric form is

    energy_geo(f_1)=integral (H^-1)11 sin^2(2pi theta_1) dm.

Periodicity gives the EXACT identity
`integral (H^-1)11 sin^2(2pi theta_1)dm
   =(1/2)integral (H^-1)11 dm<=1/2`.
Thus its joint Rayleigh quotient is at most1+3q and

    c_opt<=2 Psi(1+3q).

No claim that f_1 is a geometric eigenfunction is made.

For a DIFFERENT walk marked by projective coordinates `(r0,r1,r2,r3,0)`,
with affine coordinates zi=Zi/Z0, the action is
`g=(r1-r0,r2-r0,r3-r0,-r0)`. The same harmonic then has character
`omega^(r1-r0)` and is nontrivial in two projective generators, with cost6q.
For that explicitly changed generator the corresponding first ceiling is
`2Psi(1+6q)`. The underlying finite deck group is isomorphic, but summing
the four elementary walks in a different basis changes A and hence the
clocked joint channel. The original affine-basis port rejects this cast;
the branch-invariant second ceiling below remains valid for both markings.

## An invariant harmonic supplies a ceiling independent of q

Put b(theta)=cos(6pi theta_1) and f_3=b-integral b dm. This is smooth,
nonzero, deck invariant on all branches, and E f_3=0. Let m=integral b dm.
In unnormalized coordinates,

    norm_dm^2(f_3)=(1/Z)integral mu(b-m)^2 dtheta
                   >=(1/Z) min_a integral(b-a)^2 dtheta=1/(2Z),
    energy_geo(f_3)
        =(9/Z)integral mu (H^-1)11 sin^2(6pi theta_1)dtheta
        <=9D/(2Z).

The same normalization cancels. L_deck f_3=0, so its joint Rayleigh
quotient is at most9D, for every q>0. Consequently

    c_opt<=2 Psi(9D),
    c_opt<=2 min(Psi(1+3q),Psi(9D)).

The second bound remains bounded as q grows, while a purely deck ceiling
can grow with q. This is a new full-metric restriction on the optimal-rate
question, compatible with the inherited explicit positive lower constant
and any stronger already proved branch ceiling. Neither bound is advertised
as sharp. At q=0, the existing branch-fixed obstruction remains stronger
and gives the actual rate zero; the ceiling alone never asserts positivity.

## Exact local functional port and remaining maps

At rational r and exact rational points of the unit circle, c,H,H^-1 and
det H are exact rational data. The local constructor in this directory
checks the literal full metric against an independent expected goal. It
retains the angle-phase address, all full cross terms and the graph-law
origin; it does not equate a local metric point with a heat kernel.

For rational r,q the variational operand D and the two original-clock
arguments1+3q,9D are rational and can be checked independently. Evaluating
Psi itself needs the existing original-clock quadrature or another certified
analytic evaluator; this rational receipt is not an optimal-rate theorem,
an actual eigenpair, a global cubical address map or an entropy callback.

The full addressed cell/heat/spectral/native entropy interface, exact
eigenpair enclosures, nonnormal states and global original-poly or standing
benchmark maps remain pending. The new smooth trial functions are actual
receiver producers for sharper variational/certified-integration work.
