# Theory293 — independent skeptical coherence review

Verdict: accept the specified Q-valued interval/triangle comparison through
arity four, its inverse and length-four noncounital bar, and the explicitly
triangulated real-circle client. No material mathematical correction was
identified. This is an advisory receiver-local review, not an all-arity,
arbitrary-dimensional, geometric-cycle, or benchmark promotion;
`automatic_promotions=0`.

Campaign baseline: `1b1ef28e29de58fc6d965c86274361dd31107352`.
Observed review HEAD: `6728b6db7f9fb69aa387112836f15f913ca21a6b`.
The working tree contained ongoing campaign work. The companion JSON pins
the actual reviewed bytes, including all three coherence packets, executable,
tests, and necessary parent implementations. No author file, global manifest,
atlas, or grammar was modified by this review; no commit was made.

## 1. Equation, grading, and finite-basis completeness

I read the submitted code and tests, the Theory292 ETP construction, and the
necessary inherited shifted transfer, cochain, restriction, and gluing code.
The convention is consistently `|sa|=|a|-1`, `b1=-d`, with shifted-degree-zero
Taylor coefficients. The length-one part of `B_A F-F B_W` is assembled from
all ordered partitions on the target side and all consecutive insertions on
the source side. In the reverse direction the target is the actual Whitney
transfer, so its ternary and quaternary terms really are included. The code
does not silently test a binary-only inverse.

Separating the unknown fourth component gives

    b1 f4 - f4 B1 = R4,
    sum_j (-1)^(sum_(i<j)(|a_i|-1)) f4(...,d a_j,...)
        = R4 + d(f4_boundary).

The sign of the boundary differential is correct: `b1 f4=-d f4`, while
subtracting a unary insertion of `b1=-d` contributes the positive signed
`f4(...,d a_j,...)` term. The total ordinary input degrees are consequently
`d+3` for unknown top values and `d+2` for equations. On the interval there
are one unknown, eight equations, and rank one. On the triangle the
coefficient counts of `(3+3t+t²)^4` in degrees five and four are respectively
216 and 459; the reported rank is 161, leaving 55 declared zero free
coordinates. This is a particular rational solution, not uniqueness or
permutation-naturality.

The interval homogeneous basis has three elements, and the triangle basis
has seven. The complete fourth-order loops therefore check `2*3^4=162`
and `2*7^4=4802` directed morphism equations, and the same combined 4964
directed composition equations. They do not restrict validation to the
linear-system rows. The maps and the residuals are multilinear, so this
complete basis check extends to every rational input, including sums of
homogeneous inputs by multilinearity. Out-of-range degrees are the zero
graded pieces, not omitted potential coefficients.

The submitted report retains 130 nonzero triangle f4 entries and 144
nonzero g4 entries. Regenerating the report in the submitted suite agrees
with the saved JSON. The lower f1,f2,f3 and g1,g2,g3 literally delegate to
the unchanged parent implementation, and the full lower-component equality
test passes. This review accepts exact finite computational certificates
with their explicit linear-algebra extension argument; it does not label
them Lean/kernel-checked proofs.

## 2. Independent interval polynomial and scalar-series reconstruction

The following computation did not import any submitted transfer, solve,
comparison, composition, or inverse constructor. It used only rational
polynomial arithmetic. Write `e0=1-t`, `u=dt`, and independently implement

    H(p(t) dt) = integral_0^t p(s) ds - t integral_0^1 p(s) ds.

For the tree with arguments `(e0,u,...,u)`, every split with a right block
of at least two u's vanishes because `dt wedge dt=0`. Thus if `P1=1-t`,
then `P_m=H(P_(m-1) dt)` and
`b_m(e0,u,...,u)=(integral_0^1 P_(m-1))u`. Direct integration gives

    P2 = t/2 - t²/2,
    P3 = -t/12 + t²/4 - t³/6,
    P4 = -t²/24 + t³/12 - t⁴/24,
    (a2,a3,a4,a5) = (1/2,1/12,0,-1/720),

where `a_m` is the coefficient of that b_m value. These are genuine
transferred-operation coefficients, not inferred from the desired f table.

Write `f_n(u,...,u)=c_n u`. Higher comparison values containing e0 vanish
on this interval sector by the prescribed vertex output. Since `b1(e0)=u`
and the only surviving target partition is `b2_A(e0,f_(n-1)(u,...,u))`,
the actual morphism equation reduces to

    c_n = c_(n-1) - sum_(k=2..n) a_k c_(n-k+1).

It yields `(c1,c2,c3,c4)=(1,1/2,1/6,1/24)`. Thus the fourth-order scalar
jet is `F(z)=z+z²/2+z³/6+z⁴/24`, the corresponding jet of `exp(z)-1`.
Independent polynomial substitution verifies that

    G(z)=z-z²/2+z³/3-z⁴/4

satisfies both `F(G(z))=z mod z^5` and `G(F(z))=z mod z^5`. In particular
`g4(u,u,u,u)=-u/4`. No tensor Koszul factor belongs in these substitutions:
the Taylor maps have shifted degree zero. The exp/log description here is
only a compact description of finite scalar jets, not an all-arity
comparison on the triangle or a constructed f5.

Finally, setting f5 to zero while keeping the actual lower components leaves
the following entire residual on `(e0,u,u,u,u)`:

    c4 - a2*c4 - a3*c3 - a4*c2 - a5*c1
      = 1/24 - 1/48 - 1/72 - 0 + 1/720
      = 1/120.

The sign and magnitude agree with `zero_fifth_extension_residual` and the
saved boundary packet. This disproves exactly that zero extension. It
does not obstruct a nonzero f5 or establish an all-arity extension.

## 3. Face laws, inverse, and actual truncated coalgebra

The inverse recursion is the coefficient equation of `F G=id`: the two
extreme partitions contribute g_n and f_n, leaving the stated sum over
`2 <= number_of_blocks < n`. The separate checks of `G F=id` are therefore
useful confirmation, not a hidden assumption in the definition.

All `2*3*7^4=14406` directed triangle-edge fourth-component restrictions
are checked. In degree one the forward table is prescribed by the actual
interval map on each increasing edge; in degree zero its higher outputs
vanish. Consequently vertex restrictions also agree. The inherited lower
face laws and transfer face laws supply the remaining dependencies for the
two-interval, two-triangle, and circle gluing argument. Facet restrictions
are jointly injective on these actual global cochains, and the gluer rejects
unequal shared-face coordinates. The 2960 strict-unit checks have the
expected count `2*4*(3^3+7^3)`.

Words of length at most four form a subcoalgebra under reduced
deconcatenation. Every b insertion and every ordered-partition map weakly
decreases word length, so this is a legitimate stable finite-length
receiver, not an invalid quotient that drops increasing-length terms.
The submitted suite checks both chain-map directions, both inverse
directions, and both differential squares on every basis word of lengths
one through four: each category has `2*(120+2800)=5840` checks.

In addition, I implemented a separate reduced-deconcatenation checker and
verified all 5840 equations `Delta F=(F tensor F)Delta` for F and G. A
separate graded tensor differential check verifies all 5840 equations
`Delta B=(B tensor id+id tensor B)Delta` for AW and Whitney, with the
second term signed by the total shifted degree of the left word. These
checks use the submitted maps as inputs, but not a submitted coalgebra-law
checker. They corroborate the written ordered-partition/cutting argument.
Length five is not admitted by the bar map. Augmentation, counits, a full
bar object, and colax/geometric realization are not inferred.

## 4. Literal real-circle client and authority boundary

The three specified vertices are noncollinear, and the origin has strictly
positive barycentric coordinates `(1/3,1/3,1/3)`. Every ray from the origin
therefore meets the boundary of this compact convex triangle at exactly one
point. Radial normalization is continuous and bijective onto the literal
set `x²+y²=1`; compactness and the Hausdorff property make it a homeomorphism.

I independently recomputed the squared norms in increasing-edge parameters:
`1-2t+2t²`, `1-4t+5t²`, and `1-4t+5t²`. Completing the square gives the
three displayed positive expressions. Endpoint charts agree. The increasing
edge cycle `[0,1]-[0,2]+[1,2]` has zero vertex boundary, independently checked.
Thus the rank-(3,3) complex really is a specified triangulation of the stated
real zero set, not a geometric conclusion drawn just from cochain ranks.

Applying the glued comparison to four all-one one-cochains gives the
reported `(1/24,1/24,1/24)` and `(-1/4,-1/4,-1/4)`. The complete generated
boundary report agrees with its saved JSON. The service binds the literal
receiver and rejects the tested changed scheme receiver and inexact input.
This proves an explicit topological triangulated-cochain client. It is not
a rational algebraic isomorphism, algebraic-cycle adapter, smooth de Rham
comparison, or native standing-benchmark solution.

The submitted ETP test independently normalizes the strict AW E4512 law
on the two-triangle cochains and checks the Whitney associator `u/4`.
I also verified the pinned external ETP manifest hash. An infinite
underlying Q-vector carrier is not a finite magma, and these higher maps
do not transport strict magma laws. No ETP edge changes follow.

## 5. Execution, limits, and reopening

All eight submitted tests passed in 29.930 seconds using the requested
glibc-local-run Python runtime with `PYTHONDONTWRITEBYTECODE=1` and the
repository apoly path. The absolute test-file entrypoint was used after
relative unittest discovery rejected its start directory. An initial
independent coderivation probe used Python negative integer powers of -1,
which produce floating-point signs; replacing that harness expression by
integer parity removed the artificial rational-equality mismatch. Neither
event was a defect in the submitted mathematics or executable.

Remaining obligations are a constructed f5 and subsequent components,
higher-dimensional or additional naturality receivers, a full augmented or
colax bar realization, and each claimed geometric/benchmark adapter. Changes
to lower Taylor coefficients, transfer/contraction, coefficient field,
orientation, grading, supported faces, or word-length bound reopen this
review. The primary-source convention citation was not independently
reverified in this code/math lane; the acceptance above uses the explicit
displayed convention and receiver-local checks, not external authority.
Root integration remains the only publication and promotion boundary.
