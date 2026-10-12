# Root reconstruction of three review discoveries

These derivations check new mathematical claims produced during independent
review. Their authoritative record and residual bindings are selected separately.
They do not change the already frozen primary packets.

## Actual CM11 curves detect the missing divisor directions

Use the retained actual Jacobian over F243, with endomorphisms zeta and pi,
pi zeta = zeta^3 pi, and Rosati involution zeta†=zeta^-1, pi†=3pi^-1.
For f=1+zeta^k+pi², direct multiplication gives

    ff† = 11+zeta^k+zeta^-k + D(2,0)+D(2,-9k),
    D(j,k)=zeta^k pi^j+(zeta^k pi^j)†.

The factor9 follows from pi² zeta^-k=zeta^-9k pi². These are actual
endomorphisms, so pushforward of the Abel–Jacobi curve is an actual algebraic
one-cycle. The projection formula gives its divisor functional as
Tr_H1(u_D ff†)/2. This is a producer-to-pairing construction.

`review_cm11_new_curves_v1.py` reconstructs all operands using the rational
50-dimensional left regular representation, without importing either the
primary or review implementation. Its trace is five times the Tate trace,
so the functional is regular trace divided by10. It verifies the characteristic
polynomial, all25 Rosati Gram entries in each row, all11 norm matrices and
their functional vectors. Combining them with the earlier curve rows gives
rank25. The integral C5 fixed kernel has rank5 and theta-degree gcd5. The
degrees of the added cycles are65,54,...,54.

Thus the former two-dimensional fixed-divisor annihilator disappears. Neither
the full integral numerical curve lattice nor Chow relations/descent are
identified. Degree5Z is an obstruction in this declared generated lattice,
not a theorem about every possible cycle. No characteristic-zero lift or
same-surface rational H1 map follows from these calculations.

## A reducing-subspace criterion and the energy cost of chain repair

Let (C,D) and (K,d) be finite graded rational chain spaces with D²=d²=0.
Assume a contraction p,i,h with pi=I, pD=dp, Di=id,
Dh+hD=I-ip, and ph=0. Equip C with a positive definite graded Gram G.
The quotient metric and its minimum-energy section are

    Q=(pG^-1 p^T)^-1,       S=G^-1 p^T Q.

Then pS=I, S^TGS=Q, and im(S)=(ker p)⊥. Put W=ker p. Since p is a
chain map, D(W) is contained in W. The section S is a chain map exactly when
D preserves W⊥: if it does, DS has the same p-image d as Sd and both lie
in W⊥, so they agree. In a finite inner-product space, preservation of W⊥
by D is equivalent to preservation of W by the G-adjoint D*. Equivalently,
the orthogonal projection Sp commutes with D. This gives an exact criterion
for simultaneous chain and energy compatibility; a determinant identity is
insufficient.

For the actual defect Delta=DS-Sd,

    p Delta=0,       D Delta+Delta d=0.

Consequently T=S-h Delta is a chain section:

    DT-Td = Delta-Dh Delta+h Delta d
          = ip Delta+h(D Delta+Delta d)=0,
    pT=I.

The correction lies in W, orthogonal to im(S). Therefore

    T^T G T = Q + Delta^T h^T G h Delta.

The extra matrix is positive semidefinite. If Delta is nonzero, h Delta
cannot vanish: the contraction identity on Delta would otherwise force
Delta=0. Thus some vector has a strict energy increase. This does not assert
positive definiteness of the whole excess matrix, integrality of the repaired
section, or optimality among all chain sections. With K0=S-i, the identity
T-i=D(hK0)+(hK0)d also shows that the repair is chain homotopic to i.

The actual finite cube contraction supplies a concrete instance and hostile
nonfree cancellation. A global geometric deformation, continuous heat
intertwiner or canonical retained choice is not produced by this algebra.

## Fixed-support Stein identifiability has an exact Vandermonde factor

Fix three distinct positive supports s1,s2,s3 and a source/data probability
law Q on the nonnegative half-line. For each positive damping c,
L_Q(c)=E_Q exp(-cX)>0. Candidate weights vary on the simplex while Q remains
fixed. In coordinates w3=1-w1-w2, the two components of the feature gradient
are, up to a common sign,

    L_Q(c) * [(s1-s3)/((1+cs1)(1+cs3)),
              (s2-s3)/((1+cs2)(1+cs3))].

For c1 != c2 the determinant of these two rows is

    L_Q(c1)L_Q(c2) (s1-s3)(s2-s3)(s1-s2)(c2-c1)
    / product_i ((1+c1*s_i)(1+c2*s_i)).

The denominator is positive and every numerator difference is nonzero.
Hence two distinct positive dampings already give rank2. A sum of squared
features with positive coefficients is a strictly convex quadratic in these
two weight coordinates. On the closed weight simplex it has one minimizer;
if Q is the matching three-support law, the true weights achieve zero and
are the unique minimizer there.

This is finite-feature identification on a fixed support set, with Q held
fixed. The primary checker evaluates the Hessian at the supplied matching
source law; varying its input weights also changes that evaluation law.
One must not differentiate through that simultaneous change when invoking
the fixed-Q theorem. Repeated damping can collapse rank. Unrestricted Thorin
measures, moving supports, statistical Fisher information and native source
construction remain different questions.
