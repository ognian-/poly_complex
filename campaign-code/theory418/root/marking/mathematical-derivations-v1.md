# Theory418: actual marking-cover quotient and restricted group cohomology

These are exact receiver-local results, pending final root admission. The
cover and the group module are different objects; neither identifies the
original transcendental or geometric cochain marking.

## The degree-sixteen quotient of the NS marking cover

On the selected two-conic component through ordered catalog pair (0,12),
recover r_i=B2_i/B1_i, b_i=A1_i*r_i/A2_i, c_i=A2_i, and y_i=b_i-2.
The coefficient equations give r_1^2=r_2^2=a and r_2=-r_1. The distinct
y_i are roots of y^4+6L*y^2+16L*y-3L^2, where L=a+a^-1-2.
Set scale=c_1*y_1/r_1 and

    s_minus = scale^2/(a-1)
    z = y_1*y_2 - 3*L^2/(y_1*y_2)
    rho = (z-2*L)/4
    s_plus = (rho*a/s_minus^4)^2/(a+1).

The original coefficient equations and the two-root resolvent give exactly
s_minus^3=a-1 and rho^3=(a-1)^4*(a+1)^2/a^3. Consequently
s_plus^3=a+1 and s_plus^3-s_minus^3=2. These are functions of the actual
coefficient presentation, rather than additional root choices. The exact
symbolic reduction retains the distinct-root quotient equation; equal roots
would change the receiver. On all 144 ordered-pair labels, outward complex
intervals select the nine phase pairs, each with sixteen preimages. The
certified original monodromy permutes the phases in the prescribed order.

The two Kummer classes a-1 and a+1 are independent modulo cubes, as their
valuations at +1 and -1 show. Thus the target Fermat cubic has degree nine
over the a-line and the source-to-target function-field degree is sixteen.
The map extends uniquely between the normal proper curves. The original
inertias (3,2,3,6) and target inertias (3,1,3,3) imply relative index two at
the nine target points above zero and three above infinity. There are eight
source points above each, giving ramification degree 96. This agrees with
2*49-2 = 16*(2*1-2)+96. Expanded component ideals, normalized local boundary
charts, and descent of the catalog's principal functions remain separate.

## Full H2 of the actual restricted Q8 preimage

Let G be the actual inverse image of Q8 in SL2(Z[1/2]), with the chosen
integral E8(-2) coefficient module M. The central element z=-I2 acts as
-I8 on M. It fixes all elements of the kernel N. Put H=G/<z>. Since M is
torsion free, H^q(<z>,M) vanishes for even q (including q=0), and is M/2M
for odd q. The Lyndon-Hochschild-Serre spectral sequence therefore has only
E2^(1,1)=H1(H,M/2M) in total degree two. No differential can enter or leave
this term. Hence H2(G,M)=H1(H,M/2M), with no extension ambiguity.

The computation uses the original 22 generators and 31 relators of N,
all 176 actual conjugation words, and all 64 actual factor words for the
eight section elements. It imposes t_identity=t_z=1 in H. A crossed
homomorphism to M/2M has 224 binary coordinates. The 2168 equations have
rank 216 and the principal crossed homomorphisms have rank four. Thus

    H2(G,M) = (Z/2)^4.

Explicit cocycle representatives are retained. The independently assembled
eight-section presentation has 240 variables and rank 232, giving the same
four-dimensional quotient. The previously injected (Z/2)^4 subgroup is
therefore the whole restricted-preimage H2. This closes that subclause only.
Extension of M to the full 120 quotient, coefficient-one nonsplitting
detectors, higher total cohomology, and the original geometric cellular,
cup-product and de Rham comparisons remain open.
