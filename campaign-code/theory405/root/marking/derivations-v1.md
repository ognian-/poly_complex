# Theory405: the algebraic kernel in the original Pham marking

These are root mathematical derivations submitted to fresh review before atlas
adjudication. Exact computations and the geometric arguments below are both
necessary. The receiver is the literal Theory396 compact K3 surface and its
twenty transported Pham cycles, with the primitive rank16 complement K already
proved there. The fixed surface has Picard rank18 by Theory398. No general
Hodge conjecture or original divisor-equation comparison is asserted.

## The first symmetry is retained by the original transport

Write the affine surface as V²=f(x)−u⁶, f(x)=product(x−j), j=0,...,4.
Throughout the actual root path a_j(s)=(1−s)j+s*zeta5^j, rotation
u→zeta6*u and sheet reversal V→−V are automorphisms of the proper pair.
They preserve the boundary strata used in Theory396. Their actions on the
homology local system commute with parallel transport by functoriality.
Equivalently one can average the stratum-tangent complete horizontal lift
over this finite group. No change of the marked path or unnamed lattice
isometry is involved.

The fresh source read of 2609.27301, sections/s02.tex, the explicit signed
simplex definition of Pham cycles, gives the sheet action −1: its two-point
factor is the reduced zero-cycle [root1]−[root0], whose reversal negates it.
The six-root rotation is the existing C6=−U5^-1 U5^t. Thus on the actual
twenty cycles the automorphism

    tau:(x,u,V) -> (x,−u,−V)

acts by −(I4 tensor C6)^3. In particular omission of the sheet sign gives
the wrong action. Tau fixes dx wedge du/V and is symplectic.

`probe_original_symmetry_v1.py` restricts this actual action to the literal
rank16 basis. Its primitive plus and minus lattices have ranks8 and8.
The minus Gram has determinant256, Smith invariants eight2s, and half its
Gram is even, negative definite and unimodular. It is E8(−2). Its actual
coordinates in both the original16 and original20 bases are supplied.
The plus Gram has determinant20736. The direct sum of these two integral
eigenlattices has index256 in K; the rational projectors have denominator2.
This is not an integral direct sum.

Since tau fixes H^(2,0) and H^(0,2), every integral minus vector is of
type(1,1), hence is an algebraic divisor class by the integral Lefschetz
(1,1) theorem. The two boundary curves are individually tau-invariant, so
the compact minus lattice is already contained in the affine lattice.
The eight actual conic differences R_i−h from Theory404 lie in this same
lattice and have determinant256. Equality of ranks and determinants proves
that their integral span equals the displayed original-cycle minus lattice.
It does not identify the ordered conic basis with its displayed original
cycle basis: that actual change-of-basis matrix is still missing.

## A second actual symmetry is recovered by certified integer isolation

Set t=x−2. Then f(x)=t(t²−1)(t²−4) is odd in t, and

    g:(x,u,V) -> (4−x, i*u, −i*V)

is an actual automorphism of the same compact surface, preserving the affine
open and its boundary. It satisfies g²=tau and fixes the holomorphic form.
It commutes with sigma:u→zeta3*u and tau. Consequently it preserves the
primitive integral tau-plus lattice B of rank8 inside K. Its matrix on B
exists and is integral independently of any numerical calculation.

For the four literal de Rham forms Omega_j=x^j dx wedge du/V, j=0,...,3,
the pullback is exactly

    g*Omega_j = (4−x)^j Omega_0 = sum_k R_jk Omega_k,
    R_jk = binomial(j,k)4^(j−k)(−1)^k,  k<=j.

Let P be the four-by-sixteen certified period matrix from Theory404 and
Q=P B^t. Stack the real parts and imaginary parts of Q into an8-by8 real
matrix M, and do the same for RQ to obtain Y. Naturality of integration
gives M G=Y for the actual integral matrix G. The serialized period balls
are reparsed outwards; no rerun or precision upgrade of the old transport
is claimed. The ball determinant of M excludes zero, around1653536432.62.
Interval inversion therefore encloses the unique real solution G=M^-1 Y.
Every entry lies strictly between n−1/2 and n+1/2 for a single integer n
and contains n. Since actual G is independently known to be integral,
this proves its exact entries. This is not rational reconstruction of an
unbounded unknown period kernel: the existing geometric automorphism and
integral lattice supply the decisive existence and discreteness premise.

The isolated integer matrix squares to1, is an exact isometry of B, and
has plus and minus ranks4 and4. Exact reconstruction verifies these facts
and the period-action enclosure. The four real and four imaginary rows
separate B, as witnessed by the certified nonzero determinant; no abstract
claim of completeness of a guessed de Rham basis is needed for isolation.

Let Z express the tau-plus projection in the B basis. Then

    Pi = B^t (1+G)/2 Z

is a rational16-by16 idempotent, self-adjoint for the original Gram, of
rank4 and denominator4. Its primitive integral kernel has rank12 and is
negative definite, with determinant2304. The primitive integral fixed
lattice has rank4 and determinant2304. All bases and matrices are serialized
in `original-second-symmetry-v1.json` and independently checkable over Z/Q.

## Why this is the actual correspondence kernel and transcendental projector

Use the actual product cover C:z⁶=P(t), D:v²=1−r⁶ and
f(t,z,r,v)=(t,zr,z³v). The maps p:C→E+ and q:D→Eomega are those of the
same reduced correspondence W0; q=(r^-2,v/r³). A lift of tau changes
(r,v) to(−r,−v) and fixes p and q. A lift of g changes (t,z) to(−t,i*z)
and fixes (r,v). In the C→B quotient put w=z², b=w/t,
eta=t²−4/t². Both b and eta are fixed by this lift, so p is fixed as well.
Thus the actual image W0 in S×A is invariant under both tau and g on S
with the identity on A. This holds on the dense map domain and therefore
on its reduced proper closure. Centering by the two actual elliptic
pi1 projectors commutes with these symmetries on S.

It follows that C_* tau_*=C_* and C_* g_*=C_* for the same centered
correspondence C of Theory399. Hence C kills the tau-minus8 directions
and the g-minus4 directions in tau-plus. Its rank on K is4 by the proved
identity C C^t=12 Id on W=H1(E+) tensor H1(Eomega). Therefore its rational
kernel is exactly the displayed twelve-dimensional kernel of Pi.

Because the elliptic curves are not isogenous, W has no rational(1,1)
class. C kills NS(S), and T(S) has rank4. Equivalently the preceding
rank12 kernel, already negative and algebraic by the symplectic action,
is precisely K_Q intersect NS(S)_Q. Self-adjointness makes Pi the actual
transcendental projector on K_Q, agreeing with C^t C/12 there. Thus an
original marked rational vector is a divisor Hodge class if and only if
Pi kills it. This is an exact original-marking criterion.

The primitive fixed lattice is the full integral T(S), not merely a
sublattice: T(S) is orthogonal to the six algebraic sigma-invariant classes,
so is contained in the already primitive K, and intersection with the
identified rational T-space is exactly the computed saturated kernel.
Its discriminant is2304. Since C^t T(A) has Gram12 times the unimodular
T(A), the index equation

    [T(S):C^t T(A)]² * 2304 = 12^4

gives index3. This resolves the previous finite list of possible integral
indices. It does not give the ordered four-by-sixteen matrix of C or the
chosen gluing to the actual six invariant divisor classes.

## What remains for equations

The original algebraic kernel is now explicit, including all four directions
left after the tau calculation. The original cycle0 with a certified nonzero
holomorphic period has nonzero Pi image, providing a changed-input control.
One can now separate an original class exactly into rational algebraic and
transcendental parts, with retained denominator4.

The full40 constructor still requires actual class coordinates against its
named18 divisors and its two named transcendental correspondences. The
ordered conic/intersection comparison, actual elliptic Betti coordinate
matrix for C, full compact gluing and compatible family marking remain
pending. Existence of a lattice isometry cannot supply those geometric
maps. The new projector narrows this obligation substantially but does not
itself return polynomial ideals for every original marked input.
