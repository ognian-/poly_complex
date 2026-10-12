# Actual special divisors and an integral polarization retraction

Candidate written proof for independent reconstruction. The receiver is the
fixed genus-five curve C: y²=x¹¹−1, its Jacobian A and its canonical principal
polarization Θ. The point at infinity fixes j:C→A. Differences of algebraic
cycles are allowed throughout; no effectivity claim is made. These statements
give H2 correspondences, not H1 maps or exceptional Hodge classes.

## 1. Four new special-fibre directions have actual divisor recipes

At the good reduction over F3 let π be the actual Frobenius endomorphism of A,
induced by (x,y)↦(x³,y³) on the curve. Its Rosati adjoint is V=3π⁻¹, the
actual Verschiebung. The accepted characteristic polynomial is

    P(X)=X¹⁰+24X⁵+243.

It is irreducible (checked exactly). Its ten distinct roots imply that the
centralizer of π on rational Tate H1 has dimension ten. The Tate
endomorphism theorem therefore gives End⁰_F3(A)=Q(π). This argument is over
Q_l, l≠3; the displayed rational companion is not an integral crystalline
marking. Rosati sends π to V, so its fixed field is L=Q(t), t=π+V.

The relation π⁵+V⁵=−24 gives

    q(t)=t⁵−15t³+45t+24=0.                          (1)

This polynomial is Eisenstein at 3, hence irreducible of degree five. The
rational F3 Néron–Severi space has dimension five and identifies with L under
the principal-polarization injection D↦λ_Θ⁻¹λ_D. This also follows from the
already accepted five-dimensional F3 Tate divisor space; no geometric
rank25 space is being identified with it.

Define five actual line-bundle/divisor classes over F3:

    D0=Θ,
    Dj=(1+πʲ)^*Θ−(1+3ʲ)Θ,       j=1,2,3,4.          (2)

Their Rosati elements are 1 and πʲ+Vʲ, since π†π=3 and pullback of a
polarization is f†f. Their expressions in t are

    1, t, t²−6, t³−9t, t⁴−12t²+18.                 (3)

The coefficient matrix against 1,t,t²,t³,t⁴ has determinant one. These are
explicit graph/pullback constructions of algebraic divisor classes, even
though equations for a theta divisor in projective coordinates are not
expanded. Frobenius fixes every class (2), so each is defined over F3.

There is also an integral conclusion at 3. An Eisenstein root t is a
uniformizer in the totally ramified extension L⊗Q3. Its ring of integers is
Z3[t]: writing an element in the power basis, the five term valuations are
distinct modulo five, so integrality forces all coefficients into Z3.
Every element of End(A) is integral over Z, hence the principal-polarization
injection sends NS_F3(A)⊗Z3 into this maximal order. The actual classes (2)
already contain its basis (3). Consequently they generate NS_F3(A)⊗Z3.
No assertion about saturation inside a full integral crystalline H2 lattice
is needed or inferred. The discriminant of q has 3-adic valuation four,
an independent consistency check for this tame degree-five extension.

The characteristic-zero liftable NS_Q span has the accepted order-five
Galois action with fixed rank one, spanned by Θ. Its intersection with the
F3-fixed special divisor space is therefore QΘ. Thus D1,…,D4 give four
independent classes modulo that fixed liftable span. They do not lift as
divisor classes on this fixed characteristic-zero A. They can only be
transported to another lift after an additional geometric construction.
The other sixteen new geometric directions over F243 are not constructed
by (2).

## 2. A different actual curve removes the prime-five denominator

Work over Q(ζ11), or over F243 for the good reduction; the automorphism
ζ:(x,y)↦(ζ11 x,y) and its induced automorphism of A are defined there. For
1≤k≤10 let f_k=1+ζᵏ as an endomorphism of A. The algebraic integer
1+ζᵏ is a cyclotomic unit, with norm Φ11(−1)=1, so f_k is an actual
automorphism. It need not preserve Θ.

The polarization satisfies f_k†f_k=2+ζᵏ+ζ⁻ᵏ. On the real CM field,
Tr(ζᵏ+ζ⁻ᵏ)=−1. The curve-polarization intersection formula therefore gives

    Θ·j(C)=5,
    Θ·(f_k)_*j(C)=Tr_(Q(ζ+ζ⁻¹)/Q)(f_k†f_k)=9.       (4)

This formula can alternatively be computed by pulling Θ back along f_k
and using the Abel–Jacobi cup pairing. It holds integrally and survives
good reduction. The kernel-degree mechanism in 2610.06518, Proposition
`degreeBound`, has a valid characteristic-zero instance here: f_k has
degree one, full rank ten and squared Weil norm18. Degree alone does not
control the polarization degree9 or identify the retained kernel.

For any integers a,b with 5a+9b=1 define the integral signed curve

    Z_(k,a,b)=a*j(C)+b*(f_k)_*j(C) in CH⁴(A).         (5)

The simplest pair is (a,b)=(2,−1); a changed pair is (−7,4). Equation (4)
gives Θ·Z=1. For the actual elliptic curve E with origin e, set

    Γ_Z=Z×{e} in CH⁵(A×E),
    Δ=E×Θ in CH¹(E×A).

Both correspondences preserve H2. They act as

    Γ_Z*(v)=(∫_Z v)[e],        Δ*([e])=θ.

Thus Γ_Z*Δ*=Id, and P_Z=Δ*Γ_Z* is an integral rank-one idempotent with
image Zθ on integral singular H2 in characteristic zero, and on the
corresponding coefficient-correct cohomology realizations after good
reduction. In fact the middle composition is the degree-one class
[E×{e}] on E, so its idempotence also follows by actual Chow
correspondence composition. No factorial or division by five is used.

The old pair j(C),Θ still has composition5 and its fixed projector N/5
still has a literal denominator five. We have changed the curve functional,
as permitted by the successor question. The new projector is integral at
five and at every other coefficient prime; it need not equal N/5 over Q.
All geometric field-of-definition data remain: f_k is not asserted defined
over F3. Galois sends k to3k modulo11, with orbit length five. Averaging
these projectors over that orbit without division preserves an integral
correspondence but multiplies its action on θ by five. This construction
alone does not descend an integral retraction to F3.

## 3. Parallel choices are still visible

For two choices Z,Z′ of degree one, P_ZP_Z′=P_Z′ and P_Z′P_Z=P_Z. The
difference satisfies (P_Z−P_Z′)²=0. Distinct curve functionals give distinct
kernel complements although their image and rank coincide. The exact
45-coordinate exterior model checks distinct choices explicitly. It is a
model in a retained polarization trace lattice, not a claimed universal
geometric marking at every prime. The algebraic proof above establishes
integrality independently of that model.

On the F3 divisor basis (2), the original curve functional has values
(5,0,0,0,0), as Newton identities for q verify. The new Z-functional may
have different values on the special directions; computing that mixed
CM/Frobenius lattice requires an actual common marking and remains an
explicit next comparison. The newly constructed curves and special
divisors do not identify the earlier elliptic H1 source with CM11.

## Source and hostile boundaries

Inputs are the accepted actual CM automorphism/polarization, Frobenius and
specialization results, together with Milne's Abelian Varieties §§12,15–19
(endomorphisms, Rosati and pairing) and Jacobian Varieties §6 (Abel curve
polarization). New work is the explicit recipes (2),(5), local maximal-order
argument and composed projector. The September quaternion rank-five
Rosati mechanism 2609.17330 has a dimension-two quaternion receiver; it
does not prove (1)–(3), despite the coincident rank five. Its source was
inspected as a hostile cross-paper comparison.

Reject (a,b)=(1,0) as a unit retraction; reject k=0, which changes f to[2];
reject an F3 field label for a single ζ-dependent cycle; retain signed
effectivity and the distinct projector kernels. Neither the rank-five
special divisor lattice nor this polarization summand closes global Hodge,
producer-span or original object-per-dimension completion tests.
