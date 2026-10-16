# Theory426: period separators and the full octic tangent

These are root research candidates pending independent mathematical review.
The exact Theory425 six-loop coordinates and saturation, the Theory422
holomorphic basis, and the Theory294–296 selected-sector comparison and
relative existence theorem are inputs. No original Work2, poly/object,
18/84/134, K3 or Pham marking is identified by these computations.

## Four actual Prym directions are separated by periods

On the literal C49 tower keep the Theory425 starting roots and six-turn
closed lifts A0,A1,A2,B0,B1,B2, where the index is translation by the p deck.
Let zeta be the positive-imaginary primitive cube root. Use the actual forms

    omega_A = p dv/(9w),
    omega_B = sp [a(v)+b(v)w]/d(v) dv/w,
    a = -10v^6/81 -91v^4/81 +1,
    b = -19v^3/81 -5v/27,
    d = v^5+10v^3+9v.

They are the first retained basis elements in characters (0,0,1) and
(0,1,1), respectively. Their compact holomorphicity is inherited from
the proved elliptic pole-space construction, not inferred from numerical
integration. The six-turn deck sums force omega_A(Bj)=omega_B(Aj)=0:
the respective one-turn characters are nontrivial cube roots. Translation
in p gives omega_A(Aj)=zeta^j I_A and omega_B(Bj)=zeta^j I_B.

The new analytic computation follows the actual circle, not a synthetic
cochain. For A put v=r exp(i theta) and

    w=3v sqrt(1+v^-2) sqrt(1+v^2/9).

For B put z=r exp(i theta), v=2i+z, and

    w=i sqrt(15) z sqrt(1+z^-2) sqrt(1+z/(3i)) sqrt(1+z/(5i)).

All displayed square-root arguments stay in their specified right
half-planes on each certified arc. The combined cube-root radicand is
(2t+1)/t for A, and (2t+1)/t^2 for B. At the starting point choose the
same principal individual s,p roots as425. On each subarc the radicand
divided by its starting value has strictly positive real part. Its
principal cube root therefore gives the unique continuation of that
starting root. Arb integration checks analyticity and encloses the actual
integral. At the endpoint the radicand agrees exactly with its initial
value by the periodic formulas; the propagated enclosure meets only the
initial root, excluding both other cube roots. Thus the combined character
returns after one turn. The full C49 lift still requires six turns.

This implements the continuation-and-period mechanism in
[Frauendiener–Klein, §4.1–4.3](https://arxiv.org/abs/1510.09063).
The rigorous interval guards are our receiver-local certification; the
source's floating-point convergence tests alone are not such a certificate.
The pinned local source is
`campaign-code/theory424/root/sources/frauendiener-klein-1510.09063.txt`,
lines401–515, SHA256
`c66550e7eeb8594926c432049b297b419465682c2df2fe43f380e552b63e6fd3`.

At the original radii2 and5/4 the computed enclosures give

    I_A = 1.656611977296465985772 i  (enclosed error <2e-21),
    I_B = -2.5061274100196630877 +1.5582371051954042328 i
          (enclosed component errors <7e-20).

These decimals abbreviate the interval records; they are not exact values.
Changed radii21/10 and4/3 give overlapping certified periods. The projected
branch set is0, ±i, ±3i and the four roots of v^4+6v^2−3. Exact algebraic
distance checks exclude that set from the closed radial annuli
[19/10,21/10] about0 and[6/5,4/3] about2i. The lifts vary by an isotopy
there, with their starting sheets retained. The changed-radius checks
therefore concern the same homology classes. Coarse arc boxes that fail
a strict half-plane guard are bounded numerical refusals, not zero periods.

For a nonzero complex number I, the two columns (zeta−1)I and(zeta^2−1)I
have real determinant(3 sqrt(3)/2)|I|^2. The A and B minors are respectively
enclosed near7.1300648578 and22.6260675780, both strictly positive.
Consequently the four real period coordinates of omega_A,omega_B identify
the four independent radical classes

    A1−A0, A2−A0, B1−B0, B2−B0.

Together with the two integral E0 pushforward coordinates, they give an
injective real-linear observer on the actual saturated six-dimensional
lattice. Indeed zero pushforward first forces the two sums of three
coefficients to vanish. The two nonzero character periods then force
each pair of remaining real coordinates to vanish. This statement
requires real/rational coefficients: arbitrary complex coefficients have
a different dimension count.

In particular the infinite radical shears in425 cannot preserve these
periods: the change of its half-sum h by3n(A0−A1) changes omega_A(h) by
3n(1−zeta)I_A, which is nonzero for n!=0. Restricted Gram, saturation and
elliptic pushforward alone had missed this information. We now have an
actual geometric analytic separator of that ambiguity. This is not the
full49-by98 period matrix, an algebraic Prym factor identification, or a
comparison with an original in-house complex.

## The four unprojected octic classes have no rational curved-branch tangent

Work at the Fermat point of the original two-parameter smooth octic. Let
a^4=−2, z^4=−1 and choose a^2=z+z^3. The exact degree-eight coefficient
field is represented as Q(a)[z]/(z^2−a^2z−1). Put w=a^2 and
sqrt(2)=2z−w. The latter squares to2 and is not rational. Changing the
choice of compatible embedding does not turn it into a rational number.

Let P_A be the reduced six-factor Jacobian determinant for the literal
degree(2,2,4) surface from294. Form P_B,P_C,P_D by the actual x2 and x0
diagonal pullbacks, including their volume determinant z. These are full
unprojected primitive class polynomials in

    R=E[x0,...,x5]/(x0^7,...,x5^7),  deg(P)=18.

The script independently constructs the six factors, verifies F0 as
their three products, and checks each factor annihilates P_A in R.
It retains all36 terms of P_A. The previously reviewed geometric
determinant/class normalization is an input; an arbitrary polynomial of
degree18 is not thereby a rational Betti class.

The source mechanism is the residue pairing and period-annihilator ideal
in [Movasati–Sertöz, §2.1–2.2](https://arxiv.org/html/1908.03221v2).
For the tangent Q=Qs+kappa Qt, with Qs=x0^4x1^4 and Qt=x3^4x4^4,
the infinitesimal Hodge condition on P is QP=0 in R26. To see the receiver
locally, differentiate an F3 residue r Omega/F^2: its derivative is
−2rQ Omega/F^3. The periods vanish to first order precisely when the
socle pairing with P vanishes for all r in R10. Perfect monomial duality
R10×R26→R36 makes this equivalent to QP=0. The ambient polarization
is flat and contributes no primitive obstruction. This tests the full
class, including its complement to the selected24-dimensional sector.

For the curved branch indexed by k in Q, let

    kappa=−(1+w k)/(1−w k).

Over E(k), multiplication by Q on the four full columns has rank3 and
kernel exactly

    (1, 1−sqrt(2), k(2−sqrt(2)), −k sqrt(2)).

The companion verifies this identity symbolically. A3-by3 minor is

    2^38 a sqrt(2) k^2/(k+w/2)^3.

For every nonzero rational k its numerator and denominator are nonzero.
The denominator cannot vanish for real k because w^2=−2. Thus the same
one-dimensional complex kernel description holds for every such k.
It contains no nonzero rational vector: a scalar multiple with rational
first coordinate has rational nonzero scalar, while its second coordinate
would be that scalar times1−sqrt(2). The remaining possibility, first
coordinate zero, forces the scalar and the whole vector to be zero.

Therefore no nonzero rational combination of these four specified full
unprojected primitive classes can remain flat Hodge on any of the nonzero
rational curved branches. In particular Z_A+Z_C−Z_D and Z_B+Z_C+Z_D fail
already at first order. The record supplies explicit nonzero R26 monomials
and complementary degree10 test monomials. Independent rational restriction
at k=1,2,−1,1/2 gives rank4. The old k=0 control has rational kernel A,B,
as required. This is a uniform rational statement, not extrapolation from
those four samples.

The selected projections still have rank2 tangent kernel V_k and the
Theory296 relative cycle construction remains established. There is no
contradiction: the diagonal group projector discards a nonzero primitive
component of the four unprojected classes. The next construction should
use the larger signed diagonal-orbit span or the existing projected
correspondences, retaining actual equations and multiplicities. Repeating
the four-unprojected-class transport target on a curved branch cannot
succeed. No assertion about arbitrary orbit combinations, unrelated
classes, unrestricted Chow equality,2-primary monodromy defects or
original24/Pham marking follows.

## The order-four symmetry leaves the old rational span

The same new observer supplies an obstruction to treating the old six cycles
as a symmetry-stable model. The actual425 map phi fixes omega_A and negates
omega_B: substitute v->-v,w->-w into their displayed formulas. On E0 the
map preserves dv/w, so it is a translation on the elliptic curve and acts
as the identity on integral H1. This uses the actual geometric map, not an
arbitrary matrix satisfying phi^4=1.

If the integral class phi(Bj) were in the rational span of the old six,
injectivity of the observer would force its A coefficients to be zero and
its B coefficients to be

    b_i = 2/3 - delta_ij.

Their sum is1 and their Fourier value is minus zeta^j, exactly as required
by pushforward and the phi pullback of omega_B. They are the unique real
solution. But425 computed the saturation of the six-cycle lattice in
actual integral98: every integral point in this rational span has half-
integral coefficients. These thirds cannot occur. Therefore each actual
phi(Bj) lies outside the old six-dimensional rational span. Adjoining any
one gives rank at least7. The three new image cycles are not asserted
independent modulo the old span; their integral98 coordinates and all other
forms remain to be computed. This is a geometric producer for the next
marking attempt, not a substitute for that comparison.

## One exact target obstruction at the prime two

For425's actual minus-character target let C:Z^512->Z^256 be its retained
augmentation constraint matrix and K=ker C. Its Smith form has211 unit
factors and exactly one factor2. The new computation identifies a literal
mod2 kernel vector w that cannot lift even to a mod4 kernel vector. It
outputs w, b=Cw/2 and a mod2 left-null vector y with yC=0 and yb=1.
For any integral u, y*C(w+2u)/2=1 modulo2. Hence no representative w+2u
lies in ker(C modulo4). The exact sequence from tensoring the kernel/image
sequences is

    0 -> K/2K -> ker(C mod2) -> coker(C)[2] -> 0,

with dimensions300,301 and1. Thus the additional mod2 solution is an
explicit nonliftable target direction. Three changed representatives
retain the obstruction; it is independent of that choice. This materially
refines the previous rank-drop receipt. It still does not identify the
integral transfer/invariant lattice of the projective fourfold, its Smith
factors or the original24/Pham marking. Exact invariants away from2 cannot
be reused as an integral comparison at2.

## Callable observation and conditional reconstruction

The public c49_period_coordinates_v1.py fixes both certified period boxes
and the old six-to-integral98 service by digest. Forward mode evaluates the
named periods using exact rational interval arithmetic and an independently
enclosing sqrt(3). Inverse mode assumes caller-supplied enclosures for those
actual periods of a class in this known saturated lattice. It bounds each
coefficient, requires exactly one half-integer candidate, checks integral98
coordinates and the exact elliptic pushforward, and checks period interval
consistency. Its output is a unique conditional candidate. It does not
certify the caller's boxes, existence of such a class, or an original
in-house marking. Outward dyadic rounding keeps output endpoints usable
without weakening enclosure. Sixteen actual CLI calls cover four forward/
inverse pairs and eight hostile inputs.
