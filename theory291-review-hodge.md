# Theory291 independent skeptical review — Hodge gauges and native cycles

Reviewer role: independent skeptical/source reader after the fresh blind
freeze. Publication authority remains with the main agent.
automatic_promotions=0. This review found one material sign correction
and one numerator transcription error; both were corrected in the producer
artifacts before this verdict.

Verdict: the corrected full24 normalization, rank-two native rational cycle
plane, its smooth finite-cover transport, and the two specified marked-period
formulas survive the checks below. Source-scoped input remains explicitly
source-scoped; neither this review nor agreement promotes anything automatically.

## 1. Corrections found, with independent evidence

Theory288-hodge.md defines the inherited projective form as **minus** the
standard homogeneous form. On x1=1 the standard form is
-dx0 dx2 dx3 dx4 dx5; changing to the inherited order
(x0,x3,x4,x2,x5) takes two transpositions and retains that minus sign.
Villaflor Loyola's intro.tex uses the standard form. Thus the unchanged
source formula with coefficient -1/4 must become +1/4 when expressed
using the inherited Omega. The corrected identities are

    e[Z]=-256*i*(xi^3*h_plus+xi*h_minus),
    integral_(eZ) Res(m2 Omega/F_0^3)/(2*pi*i)^2
            =-i*a^3*b^3/256.

The Gram matrix is quadratic in the class and does not change. The compact
period calculation already used the inherited chart form and must NOT be
negated. The producer added an explicit orientation adapter and hostile test.

Separately, the printed numerator for b8-b9 omitted x4^2. The actual
basis entries are (3,1,(2,2,2,10)) and (3,1,(2,10,2,2)), so the correct
numerator is

    x0^2*x1^2*x3^2*x4^2*x2*x5*(x4^8-x1^8).

Its ordinary degree is18 and its lowest R-weight is6. Without the missing
factor the printed expression had degree16 and could not define the stated
pole-three projective residue. The code's original matrix data did not have
that transcription error.

## 2. Independent full24 gauge reconstruction

I assembled a single 24-by-24 P and normalized A from the eight submitted
blocks, then checked the actual full input M, not merely each block's reported
eigenvalues:

    M P+P'-P A = 0,
    residue_(T=2) A = C,
    det P=16*(T-2)^32.

All off-block entries of M vanish for the declared character decomposition.
Deleting P' leaves 62 nonzero entries, so the computation does use the
connection gauge law rather than similarity.

Independently of the producer's Jordan routine, the full residue satisfies

    C(C-1/4)(C-1/2)(C-3/4)=0.

This polynomial is squarefree, proving semisimplicity. Direct eigenspace
dimensions are (4,6,8,6), totaling 24. There is no residual nilpotent part.
The rational normalizer also retains a separate hostile logarithmic system
whose old diagonal residue becomes a nonzero square-zero canonical residue;
there is no universal raw-residue shortcut.

The analytic argument is valid: for A=C/x+B(x), the recurrence for the
normalizing holomorphic H is
(n+ad_C)H_n=-sum B_k H_(n-1-k). Each denominator has absolute value at
least n-3/4, and its inverse is at most 4/n. A convergent scalar
majorant for B then bounds the solution by an analytic exponential.
Only after this reduction is horizontal monodromy conjugate to
exp(-2*pi*i*C). Its exact order is4. On x=R^8 h(R), h a nonvanishing
holomorphic unit, h^-C and the integral-exponent meromorphic gauge
R^-8C give the claimed trivial connection. Holomorphic horizontal framing
here means the corresponding canonical extension, not the original
unmodified meromorphic lattice. No limiting Hodge filtration follows.

## 3. Independent native factor/projector/intersection audit

I reconstructed the six f/g factors directly from the displayed U,V and
geometric series and differentiated them anew. Coefficient reduction over
Q in a^4-c,b^4-c,c^2+T^2-4 gives the literal F identity. The determinant
has 36 monomials. A separate 512-element character sum, reduced using
zeta8^4=-1, retains exactly four and gives

    P_e=-1024*i*c*(a^3*b^3*(m1+m3)+a*b*(m2+m4)).

Including Omega shifts each scaled-coordinate exponent by one. Omitting
all four shifts incorrectly retains ZERO determinant terms, an especially
strong false-negative hostile control.

At T=0,c=-2, I computed socle coefficients by sparse monomial convolution,
not the submitted socle_coefficient function. In the ordered pair
(P_e,rho_q^*P_e) the resulting matrix is

    [[-67108864,0],[0,-67108864]] = -2^26 I2.

The independent source read gives det Hess(F_0)=56^6*s; hence the
intersection factor is -7^6/(8*56^6)=-1/8^7. It yields exactly 32 I2.
The source period factor is 7^6/(2*56^6)=1/(2*8^6), followed by the
orientation minus described above. These constants were not inferred
from a desired rank. Gram determinant 1024 proves rational independence.

## 4. Geometric and transport guards

The regular-sequence argument is sound: quotienting by the two monic
quadratics gives a free rank 4 module over the four-variable polynomial
ring; the remaining nonzero diagonal quartic is then a nonzerodivisor.
Its four coefficients never vanish on T^2+c^2=4. The associated quartic
surface Y and its coordinate hyperplane sections are smooth and integral.
Odd valuation at the x0 section distinguishes the first radicand; odd
valuation at the x1 section distinguishes the second. These two independent
square classes give a degree-four generic field extension. Freeness
injects the coordinate algebra into that field and proves reduced
integrality. Positive depth of the complete-intersection graded quotient
gives saturation. Smoothness of Z itself is unnecessary and was not assumed.

Over the parameter curve, the successive monic presentations are finite
free of rank 16 over the polynomial base in x1,x3,x4, proving flatness.
The ambient hypersurface family is smooth proper away from T=+-2.
Thus the actual relative fundamental cycles, and their fixed automorphic
rational combinations, give flat Betti classes. Each component
b=xi*a, a^8=4-T^2 is connected and reaches both the Fermat basepoint
and the prescribed punctured R-neighborhood. A special-fibre witness is
therefore transported by an actual family, not by a variational conjecture.

At Fermat, each surviving monomial has exponents between 0 and 6 and total
degree 18. Its full Fermat diagonal character determines the unique pole-three
graded primitive piece, hence Hodge type(2,2). This justifies removing the
source formula's Hodge projection at that basepoint. The submitted exact
GM identities prove both h_plus and h_minus flat. Equality at that
basepoint therefore proves the corrected full-class identity along the
connected cover; one must not simply discard the source Hodge projection
at arbitrary T without this argument.

## 5. Marked-period constants checked separately

After the numerator correction, the plus/minus compact-chart weights are
6 and 10. Including volume weight 8 and pole-three denominator weight 24
gives R^-10 and R^-6. The inherited chart scalar factors are
-1/(4 beta) and -1/(4 beta^3). The closed-tube Euler identity gives
the pole-three coefficients m(m-8)/128, namely -3/32 and 5/32.
Thus the leading constants are respectively 3P_plus/(128 beta) and
-5P_minus/(128 beta^3). The exact flat-line differential equations then
force T R^-10 and T R^-6; T(0)=2 divides those constants by two.
This verifies the stated formulas with denominators 256, retaining the
inherited compact marking, branch, and nonzero P_plus/P_minus.

The result supplies these two periods only. It neither computes a whole
period matrix nor identifies the formerly excluded W with the algebraic
plane. A nondegenerate pairing between different planes is not equality.

## 6. Source and authority boundaries

The mirrored 1812.03964v5/source.tar was read through archive stdout,
without extraction into or mutation of the corpus. Verified SHA256 pins
for the archive, intro.tex and s4.tex are in the JSON companion.
Imported statements are only the CI class/period formula and additive
intersection corollary under their actual ideal and smooth-ambient guards.
No whole-paper proof, full upstream formal rebuild, or Lean verification
is claimed.

For assembly the genuine new producer pair may be used **on its own
rational image**, with intersection-coordinate matrix 32 I2. Pairings with
this pair alone do not show that an arbitrary target lies in that image.
The missing Theory284 same-object projected-boundary producer map remains
missing. The e-projected generators are rational signed cycles, not asserted
effective or integral generators of the full Hodge lattice.

Explicitly, set A=e[Z], B=rho_q^*e[Z], let Phi(u,v)=uA+vB, and define
O(alpha)=(alpha.A,alpha.B). Then O Phi=32 I2. On im(Phi), the inverse
coordinate reconstruction is Phi O/32. For a class outside that image,
Phi O/32 is only its component detected by this pair, not an equality
certificate. This is a genuine native producer/observer assembly on the
new plane, wholly distinct from the missing Theory284 target map.
