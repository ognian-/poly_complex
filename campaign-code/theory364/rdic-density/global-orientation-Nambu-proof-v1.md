# A global orientation-free density tensor and a matrix-ordering separator

This advisory construction follows the actual current363_v2 Nambu query.
The primary2609.34601 source's nonorientable double-cover passage is read as
a proposal with guards, not a classification theorem. The localized Nambu
operation and precision rule of Theory363 are inputs. Root alone adjudicates.

## The local operation glues on the orientation line

Let N be ANY compact smooth three-dimensional manifold, possibly with boundary
or corners and possibly nonorientable. Fix a smooth strictly positive density
μ, and tangent densities a_i. Their ratios f_i=a_i/μ are global smooth real
functions. Denote the real orientation local system by O. Its transition
functions are the signs of coordinate Jacobians; O tensor O has its canonical
trivialization. A density is a top covector twisted by O.

On an oriented coordinate chart write μ=m|dx dy dz|, m>0, and form the
usual localized Nambu operation

    J(f,g,h)=m^(−1)det(d(f,g,h)/d(x,y,z)).

Under a coordinate change J picks up precisely its orientation sign.
Consequently it is a global O-valued function, not a scalar chosen without
orientation. Derivatives of O-valued functions use the canonical flat local
system: transition signs are locally constant, so ordinary chart derivatives
glue. More generally the same determinant expression with one O-valued
input has values in O tensor O=R.

The inherited pointwise eight-slot operation is

    Q8(f_1,…,f_8)
       =J(J(f_1,f_2,f_3),f_4,f_5) J(f_6,f_7,f_8).

The inner bracket is O-valued, the next bracket scalar, and the last bracket
O-valued. Thus Q8 is globally O-valued. It is multilinear in its eight real
slots, rational in localized density jets, and has at most two derivatives
of each of the first three slots and one elsewhere. Under any diffeomorphism
it transforms as this declared local-system section. An integral of Q8 μ
is not a scalar on an arbitrary nonorientable N: it is an untwisted top form,
whose scalar integration requires an orientation. This is the actual odd
orientation character that the previous oriented tensor retained.

## Squaring the character while preserving multilinearity

Use two independent eight-slot blocks and define

    S16_μ(a_1,…,a_16)
       =∫_N Q8(a_1/μ,…,a_8/μ)
                 Q8(a_9/μ,…,a_16/μ) μ.

The two O factors cancel canonically. The integrand is a global real density,
so its integral exists without orienting N. This is a genuine sixteen-linear
continuous tensor on the positive-density manifold, natural under EVERY
diffeomorphism, including orientation reversal, with no absolute-value
replacement in an individual slot. For repeated blocks it is nonnegative:

    S16_μ(a_1,…,a_8,a_1,…,a_8)=∫_N |Q8|² μ ≥0.

It is nonzero on actual compact nonorientable receivers, e.g. RP²×S¹.
Choose a coordinate ball with μ flat on a smaller ball (a positive smooth
global density can be made equal to the coordinate density there). Pick
smooth bump functions equal to1 on that smaller ball and let the eight
ratios there be x,y,xz,y,z,x,y,z, extended with those bumps. Then

    J(x,y,xz)=x,  J(x,y,z)=1,
    J(J(x,y,xz),y,z)=1,  Q8=1

on the smaller ball. Therefore the repeated-block integral is strictly
positive. For a different prescribed positive μ, the same local jet can
be adjusted in the positive chart; the exhibited example already suffices
to supply a nonzero actual nonorientable construction.

No integration by parts is used, so naturality does not require artificial
boundary cancellation or boundary conditions. Smoothness up to corners and
compactness suffice for its displayed integral. There are still separate
questions about native originalpoly boundary maps and analytic realization.

## The corrected precision-aware global operation

As a local differential operation, each Q8 needs two extra jet orders beyond
the output order. Multiplying two such outputs does not take another
derivative. Thus the localized polynomial/rational evaluator for the global
sixteen-slot integrand has the exact type

    localized input J^(r+2) of f_i,m  → output J^r of O²=R,
    m_0≠0 over characteristic0;  m_0>0 for the density receiver.

Orientation sign transitions glue its evaluations; ordinary coordinate-jet
transitions retain their actual chain rule. The density integration is a
global smooth analytic operation and is not computed by one finite jet.
The inherited finite-precision warning remains: derivation does not descend
as an endomorphism of a fixed truncation ring, and nonzero density localization
does not imply a native originalpoly/global compiler realization.

This gives a concrete corrected grammar candidate: an odd O-valued Q8
operation, its scalar O² pairing, localized jets with precision loss, and a
separate global density integral. Their scopes must remain distinguishable.

## A new sixteen-slot degree separator

The previous exact eight-frequency witness is an input needed for this new
receiver. On the oriented flat three-torus its Q8 on the named character
slots was the NONZERO CONSTANT 3i(2π)^9 N^9, and all proper frequency
subsets of that eight-slot block had nonzero sum. Put two copies in S16.
This newly constructed tensor has the literal value

    −9(2π)^18 N^18.

Complexified slots are allowed here only as a diagnostic of a real multilinear
tensor; its repeated-real-block positivity is a different statement. At degree16
the primary printed first-derivative block generators, their tensor products
and density/Fisher factors have total derivative order at most16: each of
the sixteen multilinear slots has at most one derivative. This safe bound
does not depend on a sharper determinant-block arity count. Every such fixed
printed combination scales as a polynomial of degree≤16 in N on these
characters. The new nonzero N^18 value therefore cannot lie in that printed
span, without any proper-subset vanishing argument for the doubled block. This is a
new orientation-free higher-degree separator, not a replay of the old N^9 test.
It does not claim a complete replacement classification of invariant tensors.

## Ordered matrix coefficients require new operations

The most direct matrix-valued proposal is the spatial determinant with its
products kept in slot order:

    J_ord(F,G,H)=Σ_(i,j,k) ε_(ijk)(∂_iF)(∂_jG)(∂_kH).

On a flat chart take F=A x,G=B y,H=C z with constant matrices. Then
J_ord(F,G,H)=ABC while J_ord(G,F,H)=−BAC. Choosing Pauli A=σ1,B=σ2,C=I
gives BAC=−ABC, so the desired alternating-slot law fails exactly. Taking a
trace may remove this particular error but does not supply an operator-valued
alternating derivation on the same crossed receiver.

One can instead antisymmetrize the slots of J_ord. On these separated
coordinates the resulting value is Sym(A,B,C), the sum of all six ordered
matrix products divided by6. That is alternating in the full functions and
has the scalar determinant as its commutative restriction. It still fails
the ordinary Leibniz rule. Set F=x I, D=σ2 constant, G=yσ1, H=z I. Then

    J_alt(FD,G,H)=Sym(σ2,σ1,I)=0,
    F J_alt(D,G,H)+J_alt(F,G,H)D=σ1σ2=iσ3≠0.

This is an exact separator for both natural candidate imports. Central
coefficient functions retain the scalar Nambu operation; a broader crossed
or noncommutative operation must specify a different ordering/bimodule,
cyclic observable or higher bracket and verify its own identities. No
universal impossibility theorem for every such operation is asserted.

The new global/nonorientable tensor and the ordered-matrix counterexamples
strengthen the object/metric/EML/poly grammar questions. The original native
poly realization, global operation-stable EML object map, complete corrected
invariant grammar and genuine noncommutative higher operation remain pending.
