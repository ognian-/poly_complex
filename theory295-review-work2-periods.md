# Theory295 independent review: integral retraction and compact periods

Advisory review of the pre-integration files pinned in the companion JSON,
against baseline `c4996fefc4a6a92a3be6655652651d16dc997d08`.
Only this review packet is edited. `automatic_promotions = 0`.
Scope: the Work2 reduction, its actual Cartesian products and integral
retraction; the compact-period orientation and integral-generation guard.
Determining the class of T and constructing integral A,B,C,D coordinates
are expressly outside this review.

## Verdict

No mathematical contradiction found in either claim as currently qualified.
The Work2 retraction works integrally on higher-Chow groups; its previous
generic attribution should be replaced by the precise sources below.
The period sign, phase, factorial and Gamma denominator agree with the
stated convention. The explicit-delta integral-generator comparison remains
unproved, exactly as the current period note warns. Neither the numerical
companions nor the cited module presentation remove that guard.

## Work2: reconstruction from the actual products

Theory293 constructs B in cube degree 2, with dB=Z+D eta, and literally
F=2B+D C. Its constant curve correction C_L(-1,-1) is L times the field
graph C, not merely homologous to it. Theory294's field graph has second
coordinate (t+1)^2/(t-1)^2: the first faces have excluded value 1, the
second zero face is t=-1 with multiplicity 2, and the second pole occurs
at excluded t=1. Thus dC=-2eta in the stated cubical orientation.

Every new product uses a field factor. Face intersections are products of
the already admissible face intersections; codimensions add. Degeneracy
is preserved by concatenation. This uses the actual normalized native
chains, including their inherited exceptional/vertical face treatment,
not an unrestricted intersection of two cycles on X.

Retaining the coordinate order, the independent Leibniz calculation is

    d(B C)=Z C+D eta C-2B eta,
    -d(B C)+D(C eta+eta C)=2B eta+D C eta-Z C=W,
    d(C eta+eta C)=-2eta eta+2eta eta=0,
    d(-C C)=2eta C+2C eta=2T.

No factor interchange or rational division occurs. These have the right
types: T is in z^2(pt,3), W in z^3(X,3), and their displayed bounding
chains have cube degree 4. The free-chain audit checks these identities,
not native admissibility or the existence of the Gysin operation.

Let p:X->pt and define on integral higher-Chow groups

    s: CH^2(pt,3) -> CH^3(X,3),  s(t)=[D] cup p^*t,
    r: CH^3(X,3) -> CH^2(pt,3),  r(a)=p_*([E_x] cup a).

Multiplication by E_x first raises codimension to 4, then p_* drops it by
dim(X)=2. Associativity and the integral projection formula give

    r(s(t))=p_*([E_x] cup [D]) cup t=deg(E_x.D)t=t.

Locally at p_x=[1:0:0], use y,z and blowup chart z=ty. The only diagonal
line through p_x is y+z=0. Its strict transform is t=-1, while E_x is
y=0: the intersection is one transverse C-point. The other two diagonal
lines miss p_x. This also verifies the Picard computation
E_x.(3H-E_x-E_y-E_z)=1 without a sign ambiguity from E_x^2=-1.
Consequently s is split injective and [W]=s([T]); their orders are equal
and divide 2, with order 1 still possible. This is a group-level retraction,
not an everywhere-defined intersection chain map. It does not decide T.

Precise integral source: [Fu–Nguyen, *Orbifold Products for Higher K-Theory
and Motivic Cohomology*, Documenta Mathematica 24 (2019), §2.2,
pp.1777–1778](https://ems.press/content/serial-article-files/26493).
The section describes smooth pullback and products. Remark 2.4 and the
proof of Proposition 2.5 explicitly retain integral coefficients for
ordinary intersection compatibility and the projection formula, despite
the paper's global rational convention. These are the needed statements;
no orbifold or Riemann–Roch rationalization enters our deduction.

The model bridge is [Levine, *Bloch's higher Chow groups revisited*,
Astérisque 226 (1994), Theorem 4.7, p.296, and §5](https://www.numdam.org/article/AST_1994__226__235_0.pdf):
the simplicial/cubical comparison is integral, as is the exterior-product
construction. Caution: its Theorem 5.2 is stated rationally and cannot by
itself justify this torsion retraction. The divisor factors have cube
degree zero, so the product-reversal convention discussed there introduces
no sign in s or r.
An alternative integral Cartier description is [Bae–Schmitt,
arXiv:2107.09192v1, Appendix A, pp.62–63, Definition A.1 and Lemma A.2](https://arxiv.org/pdf/2107.09192v1):
that appendix explicitly starts with Z coefficients and supplies the
regular-embedding Gysin operation and its Cartier-divisor identity.

## Periods: orientation and source boundary

On x5=1 the standard projective volume form is -dx0...dx4. Rotation
x2=eta*y2 therefore contributes -eta^alpha2, including the differential
dx2. For Q=sum yj^8 the Gelfand–Leray form determined by
dQ wedge GL = product(yj^(alpha_j-1)) dy0...dy4 is positive in the
orientation dy0...dy3 on the positive simplex: moving dy4 past four
differentials has sign +1.

Set a_j=alpha_j/8 and A=sum_(j<5) a_j. The substitutions v_j=yj^8 give
the simplex integral

    I(lambda)=8^-5 lambda^(A-1) product_(j<5) Gamma(a_j)/Gamma(A).

For the positive tube and radial transport, the order-k residue is
I^(k-1)(1)/(k-1)!. Its scalar is therefore
product Gamma(a_j)/(8^5 Gamma(k) Gamma(A-k+1)). Since A=k-alpha5/8,
the last Gamma argument is 1-alpha5/8. Deck translation of the form has
character zeta^alpha_j, giving the five factors 1-zeta^alpha_j.
This reconstructs all factors in formula (1), including its initial minus.
Replacing Omega_std by the inherited -Omega_std reverses the sign;
a factorial-normalized residue basis requires its separate conversion.
The independent mathematical calculation, not the symbolic character
enumerator, supplies this orientation authority.

[Looijenga, arXiv:1005.1733v1, §2, pp.3–5, Proposition 2.1 and
Corollary 2.2](https://arxiv.org/pdf/1005.1733v1) identifies the affine
integral module and the projective primitive **homology** quotient, with
coordinate norms and the additional product norm. The source distinguishes
primitive homology from primitive cohomology; that distinction must survive
any later lattice comparison. Its affine equation is sum z_i^d=-1;
the proof of Proposition 2.1 explicitly allows rotation from Pham's +1
model. Such rotation preserves the module presentation, but does not fix
our residue phase or cycle orientation automatically.

The cited statements name a generator e_n; they do not identify the
currently written simplex/deck-difference delta with that generator.
All displayed character periods are nonzero. Together with the source's
one-dimensional character spaces, this proves rational spanning of the
14707-dimensional primitive sector. It does not prove integral generation:
a finite-index submodule has exactly the same complex character support.
Nor does a group-ring presentation by itself give a basis or saturation
index. The existing explicit-delta comparison guard is therefore necessary
and correctly retained. No A,B,C,D integral coordinates or saturated
rank-four lattice have been certified by this review.

## Checks and closure

Read-only calls to `theory295_work2.audit()` and
`theory295_periods.audit()` both passed in the audited runtime. The latter
returned affine rank 16807, primitive rank 14707, kernel rank 2100, and
pole counts 21,2667,9331,2667,21. No numeric Gamma fitting, T detector,
moving algorithm, native geometry replay, or integral lattice algorithm
was performed. Source PDFs were read in the browser only; no corpus or
mirror file was downloaded or changed. Local input digests and precise
source anchors are recorded in the JSON; no uncomputed PDF digest is
claimed. Main integration retains sole authority to amend the math notes.
