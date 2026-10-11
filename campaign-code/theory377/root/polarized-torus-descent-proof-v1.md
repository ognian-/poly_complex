# A guarded algebraic receiver for the integral degree-two criterion

This is a root candidate, with an actual product example. It is separate from
CM19 mixed Chow-cycle production and from the topology of the original
three-skeleton. Independent review is required before atlas admission.

Supply a marked complex vector space (V,I), a full lattice Z^(2g) in V, and
an ample line bundle L on the abelian variety T=V/Z^(2g). Let E be its integral
Riemann form, with the sign convention H(v,w)=E(Iv,w)+iE(v,w) positive
Hermitian. Supply the lattice marking and the actual translation points
H0<=T[N], not merely an abstract isomorphic finite group. Let q:T->T/H0 be
the quotient isogeny; its analytic presentation is the identity on V with
lattice L_H0=Z^(2g)+H0.

Then L is isomorphic to q^*L' for some line bundle L' on T/H0 if and only if
E is integral on L_H0 x L_H0. Necessity is naturality of the first Chern
class. For sufficiency the same real E remains I-compatible and positive.
Integrality on the enlarged lattice makes it a Riemann form there, hence the
first Chern class of an ample line bundle M on the quotient. The line bundles
L and q^*M have the same Chern class, so their quotient lies in Pic^0(T).
The dual isogeny q^*:Pic^0(T/H0)->Pic^0(T) is surjective over C. Choose P'
whose pullback is that quotient, and set L'=M tensor P'. This proves descent
of the actual line bundle, with a retained choice of flat twist/linearization.
It does not choose one canonically.

Equivalently H0 must lie in the kernel of the actual polarization and be
isotropic for its finite commutator pairing. In a marked N-torsion coordinate
h/N these are exactly N|Eh and N^2|h^TEk. The first condition is essential:
a subgroup of T[N] is not automatically inside the polarization kernel.
The second condition distinguishes the full integral descent test from a
radical test modulo N. These source facts are visible in Milne's Riemann-form
and dual-isogeny discussion and Borowka, Proposition7; the explicit marked
identification with the native cellular problem is the present argument.

Apply the preceding integral degree-two theorem to the three-skeleton of
this same underlying real torus with this same marking. Exactly its feasible
stabilizer subgroups are the finite translation subgroups along which L
descends. If the positive elementary divisors of E are d1,...,dg, the largest
such subgroup of T[N] has order product_i gcd(N^2,di), and the minimum
invariant cellular choice entropy is the logarithm of N^(2g) divided by that
number. The scalar minimum does not determine the line bundle, metric,
complex structure, level structure, or descent choices.

## An actual two-factor example

Let E0=C/(Z+iZ), with its standard elliptic curve structure and origin. Take
T=E0 x E0 and

    L=O_E0(3[0]) external-product O_E0(9[0]).

Use real coordinates z_j=x_j-i y_j, so the positive Riemann form has period
matrix 3J direct-sum 9J in the order (x1,y1,x2,y2). Let C3=<1/3 modulo
Z+iZ> in the first factor and let E0[3] be all nine3-torsion points in the
second. The subgroup H0=C3 x E0[3] has order27. The actual analytic quotient
q1:E0->E'=C/((1/3)Z+iZ) is a degree3 isogeny. The second quotient is identified
with [3]:E0->E0. Both are algebraic by the equivalence between polarizable
complex tori and complex abelian varieties.

Set q=(q1,[3]) and L'=O_E'([0]) external-product O_E0([0]). Then q^*L' is
isomorphic to L. In the first factor its divisor is [0]+[1/3]+[2/3]; its
sum in E0 is0, so it is linearly equivalent to3[0]. In the second factor the
sum of all3-torsion points is0 (pair each nonzero point with its negative),
so [3]^*[0] is linearly equivalent to9[0]. This also gives a direct divisor
verification of the claimed line-bundle pullback, instead of only a
cohomological existence argument. The choice of a line-bundle isomorphism
and section scalars is not canonical and is retained.

This is an isogeny of degree27, from polarization type(3,9) to a principal
product polarization. The intersection check is L^2=2*3*9=54 and
(q^*L')^2=27*(L')^2=27*2. The polarization degree check is
(3*9)^2=27^2*1. The native N=3 cocycle in the preceding proof has precisely
this period form and translation stabilizer H0: directions x1,x2,y2 are
free, and y1 has a three-element orbit. Its minimum law has entropy log3.
Thus this example supplies actual matching lattice, quotient map, divisors
and integral cellular class, rather than a similarity of determinants.

Neither T nor E' is the CM19 ninefold. This divisor construction cannot
escape the inherited even-parity divisor calculus on C x B, and it does not
supply a mixed CH2 seed, the ordered switch period, or a same-surface rational
H1 map. Likewise no Floer category, RDIC state or original object-per-dimension
operation has been inferred. What is supplied is a concrete algebraic
receiver for the retained integral degree-two descent mechanism under fully
specified Riemann-form and marking guards.
