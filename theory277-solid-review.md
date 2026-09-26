# Theory277 — independent review of native arithmetic jets

ADVISORY receiver-local review at baseline
`c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5`; `automatic_promotions=0`.
The reviewer is distinct from the solid author. Reviewed proof SHA-256:
`a9eebfbf27830f7b8bdf14402cfa400b4e2e13d6a4ef38786ab350dd8f3d6592`.
No author file, authoritative record, source mirror, or old evidence changed.

## Verdict and dependency boundary

Accept the stated guarded claims: native repeated-factor jets and explicit
resolution comparisons; exact coherent nilpotence and nonsplit filtration;
the all-polynomial primitive-content rationality criterion; the full derived
equivariant mapping formula; and the post-Q split-primary decomposition.
No blocking mathematical defect or required revision was found.

This does not reprove the whole solid foundation. The necessary local inputs
were inspected in Theory273 Sections 2-4, Theory274 Section 2, Theory275's
native scalar/product construction, and Theory276's cotensor construction
and independent review. In particular G is compact in N, H is compact in K,
Q is the actual exact reflector, Gamma_C is exact, and a compact Q-acyclic
object is finite R-cellular with perfect C-sections. None of these is replaced
by the false assertion that ordinary sections are conservative on N.

## 1. Integral coefficient algebra and both actual chain homotopies

Write p=a-bz, alpha*a+beta*b=1 and u0=alpha*z+beta. Direct expansion gives
b*u0=1-alpha*p. Multiplying the finite geometric series by this identity
gives 1-b*v=(alpha*p)^r exactly in Z[z]. Thus b is invertible modulo p^r.
The maps epsilon->p and z->(a-epsilon)/b are inverse ring maps, proving
Z[z]/p^r = Z[1/b][epsilon]/epsilon^r with the printed basis.

The source's general unit-lifting fact agrees with
[Stacks Lemma 10.32.4](https://stacks.math.columbia.edu/tag/0AMG), checked
2026-09-26. The direct finite identity above suffices here; no native theorem
is attributed to that general lemma.

For the author's T->P map, substitution u=v turns 1-bu into alpha^r*p^r,
so F0*d=p^r*F_-1. Conversely substitution z=(a-epsilon)u turns p into
a*d+b*u*epsilon. Every epsilon coefficient below r in p^r*f has a factor d,
proving the claimed integral G_-1 map. The augmentations really are inverse
coefficient-algebra maps, so the two degree-zero composite differences lie
in the respective principal kernels (p^r) and (d). Division gives h and k
over Z, not only over Q. Differential injectivity then gives the
degree-minus-one homotopy identities as well.

Every image of a free basis monomial has finite support. Transposing gives
row-finite maps of actual solid products and homotopies. Integer coefficients
cannot create an unbounded negative t-pole, so subsequent localization is
legitimate. This establishes a native comparison before taking sections.

## 2. Dual Jordan orientation and coherent nonsplitting

Multiplication by epsilon on the coefficient basis sends epsilon^j to
epsilon^(j+1); its transpose sends (x0,...,x_(r-1)) to
(x1,...,x_(r-1),0). This is the printed upper Jordan shift, not its transpose.
Consequently L=(aI-J_r)/b and p(L)=J_r. The needed 1/b acts via the actual
coefficient algebra, not a prohibited inversion on E.

The inherited nonzero W_ab makes J_r^(r-1) nonzero: its last-coordinate
inclusion followed by first-coordinate projection is id_W. The quotient
D_r->D_(r-1) dualizes to the first-(r-1)-coordinate inclusion; the remaining
quotient is the last-coordinate projection. An equivariant section would
satisfy J_r*s=0 but have last coordinate id_W. Its penultimate coordinate
equation contradicts this. This verifies genuine equivariant nonsplitting
without presuming indecomposability or computing the unknown endomorphism
algebra of W.

## 3. All-polynomial rationality, with a native obstruction at every prime

Finite cofiber formation commutes with the actual products in a stable
category. Thus reduction modulo ell gives the product of E/ell and its
coherent F_ell action. If the reduced polynomial has degree d, its leading
coefficient is a unit; recursion from d initial coordinates and the forcing
sequence gives a genuine product splitting, coordinate by coordinate using
finite formulas. Its fiber is (E/ell)^d. Localizing afterward gives
Z_P/ell=(R/ell)^d[1]. Degree zero correctly yields zero. If the reduced
polynomial is zero, the reduced map itself is zero, giving
G/ell directsum (G/ell)[1]. No product/localization exchange occurs.

The converse needs more than a finite recurrence sample. Suppose H/ell=0.
The already constructed compact object G/ell would be Q-acyclic and hence
finite R-cellular. Its section complex would be perfect over C. But exact
sections give M_ell=((F_ell[[t]])^N)[1/t] in degree zero. After derived
tensor with k_ell=C/ell=F_ell((t)), its degree-zero cohomology is M_ell
itself, which has arbitrarily large independent standard-coordinate
families. A perfect complex over a field cannot have this cohomology.
Therefore H/ell is nonzero for every prime, not only for ell=2.

It follows that W_P/ell vanishes exactly when the reduction of P is nonzero.
All such reductions are nonzero exactly when the integer coefficient content
is one. Inverting every prime is precisely ordinary derived rationality,
so the iff criterion is valid for every nonzero integer polynomial.
Rational zero is allowed; primitive constants and monic polynomials are
not counterfeit nonvanishing examples. The allowed scalar extension remains
C tensor_Z Q, not all of Q[[t]][1/t].

## 4. The derived mapping complex, not just its centralizer

The free polynomial-action resolution has differential on the nth copy
i_n*x -> i_(n+1)*x-i_n*T*x and augmentation i_n*x -> T^n*x. Its contracting
expressions involve finitely many summands for each input summand, so this
is a native resolution in the supplied algebraic category. Free-forgetful
adjunction gives the fiber of S*(-)-(-)*T on the underlying RHom complex.
The target rationality supplies rational scalars on that entire complex.

For jets, the two left/right nilpotent multiplications commute, and every
binomial term of total degree r+s-1 contains either J_r^r or J_s^s. Thus
the nilpotent part D has that bound. At different slopes the finite geometric
inverse of delta*I+D proves the whole fiber zero in every degree; it says
nothing about arbitrary underlying maps.

At one reduced slope, the rational commutator matrix has kernel dimension
min(r,s): the image of 1 in a map Q[x]/x^r -> Q[x]/x^s determines it.
Since the matrix is square, the cokernel has the same dimension. Rational
row and column reduction is valid after tensoring with the native mapping
complex M, yielding M^min directsum M^min[-1], noncanonically and additively.
The shift is correct: for r=s=1 the commutator is zero and its fiber is
M directsum M[-1]. This does not compute composition or assume M discrete.

## 5. Split-primary decomposition and integral hostile

The triangle Z_f->Z_fg->Z_g is the cofiber-of-composite triangle for the
actual commuting polynomial maps. After Q, distinct-slope connecting maps
and all splitting ambiguities vanish by the derived mapping computation.
Thus the filtration splits coherently and its specified factors are the
actual native jets. Rational CRT supplies compatible spectral projectors;
it is not used to assert integral CRT or invent the native factors.

For one nonzero jet, J^k times a polynomial with nonzero rational constant
term is nonzero when k<r: the latter factor is invertible and the former is
detected by a coordinate identity. Applying this on each split-primary
summand proves the claimed exact rational annihilator, retaining every
noninteger slope and multiplicity. Integer-root strata vanish after Q.

The hostile p=1-2z, q=4-3z has q=4p modulo5 and common root3. Its length-two
kernel has shift matrix [[3,3],[0,3]], whereas the separate kernels have
the scalar shift3. The nonzero nilpotent survives on the actual R/5 because
its sections are F_5((t)). Thus a pre-Q equivariant splitting is genuinely
excluded; it is not merely absent from a bounded search.

## 6. Independent finite checks and limits

`apoly/theory277_solid_review.py` imports no author or other repository code.
It uses SymPy's integer polynomial division and rational matrices to check
36 P-resolution and 72 T-resolution basis samples, both chain identities
and both degrees of each homotopy; 25 Sylvester ranks, nilpotence bounds and
finite inverses; 40 prime recurrence cases including three zero-reduction
branches; and the mod5 CRT collision. All pass. The author's 19 unit tests
also pass. Samples are one companion family, not independent training
examples or proofs of native/infinite statements.

No source mirror was read for this review, and no old proof was replayed
as a trust ritual. Necessary prerequisites were inspected as inputs to new
claims. No Lean verification or native-category execution is asserted.
Remaining debt is exactly the author's: nonsplit primitive higher-degree
nonvanishing, native endomorphism/composition algebra, further underlying
equivalences, t-dependent classification, and a specified geometric/perfectoid
descent receiver. All standing hard gates and the inherited E-exchange are
unchanged. Main adjudication alone may admit the reviewed claims.
