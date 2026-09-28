# Theory314 — full bounded nonminimal Hom moduli, with logarithmic coordinates

Baseline: Theory313, `1e1f4b9be4e50ef5af3a9d0f988155d41af599a4`.
The Theory314 blind packet was frozen before this construction. This is a
native continuation of `theory313-hom.md`, not a replacement by a small f2
slice. `automatic_promotions=0`. Mathematical claims below are proved over Q;
the executable exports arities at most five. It does not construct a filtered
mixed-Hodge realization, an integral contraction, or varying-f1 moduli.

## 1. Actual carrier and all parameters

Retain exactly the two augmented 14-dimensional DGAs S,T of Theory313:
H plus u,v, du=v, ub=v, and additionally aa=v in T. The reduced shifted
complex has dimension13, cohomology dimension11, and degrees

    V: (0^4,1^5,2^3,3^1),    HV: (0^3,1^4,2^3,3^1).

Use |sx|=|x|-1, D=-d, b2(sx,sy)=(-1)^|x|s(xy), f1=id. The source and target
both have an active differential. Normalized higher maps vanish on units.
All statements concern the reduced bar construction and extend strictly
unital by the ordinary unit cancellations. Neither DGA is graded commutative.

Write delta for the Hom differential and (P,I,H) for the complete Hom
contraction proved in Theory313. For any closed degree-one residual R,

    R=IPR+delta HR;
    delta f=R iff PR=0;
    every f=HR+I theta+delta lambda.                         (1)

Theta ranges over EVERY homogeneous degree-zero cohomology map, and lambda
over EVERY homogeneous degree-minus-one native map. Lambda is redundant.
The complete parameter counts, before imposing lower equations, are:

| arity | raw degree-zero maps | all theta coordinates | all lambda coordinates |
|---|---:|---:|---:|
| 2 | 449 | 255 | 538 |
| 3 | 3321 | 1495 | 5232 |
| 4 | 22064 | 7707 | 42417 |
| 5 | 136096 | 36459 | 306900 |

These are NOT dimensions of a solution variety or independent exact-gauge
coordinates. They are the coefficient counts of the full graded Hom spaces.
The counts follow by multiplying the degree-count polynomial n times and
matching the output degree; no basis coordinate is selected by support.

## 2. Complete equations through five

For a degree-zero m-ary g put

    L(g)=g B2S-b2T(1 tensor g+g tensor 1),
    Q(g,h)=b2T(g tensor h).

B2S inserts the source b2 in every position with sign
(-1)^(sum of preceding shifted degrees). Every component f has degree zero,
so there is no additional tensor sign between f-blocks. The arity equations
are precisely

    delta f2 = R2 = b2S-b2T,
    delta f3 = R3 = L(f2),
    delta f4 = R4 = L(f3)-Q(f2,f2),
    delta f5 = R5 = L(f4)-Q(f2,f3)-Q(f3,f2).                (2)

This is obtained by expanding B_T F=F B_S for the coalgebra map F. It
includes every partition into target blocks, not just left-associated ones.
Once the earlier equations hold, the arity-n defect identity obtained from
B_S^2=B_T^2=0 gives delta Rn=0. The executable independently checks this
closedness and rejects an unclosed input rather than projecting it away.

Insert (1) successively into (2). The equations PR3=PR4=PR5=0 define the
entire bounded algebraic locus, with all theta2,theta3,theta4 and all exact
gauges retained. The first equation is affine linear; the latter equations
are polynomial, including the displayed quadratic interactions. The final
f5 can have all theta5 and lambda5 independently once R5 is solvable.

Completeness is induction, not a claim inferred from tests. Any actual
solution has z_n=f_n-HRn closed. Then theta_n=Pz_n and lambda_n=Hz_n recover
it by (1). Conversely every displayed parameter family satisfying the
preceding projection equations solves (2). `parameters_of` implements this
recovery on any checked solution; `continue_family` accepts all coordinates.
A failed stage retains its actual residual and stops, without inventing
higher solutions.

The new sparse implementation of H is not a smaller contraction. Here
e kills u,v and k(v)=-u. In the transpose of the tensor homotopy, a displayed
input u is replaced by v only when every earlier input is a cohomology
letter. Its sign is -(-1)^(q+prefix degree). The output-homotopy part sends
an output v to -u. These are exactly both terms of Theory313 formula (4).

## 3. Actual positive repairs and an all-arity basepoint

There is an explicit identity-linear A-infinity isomorphism F0:S→T:

    (F0)_n(a,a,b,...,b)=(-1)^(n-1)u, n>=2,

and every other reduced higher coordinate is zero. In particular

    f4(a,a,b,b)=-u,       f5(a,a,b,b,b)=u.                (3)

This is a formula at all finite arities, proved directly as follows.
No source positive binary product has value a or b, so every source binary
insertion into a supported higher component vanishes. Two higher outputs
are multiples of u, and u*u=0, so all quadratic target terms vanish. A
higher output u can multiply a positive input only on its right by b,
where b2T(u,b)=-v. Thus for n>=3 the entire residual is
(-1)^(n-2)v on (a,a,b,...,b). Since D(u)=-v, (3) has exactly that
differential. The n=2 equation is the inherited aa=v discrepancy.

The f1 component is the identity, so F0 is invertible on each conilpotent
finite bar truncation. There is no analytic convergence claim. In fact its
inverse Taylor components are id and -(F0)_n: inserting a higher output u
into the input support of another higher component always gives zero.

## 4. A full moduli theorem: polynomial torsor over a linear kernel

Fix bar words of lengths at most N, 2<=N<=5. Let B=B_S and let Z be any
degree-zero coderivation whose unary component is zero. It strictly lowers
word length; hence its exponential is a finite polynomial. Then

    F=F0 exp(Z)                                                (4)

is an identity-linear comparison through N exactly when [B,Z]=0 through N.
Written in its unrestricted Taylor coordinates, this is the LINEAR system

    delta Z2=0,
    delta Zn=L_S(Z(n-1)), n=3,...,N,                           (5)

where L_S uses b2S on both sides. There are no omitted parameter coordinates
in Z. These equations may be solved with (1), now with linear residuals;
the service does not claim to have enumerated an independent basis of their
large joint kernel.

Proof of the complete correspondence: if F is any solution, G=F0^-1 F is
an identity-linear coalgebra automorphism commuting with B. Put U=G-id;
U strictly lowers length, and

    log G=sum_{j=1}^{N-1}(-1)^(j+1) U^j/j.

This logarithm is a coderivation. One elementary finite proof avoids
assuming it: exp(t log G) is polynomial in t, equals the coalgebra map G^m
for every nonnegative integer t=m, and therefore its coalgebra identity is
a polynomial identity over Q. Differentiate at t=0 to obtain the
coderivation identity. Conversely exponentiating a coderivation preserves
the coproduct by its differential equation, or coefficientwise expansion.
Commutation with B is preserved by both finite polynomial expressions.
They are inverse polynomials, so (4) gives ALL solutions, with inverse
Z=log(F0^-1 F). Expanding the commutator gives (5).

Thus the native strict-client locus really has nonlinear equations in the
original f-coordinates, but is polynomially isomorphic to a linear kernel
in logarithmic coordinates. Calling it an intrinsically nonlinear
obstruction variety would be an overstatement. This simplification is a
discovery specific to this pair and its explicit basepoint—not a universal
strictification theorem for arbitrary source/target data.

## 5. Nonlinear lower-choice obstructions are not vacuous

The following is an exhibit INSIDE the full locus, not its domain. On H let
eta(at)=a, eta(bt)=t, and zero elsewhere. Eta is a degree-minus-one unary
map, extended by zero on u,v. Put

    C2=[B_S,eta]=b2S(eta tensor1+1 tensor eta)+eta b2S.

Tensor Koszul signs are retained. Eta commutes in the graded sense with
b1, so C2 has no unary part; [B_S,C2]=0 follows from B_S^2=0. Hence
F(s)=F0 exp(s C2) solves all the bounded equations for every rational s.

If theta2=s PC2 but theta3=0 and every lambda=0 in (1), the first failure
is at arity4 for nonzero s. One actual projected coordinate is

    PR4(a,t,b,t)|at = s^2.                                  (6)

Allowing the quadratic theta3 recovered from F(s) repairs it. Next recover
theta2,theta3 and all gauges from F(s), but force theta4=0. The equations
hold through four but fail at five; one coordinate is

    PR5(a,b,t,b,t)|at = -s^3/2.                              (7)

Restoring the cubic theta4 repairs this failure and supplies an actual f5.
These are exact finite-polynomial identities obtained from the displayed
exponential and basis tables, not extrapolation from numerical samples.
The rational evaluations in the tests separately stress the identities.

Exact lower gauges are active too. With lambda2(v,a)=a, the degree-zero
closed coderivation [B_S,lambda2] has Z2=delta lambda2 and
Z3=L_-1^S(lambda2). Its Z2 changes the noncycle input (u,a). Adding this
to C2 and using (4) gives a checked family with component supports
(22,82,307,1133) in arities2–5. All full sparse equations, exp/log inversion,
and SDR parameter recovery agree exactly. Erasing Q(f2,f2) leaves41 nonzero
arity-four coordinates, including projected ones. A separate exact lambda4
changes the actual R5 but not its projection, and its new primitive is
constructed rather than suppressed.

## 6. The already nonformal source remains obstructed

For Theory313's alternative source, b3 is the inherited transferred
Heisenberg operation. The two independent projected detectors ac and -bc
survive EVERY allowed f2 choice (Theory313 section5). Therefore there is
no f2,f3 pair with f1=id, and consequently no extension through arity4 or5.
The current service returns this first obstruction. It does not pretend to
evaluate a conditional tower on nonexistent lower solutions, set the source
b4,b5 to zero, or replace this source by the strict positive source.

## Verification and remaining debt

`tests/test_theory314_hom.py` checks the generalized insertion against every
449 binary degree-zero coordinate; the optimized contraction identity on all
449+3321 degree-zero maps in arities2/3 and selected higher odd/noncycle
coordinates; complete sparse arity4/5 equations; all-parameter recovery;
arbitrary nonclosed exp/log inputs; active exact gauges; the quadratic and
cubic controls; and wrong-degree/Boolean/float/unclosed guards.

General full-moduli authority comes from the proofs above, not a claim that
136096 raw fifth-component coordinates were each replayed. The separate
`theory314-transfer.md` concerns a commutative rational path/cone receiver.
It is not an MHS, C-infinity, or filtered promotion of S,T.

`env-lean/EnvLean/Theory314Hom.lean` kernel-checks the conditional complete
intertwiner/centralizer torsor, and closure of a centralizer under powers and
addition. All three compile with no sorry; the torsor uses only propext,
and the other two declare no axioms. These kernels do not formalize the
bar-log coderivation theorem, tensor signs, native tables, or source transfer.

Strongest successor: vary f1 or choose source/target with no known basepoint,
then determine which obstruction-locus features survive changes of all lower
choices. A relative contraction preserving an actual external boundary is
still a separately required input. No broad benchmark gate is discharged.
