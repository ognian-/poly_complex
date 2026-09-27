# Theory289 — independent cross-lane review by the Hodge attacker

Advisory review, baseline `a67a2ee947b8f68c9070259f4c5ca86d0bc01d62`.
The reviewer authored the Hodge packet and does NOT independently certify
that packet here. Root alone adjudicates; `automatic_promotions=0`.
The independent objects reviewed here are spectral, solid/conormal, Mellin,
and the finite square-zero construction checker.

## 1. Spectral reconstruction: pass with a repaired wording guard

I reconstructed the coefficient formula directly from `B*B` in the free
group algebra, rather than using the author's coefficient generator.
The support of the two off-diagonal residuals is contained in `B(R+1)`;
their augmentation vanishes. Consequently their full finite sum leaves
`c^2 P`, even for the identity or a one-letter word. Its trace determines
the previously unknown scale. Conjugation by a CONSTANT scalar unitary
preserves this identity. The opposite products and word inversions are
correct in both off-diagonal entries.

The corrected scope distinguishes the full coefficient ball, which has
four height-c neighbors, from `B(R)`, which may omit some of them. This
was a wording defect, not a failure of peak recovery: w is always in the
candidate ball and is its unique height-4c maximum. I reported the issue
to root, who applied the correction before the final review pins.

The noise argument checks out. Hermitianization does not increase the
sum error `eta=m epsilon`. The top eigenvalue is at least `c^2-eta`,
so projection to the kernel of P proves the stated angle bound. The
off-diagonal residual has norm at most4c even at the identity, and the
additional diagonal term there costs at most `c^2 delta`. Thus
`epsilon+(8c+c^2)delta` is a valid, possibly nonoptimal score bound.
The trace error is at most `2 epsilon`; substituting l,u gives the claimed
observable sufficient gate without treating recovered scale as an upstream
operator-norm prior.

Independent exact probe: eight words (identity, every one-letter word,
two length-two words and a conjugate of a generator), two new scales
`3/7,7/4`, phase `(3+4i)/5`, and the unitary matrix
`[[3/5,4i/5],[4i/5,3/5]]`. All sixteen DIRECT group-ring `B*B`
coefficient constructions recovered the word and c squared. These exact
finite checks supplement the argument, not its universal quantifier.
Phase and variable/group-valued-frame nonidentifiability guards remain.

## 2. Actual noncentral conormal: substantive mathematical pass

The product check for rho uses the native split `um=b+a` and differentiates
it in its two DIFFERENT relative differential bimodules. The term
`(d_T ell)(um)` is moved only across the balanced MIDDLE tensor factor.
The outer actions are never silently identified. This proves a map from
the actual inherited A, not merely from a finite table model.

I checked the inverse

    q((sum a_i tensor_T b_i) tensor_H
      (sum c_j tensor_L d_j)) = sum a_i f(b_i c_j,d_j)

in all four respects. T-balancing uses `f(tz,d)=t f(z,d)`. L-balancing
has discrepancy `sum a_i b_i c_j f(ell,d_j)`, killed by the first kernel
condition. Middle H-balancing is literal. Right H-linearity has TWO
potential residuals; the first kernel condition kills one and the second
kernel condition kills the other. Neither cancellation uses centrality of
J. Its value on `d_T x tensor d_L y` is exactly f(x,y), giving both inverse
identities on the displayed generators. The resulting full
`I/I^2=U_T tensor_H U_L` is supported by a receiver-local universal proof.

The old witness is not accidentally killed: `d_K x=0 iff x in K` for
the NONCENTRAL differential follows from a K-linear functional; separable
algebraicity is irrelevant. The quadratic relation gives
`h[c]=s[c]+[c]s`, NOT `(h-2s)[c]=0` before centralization. Nonzero
`g-s` is invertible on the left H-vector space, so the old class really
detects noncentrality and really vanishes in every central quotient.

Maximal centralization was checked separately. After centralization, the
cocycle identities and `H=L+T` turn f into a relative biderivation in
both slots. This yields the inverse maps with
`Omega_(H/T) tensor_H Omega_(H/L)`. Exact tensoring over the FIELD H
then gives the stated sum-of-kernels formula. The source correctly does
not assert this outer-centralization equality for arbitrary subfields
without the inherited additive split.

The Tor comparison retains left/right scalar placement. Nonzero [c]
makes each one-dimensional field-vector-space comparison injective;
higher powers map to zero in I/I squared. The Ext argument uses ordinary
module Hom, and the pushout functional need not be bimodule-linear. It
therefore supplies a nonsplit module extension, not automatically a
quotient algebra or a solid extension.

Finally the specified new derivations give
`{ell,u}=1, {u,b}=-u, {b,ell}=0`, hence Jacobi=-1. Central epsilon
and freeness are indispensable: the associative commutator identity at
order epsilon squared supplies the contradiction only under those guards.
The final source explicitly formulates this as an F-algebra deformation
over central `F[epsilon]/epsilon^3`, with underlying free module
`H tensor_F F[epsilon]/epsilon^3`; it does not require H-bilinearity of
the multiplication. No conclusion about I squared/I cubed follows.

I read the finite biquadratic code and the added q-balancing controls.
They honestly have `B != native H` and do not satisfy native `H=L+T`.
The twisted right action is sigma*tau, and its beta includes the necessary
sigma on the second differential. Omitting that twist is the intended
nonzero hostile. The main evidence remains the universal proof, not a
replay of the author's exhaustive finite cases.

## 3. Mellin contour theorem: analytic pass and an explicit notation repair

I independently reconstructed the local expansion: the crossed pole at
z=1 comes from q factors of Gamma(-h), giving sign `(-1)^q`, order q,
and linear coefficient `(q-p)gamma-ell`. The originally displayed q=4
example reused L after defining it only for q=3. I requested the general
definition `L=(q-p)gamma-ell`; root applied it. The executor already used
the correct general coefficient.

The vertical bound follows from the exact half-integer modulus and
recurrence. For p<q the reciprocal polynomial factor is at most1 once
|y|>=1; for p>=q it is bounded by `(1+|y|)^(p-q)`.
Expanding at T and integrating each nonnegative power gives exactly the
finite factorial sum in the theorem. The cap bound is uniform: apply
Euler beta with second parameter `3/2-sigma>0`, then handle the endpoint
directly; Gamma log-convexity bounds the real ratio by2. Applying
recurrence to Gamma(1-z) costs at most another factor2 for T>=1.
The two normalized caps cost `1/pi`, not `1/(2pi)`.

The rectangle with right side upward and left side downward is positive;
there is exactly one pole in the strip. Therefore the orientation and
right-minus-left residue sign are correct. Strict positive exponential
decay is retained. The all-positive-integer theorem is not confused with
the executor's `p,q<=4` bound.

Source cross-checks on 2026-09-27: the official
[DLMF log-Gamma expansion](https://dlmf.nist.gov/5.7.E3),
[half-integer identity](https://dlmf.nist.gov/5.4.E4), and
[Euler beta integral](https://dlmf.nist.gov/5.12.E1) support exactly these
standard inputs. The first is rearranged using the convergent logarithm
series for |h|<1. No new corpus material was written.

Numerical hostile diagnostics, not proofs: at 45-digit precision and T=8,
three genuinely unequal pairs `(p,q)=(1,2),(3,1),(2,3)` with nonzero
complex supplied logs were integrated on both actual vertical segments.
The residual errors were approximately `3.46e-15,3.09e-16,5.30e-25`,
all below the corresponding proved cap bounds
`8.95e-12,1.49e-12,1.74e-19`. This attacks the normalization/sign and
does not establish infinite-contour convergence by numerics.

## 4. Square-zero checker: independent noncentral boundary test passes

I inspected the entire pure checker, strict parser, splitting solver and
frozen workload code. Base/unit, two module actions, their mixed law,
cocycle normalization and closure all execute before an extension can be
reported. The extension formula uses its two supplied actions separately.
Left regular matrices multiply in ordinary order; right regular matrices
multiply in opposite order. No invalid table is repaired by quotienting.

For an algebra section `s(a)=(a,h(a))`, direct multiplication gives

    a h(b)-h(ab)+h(a)b = -f(a,b),  h(1)=0.

Those are precisely the implemented matrix rows. The RREF solver retains
all row operations and returns either an actual section or a dual vector
with `yA=0,yb=1`; it does not infer splitting from vector-space rank alone.
The regular B-module extension remains nonsplit on either side whenever
M is nonzero: multiplication by an ideal element kills quotient1 but not
any of its lifts `(1,v)`. This is different from algebra splitting.
The constituent observer may kill a NONZERO ideal element, and the receipt
retains both its exact coordinate nonzeroness and its missing middle-module
residual. No zero theorem or native producer is promoted from that loss.

Independent boundary receiver, not one of the author's design jobs:
take `A=M2(Q)`, `M=A` with its full regular bimodule, and basis
`E00,E01,E10,E11`. Let

    g(E00)=E01, g(E01)=E11, g(E10)=E00, g(E11)=-E01,
    f=delta(g).

Then g(1)=0 and f is a normalized nonzero cocycle. This tests the maximum
allowed `4+4=8` dimensions and genuinely noncentral actions. Both the
left and right checker arms return a split algebra and a nonsplit regular
module extension. I independently multiplied the returned section on all
sixteen basis pairs, checked its unit, and checked solution dimension3
(the inner derivation freedom). Separately I verified the cubic job's
nonsplit dual certificate by exact Fraction arithmetic: `yA=0,yb=1`.

The finite experiment remains one authored family, not an independent
learned-policy success rate. The coordinate vector remains visible in
every arm; regular-unit separation is not marketed as beating direct
coordinate equality. No source binding, native H/conormal realization,
or default ranker change follows from these checks.

## Review boundary

No unresolved mathematical defect was found in the reviewed claims after
the two wording corrections above. This review independently reconstructs
arguments and selected checks; it is not Lean verification, source-derived
automatic authority, a review of its author's Hodge packet, or promotion
to the atlas. The exact final artifact pins and probe summaries are in
`theory289-review-hodge.json`.

## Completion addendum — final search proof document

After the first review packet was frozen, `theory289-search.md`,
`theory289-search-proof.md` and the experiment/source explanations became
available. I read them completely. The proof matches the checked code,
including the sign in the explicit gauge
`Phi(a,m)=(a,m-h(a)):B_f -> B_0`, whose multiplicativity residual is
`f+delta(h)`. The cubic and triangular examples have the stated products
and splitting behavior. The recorded equal-budget feedback does not claim
to be an independent holdout or a learned-policy improvement.

The cyclic-but-noncommuting hostile in the source explanation is correct:
with X=E12,Y=E21,v=e1, X kills v but XY does not, so its annihilator is
not a right ideal. I do not separately certify the full imported paper
theorems here; their exact-source intake belongs to the fresh source lane.
No pending proof-document review remains for this assignment.
