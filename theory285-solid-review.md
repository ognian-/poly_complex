# Theory285 solid — independent hostile reconstruction

Reviewer: the Hodge/cycles agent, not the native packet author. Advisory
acceptance within the printed receiver and coefficient guards; main alone
admits. `automatic_promotions=0`. The reviewed proof/code digests are in
the companion review JSON. No author artifact was edited.

## New coefficient field and native primitive

The potentially dangerous step is NOT separability averaging by itself.
For O=Z[omega], pi=1−omega, the determinant Norm(pi)=4 gives exactly
|O/pi^N|=4^N. Its fixed 2-adic embedding maps onto Z2/pi^N because integers
already surject, so equal cardinalities make this an isomorphism. This
does prove O[1/pi]∩Z2=O, not merely a dense subring claim. Taking the union
of finite principal-part quotients gives O[1/pi]/O≅Q2/Z2. Coefficientwise
lifts retain the one common lower t-bound. The localization intersection
L∩T_pi=k1 follows by localizing the exact sum/intersection sequence after
the separate G_pi cofinality argument; it is not inferred from a field
embedding that has yet to be constructed.

I reconstructed the two-object cochain calculation against the actual
Theory284 mapping table, counit, compactness addendum and Theory282
separability retract. The induced coefficient generator is regular rank2
over k, so its k1 endomorphism cohomology is k1; its counit restricts to
the same R_k tensor_k L counit. This is the needed native realization,
not just an abstract matrix algebra with matching groups.

For the decisive cochain, M_g=gP_omega+sigma(g)P_pi, so b−a=gP_omega.
At 2, sigma(g) is coefficientwise integral because only omega has been
inverted on the conjugate branch, and omega is a 2-adic unit. The
projectors are integral because 2omega−1 is a unit. At odd primes the
entire dyadic matrix M_g is integral. These assertions retain a common
finite lower t-bound and permit coefficientwise unbounded 2-denominators;
neither uniform denominators nor analytic convergence is smuggled in.

The row annihilates the P_pi branch and the rational component multiplies
the column by −g. The signed Leibniz identity consequently produces the
claimed native product, with the correct negative first product term.
It extends through CENTRAL denominators in C1, whose Psi images are
the supplied k1 scalars. Thus it genuinely embeds T_pi into the supplied
centralizer, and the stated formal inverse stays inside that field.
A separate SymPy rational-polynomial implementation (not the author's
Quad or matrix kernel) verified the projector/outer-product/primitive
identities for five coefficients. This is a finite control, not execution
of the native category or a replacement for the integrality proof.

## Algebraic-root valuation bound and nonzero I²

I checked the new affine-bound lemma, which is the key infinite-series
step. After t-poles and L-denominators are cleared, P has integral series
coefficients and a separable equation gives finite r=ord_t(P_y(t,x)).
For truncation N>=r+2, Taylor expansion makes P(t,a) divisible by t^(N+r),
and ord_t(P_y(t,a))=r. The coefficients A0,B,C_i therefore have a UNIFORM
valuation bound because a is a finite polynomial. The nonlinear shift
N(i−1)−r is at least i, so every coefficient of z_n except B0 z_n uses
only smaller indices. Choosing M>=2C yields the printed inductive bound
−M(n+1) for the linear, nonlinear and constant terms. This proof does not
rely on an unproved nonarchimedean convergence assertion or on finite
coefficient sampling. Restoring the finite pole/truncation shifts leaves
an affine bound. Hence the quadratic-negative valuations of g contradict
algebraicity over L, not merely membership in L.

The conjugation argument is also correctly guarded. g,s both lie in
T(omega), which is quadratic over T by L∩T=k and omega notin k. Its
involution preserves k1. Algebraicity of s over k1 would therefore imply
algebraicity of g over k1⊂L, contradicting the lemma. Although s is itself
in L, it is transcendental over k1 and k. The inherited centralizer
lemma applies to ANY scalar transcendental over k, not only a chosen
constant 2-adic; its polynomial-flatness proof was rechecked.

Finally let A=ePhi(a), B=ePhi(b), U=(1−e)Phi(a), V=(1−e)Phi(b).
The diagonal/off-diagonal grading gives [A,B]=−[U,V], since Phi(a),Phi(b)
commute in the actual T field. A direct expansion gives

    [A+omega B,A+pi B]=(pi−omega)[A,B]
                      =(2omega−1)[U,V].

Both U,V lie in I by the scalar quotient and the off-diagonal relation.
The left side is nonzero by the checked transcendence/centralizer argument
and nonscalarity of Psi(g). Thus the actual I² is nonzero. The scalar
factor is legitimate because I is the two-sided ideal already proved in
Theory284. It does NOT show I1² nonzero: U,V are not claimed supplied-F
linear. Nor does it show I idempotent, nonnilpotent or classify units.

## Disposition and reopening conditions

No mathematical defect found in the written new argument. Recommend
admitting the guarded T_pi embedding, specified supplied-linear nonscalar
unit, actual nonzero I² witness and failure of averaging multiplicativity
on all of T. Acceptance relies on the previously admitted strict native
model and its guarded duality, not a fresh unguarded source extension.
Reopen upon a changed native composition/counit, failure of the conjugate
integral branch, or changed coefficient receiver. Mere agreement of finite
matrices would not suffice if any of those dependencies changed.
