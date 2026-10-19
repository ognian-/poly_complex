# Independent review of the ambient Pham splitting and arithmetic transfers

Status: the mathematical assertions pass. A precise representative convention
for the integral over the simplex D is required in the final exposition, as
explained below. This review does not promote records or establish novelty.

## Integral carrier and normalization

I read the published Degtyarev–Shimada text, §2, Theorems2.1–2.2, against the
pinned artifact. Its actual simplex, orientation, and product of
`(1-gamma_j^-1)` agree with the proposed construction. For dimension four the
source's four minus signs preserve the ordinary simplex orientation. Each
boundary face is fixed by its corresponding gamma_j, so the difference product
is closed over Z. Its affine-to-projective image remains integral; no
isomorphism with the entire primitive integral lattice is needed.

The map `z2=eta*x2,z5=eta*x5` is an actual complex projective isomorphism and
therefore preserves the integral topological lattice. For a residue monomial,
the coordinate change contributes `eta^(-alpha2-alpha5)`, including the
Jacobian from Omega. The affine substitution has total factor
`eta^(24-alpha0)` and a minus from `(1-g)^3=-(g-1)^3`.

I independently differentiated the Euler contraction. For A=sum(alpha1:5)/8,
the reduction from pole three to pole one is `(A-1)(A-2)/2`. On g=1,
`Theta/8` restricts to `dt1...dt4/(8*t5^7)`. Substitution `u_j=t_j^8`
therefore gives the factor `8^-5` in the Dirichlet integral. Combining the
pole factor with `Gamma(A)` gives `1/(2 Gamma(A-2))`, and
`A-2=1-alpha0/8`. Reflection and division by `(2*pi*i)^2` give exactly the
proposed formula(3), with denominator `8^6` and the stated sign.

The caveat is that D is not closed: its displayed integral must refer to the
chosen reduced simple-pole representative. One cannot drop an exact form and
claim arbitrary chain integrals remain equal. The comparison is valid on the
closed Pham chain after applying all differences, where exact terms integrate
to zero. This supplies the intended proof and leaves all formulas unchanged.

Villaflor Loyola's pinned §3, Remark3.1 explicitly uses normalized periods
`(2*pi*i)^-2 integral` to characterize the integral class. The current Q is
already the primitive class polynomial, rather than the raw CI determinant.
I verified this role against the inherited Theory436 proof. As an independent
constant control, direct differentiation of a paired plane gives three
Jacobian blocks `-8 sum b^k z_even^(k-1) z_odd^(7-k)`; the source class factor
`-1/4` yields exactly the claimed coefficient128. The resulting Fourier
intersection agrees with the published Degtyarev–Shimada sign, including
changed nonzero and zero examples.

## The unit minor is an integral statement

Duplication gives
`Gamma(1/8)Gamma(5/8)=2^(3/4)sqrt(pi)Gamma(1/4)` and
`Gamma(3/8)Gamma(7/8)=2^(1/4)sqrt(pi)Gamma(3/4)`.
Squaring and using `Gamma(1/4)Gamma(3/4)=sqrt(2)*pi` proves the two displayed
Gamma products. Their constants have not been fitted to a desired Smith form.

The independent program starts with the literal eight-term polynomial Q,
extracts its exponents, and evaluates the unreduced period formula in the
cyclotomic field of order16. It obtains the 8 by8 identity pairing with the
specified actual Pham cycles. Changed phases and an independently constructed
paired-plane control also agree. The finite program checks the algebra after
the analytic identities; it does not substitute for the integral-carrier proof.

For any integral cohomology class in the rational span of the b's, pairing
with these eight integral cycles gives its eight rational coefficients, hence
makes them integers. This proves ambient saturation of this rank-eight span.
The Gram1024I8 is fully compatible with primitivity: the integral dual cycles
need not lie in the same rational span. The claimed integral retraction is a
map of abelian groups, not an orthogonal decomposition of integral lattices.
The hostile class b000/2 has period1/2 on Psi000, so its even norm and integer
pairings against the narrower Aoki algebraic lattice are insufficient.

## Arithmetic action and descent

The scheme identity for conjugating sqrt(2) was checked directly: scaling
x2 and x5 by zeta multiplies Q1 by i, changes Q2 to minus its conjugate, and
fixes Q3. Since this is invertible, it commutes with coordinate-product
saturation. Thus the action comes from actual conjugated cycle equations.
The independent computation reconstructs all four integer matrices from the
literal residue polynomials, verifies their group law and isometry property,
and recovers all five subgroup transfer indices `1,4,16,4,4`.

The fixed lattice and transfers do not by themselves prove that individual
surface schemes descend. Proper pushforward over a finite field extension,
followed by separable base change, is the orbit sum; its explicit factor1/2
therefore gives rational cycles over Q for the two invariant generators.
The argument asserts no converse for integral Chow descent and no statement
that every Q-defined integral cycle has even coordinates. It also keeps this
arithmetic action on explicitly conjugated algebraic classes separate from
coefficient extension of a rational Betti representation.

## Conclusion and remaining authority boundaries

Accept the rank-eight ambient saturation and actual rational transfer-descent
claims once the simplex representative sentence is retained in the root
admission/final proof. No further mathematical blocker was found. The complete
rank36 algebraic lattice, full integral Hodge lattice, explicit field descent
of each individual component, and exhaustive prior-art comparison remain
outside this theorem. Neither the plane primitivity theorem nor an integral
polynomial coefficient lattice was substituted for these claims.
