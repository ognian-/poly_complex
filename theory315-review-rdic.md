# Theory315 independent RDIC review — tensors, traces, and law spectrum

Verdict: the mathematical construction passes independent reconstruction
with the declared central coefficient algebra and norm conventions. No new
division algebra, noncentral same-object algebra, or nonlinear stability
theorem is inferred. Three presentation/input-boundary issues were reported
to the main agent; their resolution is recorded below. Advisory review;
`automatic_promotions=0`.

Reviewed `theory315-rdic.md`, `apoly/theory315_rdic.py` and the v2 receipt.
The main agent subsequently published v3 after input-shape hardening, with
unchanged mathematics. The independent reconstruction does not import the
producer or consume its table to build any operator. It reads the v2 tensor
only after obtaining its own table, invariant blocks and characteristic
polynomial. Code: `apoly/theory315_review_rdic.py`; exact result:
`theory315-review-rdic.json`.

## 1. Independent multiplication and spectral reconstruction

I rebuilt the multiplication from oriented Fano lines

    (123), (145), (176), (246), (257), (347), (365),

with cyclic product signs, anticommutation off the diagonal, imaginary
squares-1 and e0 as unit. These are the fixed basis coordinates, not a claim
that every source uses the same labels. All64 products agree with the
candidate only in the final comparison. The broad Fano/twisted-category
description is established mathematics, checked directly against
[Baez section2.1](https://math.ucr.edu/home/baez/octonions/node4.html).
The new matrix calculation below is not quoted from that source.

For every rank-one matrix unit E_uv, the reviewer evaluates

    L(E_uv)(e_i,e_j)
      = E_uv(e_i e_j) - (E_uv e_i)e_j - e_i(E_uv e_j)

as actual octonion products. Stacking these columns reconstructs L without
the producer's coefficient-index formula. The Gram G=L^T L is then
decomposed into explicit invariant subspaces, not passed to a numerical
eigenvalue routine or matched to an asserted spectrum.

Write A=E00 and B=diag(0,1,...,1). On span(A,B), with those ordered basis
vectors, the block is

    [[22,-14],[-2,10]],     characteristic=(x-8)(x-24).       (1)

This block is not an orthonormal-coordinate symmetric matrix: the basis
Gram is diag(1,7), which symmetrizes it. In particular the eigen8 vector
is A+B=id, explaining equality in the repair estimate directly.

For each i=1,...,7 set U_i=E_i0, V_i=E_0i, and let J_i be imaginary
cross product by e_i, zero on e0. Their span is invariant, with block

    [[22,2,0],[2,22,0],[0,0,36]],
    characteristic=(x-20)(x-24)(x-36).                     (2)

All seven blocks are computed separately and agree. Their basis Gram is
diag(1,1,6). The27 symmetric trace-free imaginary endomorphisms have
eigenvalue24, checked on21 off-diagonal symmetric matrices and6 independent
diagonal differences. The21-dimensional skew imaginary space contains
the seven J_i. Its Frobenius-orthogonal complement has dimension14; an
independent basis of that complement is computed and every vector is
annihilated by the reconstructed L.

These subspaces together have exact rank64. Thus the full characteristic
polynomial is obtained from(1),(2) and the two remaining subspaces:

    x^14 (x-8) (x-20)^7 (x-24)^35 (x-36)^7.               (3)

This independently confirms both rank50 and derivation dimension14.
The identification of real octonion derivations with compact g2 and their
inclusion in the skew imaginary endomorphisms is established background,
checked against [Baez section4.1](https://math.ucr.edu/home/baez/octonions/node14.html).
The eigenvalues and coefficients in(1)–(3) have independent exact-computation
authority, not authority imported from that identification.

Code anchors: Fano construction lines12–21; evaluated matrix-unit defects
lines44–57; explicit spectral blocks and full spanning check lines58–113;
independent tensor Grams and polarization lines114–123; final receipt
comparison lines130–134. No floating-point eigenanalysis is used.

## 2. Central self-dual modules, bounded tensor map, and norms

For M=L-infinity([0,1],C), p=indicator_[0,t], the finite projective module
E=(pM)^8 is self-dual with its usual M-valued inner product. Commutativity
supplies a compatible left M action. In each coordinate multiplication
identifies `pM tensor_M pM` with pM; finite direct sums therefore identify
`E tensor_M E` with `(pM)^64`. This is a balanced module tensor, not the
external Hilbert-space tensor of two pL2 spaces.

The reviewer independently obtains `mu mu*=8I` and associator Gram
`diag(0,96,...,96)`. Multiplication is consequently a bounded adjointable
module map with norm sqrt8. Its kernel rank56, and associator image/kernel
ranks7/505, follow from these actual Grams. Specializing constant finite
matrices over pM multiplies the unnormalized module trace by t, giving the
stated real ranks. Irrational t requires no approximation or fractional
coordinate set: its characteristic function is already a projection in M.

The L2 hostile is correct: the unit-vector sequence
`sqrt(n) indicator_[0,1/n]` has squared product norm sqrt(n). It rules out
a uniformly bounded L2-by-L2-to-L2 bilinear extension, while leaving the
bounded-section and balanced-module tensor maps untouched.

For the law operator the relevant norm is exactly

    ||D||_2^2 = integral sum_(i,j) |D_ij|^2,

and the target uses the unnormalized sum of its512 coefficients. With that
same base trace, (3) proves the sharp estimate with denominator sqrt8.
Normalizing the two finite matrix traces independently would change the
constant; the revised main text now states this convention explicitly.

The statement about all finite nonnegative real ranks also needed a small
clarification: use extra orthogonal **module-coordinate** summands. Disjoint
central subsets of one trace-one base alone have total measure at most1
and would give total rank at most8. For example choose n with8n>=r and take
n direct-product algebra blocks supported at trace r/(8n). Their module
rank is r. The revised main text explicitly makes this distinction.

## 3. Associator, pentagon, folds, and the noncentral hostile

The independent Fano calculation checks alternation of all512 associator
coefficients and all4096 pentagon instances. Since the multiplication is
bilinear, alternation and polarization over characteristic zero prove the
alternative laws on arbitrary coefficient vectors, not only basis units.
The nonzero associator `[e1,e2,e4]=2e7` is retained.

The homogeneous factor phi is the ratio of the left- and right-parenthesized
structure coefficients. Its pentagon follows by cancelling alpha factors.
It is a coboundary associator on the graded category, not ordinary
associativity of the underlying multiplication and not a nontrivial H3
class. A degree-zero A-infinity interpretation with m1=0 and unchanged m2
would be false; the main text correctly rejects it.

For the weighted fold, independent arithmetic gives

    c-c^2=6/25, d-d^2=4/25, -cd=-12/25,
    c^3+d^3=91/125,    c=3/5, d=4/5.

Thus its compressed associator is scaled by(91/125)^2 and its unit by the
inverse factor. The orthogonal-idempotent criterion follows on same-block
and cross-block unit inputs and is sufficient by bilinearity. Characteristic
partitions give actual positive multiplicative folds. Coisometry alone does
not retain multiplication.

For the M3 corner, pM is a row module of ordinary dimension3 and normalized
right-module trace1/3. The eight octonion coefficients give24 and8/3.
Matrix multiplication supplies a balanced corner correspondence; associativity
of matrix coefficients gives its nested defect `[a,b,c] tensor ABv`.
It is not an associative action of a nonassociative algebra or a missing
same-object tensor over M, exactly as guarded in the main text.

Finally for A=E12,B=E21 and x=e1 tensor A+e2 tensor B,y=e4 tensor I,
bilinear expansion gives

    [x,x,y]=[e1,e2,e4] tensor(AB-BA)
           =2e7 tensor diag(1,-1),

which is nonzero. This is an actual alternativity failure for noncommuting
coefficients. It does not prove that every possible factor-valued or
triality-based realization is impossible.

## 4. Input hardening and authority receipt

The initial v2 derived-packet checker used Python dictionary equality,
accepting float/Boolean aliases in nested integral tensor fields. This was
reported; the main agent moved to canonical JSON comparison and deep-copied
cached tensors in v3. One remaining service-shape edge was separately
reported: JSON serialization identifies tuples with lists, so strict
literal-JSON contracts need recursive exact-type validation before the
comparison. This is a schema hardening issue, not a counterexample to the
mathematical claims above. The root owns its final disposition.

At review time the active producer SHA-256 was
`25e966a7f7c7b2dbb22ce42d211f9f8b6d4ecc7b49880ce62df17c80c6f1334e`
and v3 receipt SHA-256 was
`d8ead8f027b91258acaa91a1bb00a375e377b4d9a34a5a57b26802bdcc8fef63`.
Later guard-only revisions need fresh pins but do not silently rewrite these
review-time values. Independent reconstruction script SHA-256:
`4ca4fd835974d5a2ed1aff783f647daed6823b64d2e5d9dce0f59add5c27cdfc`;
its exact result SHA-256:
`669d1327025faf0cc80a04758b6dfbd6de2f8feca977f388b2fc302b98428ad8`.

The two original-author background pages were read on2026-09-28; no corpus
mirror was modified. Their limited source role is named above. The new
spectral reconstruction and module/fold reasoning are not claimed formalized.
No atlas mutation, benchmark hard-gate discharge, or automatic promotion is
authorized by this review.
