# A specified arithmetic descent over the unramified CM field

Candidate for independent review. Keep E:y²=x³−x, p=3, K=Q3(i) and
O=Z3[i]. This constructs a formula over G_K after retained period choices.
It does not yet provide the extra G_Q3/G_K coset datum, numerical Witt
coordinates of the periods, or an actual morphism to the original CM11/poly
carrier.

## Identify the actual formal group before invoking its character

E has good reduction, with discriminant64, a3-adic unit. Its special fibre
has4 F3-points and the full endomorphism [-3] is

    (x,y) |-> (x^9,y^9).

The exact rational-function calculation is in `lubin_tate_probe_v1.py` and
its receipt. Equivalently the Frobenius characteristic relation for this
trace-zero elliptic curve is Frob3²=[-3]. This is a full rational-map identity,
not just agreement on the four rational points. With formal parameter z=-x/y,
the induced full formal series is z^9 modulo3. Its linear term is -3z in
characteristic zero. The independent expansion begins

    [-3](z) = -3z -96z^5 -2432z^9 + O(z^12).

Consequently the actual formal group of E over O is a Lubin–Tate formal
O-module for the particular uniformizer pi=-3. Its residue cardinality is9.
The automorphism [i](x,y)=(-x,iy) has formal derivative i; uniqueness of
endomorphisms of a Lubin–Tate group identifies this action with the O-action.
Using pi=+3 would fail the full special-fibre series condition without an
additional change: [3] is -z^9 modulo3.

The mechanism imported here is the uniqueness and torsion-character theorem
for a Lubin–Tate series with linear term pi*z and reduction z^q. See
Kedlaya, [Class Field Theory, §4.6](https://kskedlaya.org/cft/sec_lubin-tate.html),
Definition4.6.6, Corollary4.6.8 and the torsion/reciprocity construction.
The exact elliptic endomorphism supplies both hypotheses on this receiver.
The special3-divisible group is connected, since [-3] is radicial; all its
characteristic-zero3-power torsion reduces to the identity. Thus its formal
Tate module is the whole T3(E), a free rank1 O-module. Denote its actual
G_K-character by chi=chi_(pi=-3). This definition fixes the reciprocity
orientation via gP=chi(g)P, avoiding an unnoticed Artin inverse.

Identify H1_et(E_C,Z3) with Hom_Z3(T3(E),Z3). For an O-basis of the Tate
module, the unramified trace pairing identifies this dual with O. If a
functional is f_c(v)=Tr_(O/Z3)(cv), then

    [i]* f_c = f_(ic),       g f_c = f_(c chi(g)^(-1)).

The trace pairing is integral perfect because O/Z3 is unramified. In
particular, cohomology uses the inverse Tate character. Replacing it by chi
would change the actual receiver.

## Period-unit cocycle in the retained Ainf eigenbasis

Take the reviewed Theory383 r=1 integral CM eigenbasis, with i acting as
diag(-i,i) and

    F(x,y)=(-tilde_xi*phi(y), phi(x)).

Choose the actual nonzero-mod3 period a from that proof, so
phi²(a)=-phi²(xi)*a. Put t=phi^(-1)(a). Then

    phi²(t)=-tilde_xi*t.                                (3)

This retained t is a unit in W(C^flat), though it is not an Ainf unit.
The two-dimensional etale realization of this Frobenius module is described
explicitly by

    v_lambda = (lambda/t)e1 + (phi(lambda)/phi(t))e2,
    lambda in O = W(F9).                               (4)

Direct substitution using (3) gives F(v_lambda)=v_lambda. Conversely every
F-fixed vector is of this form, since after this change of basis F is the
semilinear interchange matrix and phi²-fixed Witt vectors are W(F9).
This uses the actual BKF etale realization in W(C^flat), as in the pinned
Anschütz CM source Definition3.22, not an unproved arbitrary filtered
fibre-functor exactness statement.

The action of [i]* on (4) is v_lambda |-> v_(-i lambda). Hence the O-linear
identification with f_c above sends c=bar(lambda), up to a retained O-unit.
For g in G_K put h_g=bar(chi(g))^(-1). The actual etale action must therefore
send v_lambda to v_(h_g lambda).

For each g define

    u_g = g(t)/t,
    D_g = diag(u_g*h_g, phi(u_g*h_g)),
    G_g(v)=D_g*g(v),                                   (5)

where g(v) acts on coefficients and G_K fixes i. The coefficients u_g are
Ainf units. To see this, g(xi_j)/xi_j is a unit: g(mu)/mu is a unit for
mu=[epsilon]-1 and cyclotomic character in Z3^times, and the same is true
after every inverse Frobenius. Thus g preserves each principal ideal in
the r=1 source row and its intersection aA. The equality g(a)A=aA proves
g(a)/a is a unit, and inverse Frobenius gives the assertion for t.

The period equation yields

    phi²(u_g)/u_g = g(tilde_xi)/tilde_xi.

Since phi²(h_g)=h_g, direct matrix multiplication gives F G_g=G_g F.
Both entries of D_g are units, and g(xi)/xi is a unit, so the Nygaard
submodule xi^r Ae1 plus xi^(r-1)Ae2 is preserved for every r. The maps to
the Frobenius-twisted target commute after transporting its basis and
divisor: divided Frobenius changes by
u_(g,xi)^r = (g(tilde_xi)/tilde_xi)^r. This factor is required; one cannot
declare the chosen divided map Galois-fixed while fixing its trivialization.

Finally u_(gh)=u_g*g(u_h) and h_(gh)=h_g*h_h (G_K fixes O), so (5) is an
integral continuous semilinear cocycle. In (4) it gives exactly
G_g(v_lambda)=v_(h_g lambda). By the actual etale comparison for E, this
is the descent action on its retained CM Ainf model: the etale vectors span
after W(C^flat) extension, and Ainf injects into that extension, so there
cannot be a different integral matrix with the same action there.

The period-only expression diag(u_g,phi(u_g)) would make every v_lambda
G_K-invariant. It is a useful hostile control: it satisfies the formal
Frobenius square but erases the actual Lubin–Tate character. Thus Frobenius
compatibility alone is insufficient to identify arithmetic descent.

## Current boundary and next comparison

The actual CM11 target is A11=Jac(y²=x11−1), with CM field Q(zeta11) and
type{1,2,3,4,5}. Its accepted absolute simplicity proof is Theory379 geometry
`primary-proofs-v1.md`, G3a: End0(A11_Qbar)=Q(zeta11), a field. Thus a
characteristic-zero morphism of abelian varieties between E and A11 is zero
in either direction, since a nonzero image would be an elliptic factor of the
simple dimension-five target. This obstructs a direct H1 arrow from this
elliptic source, without obstructing higher tensor or correspondence routes.

There is also a new exact local comparison at3. Both curves have good
reduction. For y²=x11−1 the point counts over F_(3^n), n=1,...,5, are
(4,10,28,82,364). Newton identities and the genus-five reciprocal functional
equation give the zeta numerator

    1 + 24 T^5 + 243 T^10.

Its lower3-adic Newton polygon has vertices(0,0),(5,1),(10,5), hence five
slopes1/5 and five slopes4/5. The orbit fractions for multiplication by3 on
the CM exponents independently agree: {1,3,9,5,4} contains four type
embeddings, and {2,6,7,10,8} contains one. The source E has two slopes1/2.
Consequently there is no nonzero morphism between their rational crystalline
H1 isocrystals, whose distinct slopes cannot mix. This is a concrete
coefficient-correct obstruction at the new arithmetic receiver, rather than
an inference from equal formal-window dimensions. The exact changed-prime
calculation is `cm11_specialization_probe_v1.py`; its interpretation uses the
standard smooth-proper finite-field comparison and isocrystal slope
decomposition, not an assertion that finite point counts alone construct a
prismatic or solid arrow.

Equation(5) retains a period t and a Tate basis, but is explicit as a
semilinear matrix formula in their actual Galois characters. It is not a
finite algorithm for an arbitrary Galois element or for Witt coordinates.
It works over K, where the CM action is defined; extension to the remaining
G_Q3 coset requires its actual conjugation/character compatibility and stays
pending. The original CM11/poly comparison needs an actual geometric map
or an independently justified tensor construction. Matching finite Nygaard
valuations cannot supply that map. The original filtered exactness erratum
and the new derived-limit comparison failure remain separate guards.
