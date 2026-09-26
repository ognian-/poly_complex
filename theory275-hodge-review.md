# Theory275 — independent review of the elliptic support response

Advisory independent reconstruction at baseline
`ed4c5755048c9e8cfd70469de0dff74c7136ebdb`; automatic promotions remain zero.
Reviewed `theory275-hodge.md`, SHA256
`bb5d0f3532b253f255b8f07ea40986a9932686741aa9c1ffb1a23782c07f8f30`,
against the actual Theory272 endpoint equations and their independent review,
and Theory273's split endpoint inclusion. No author proof or authority manifest
was modified. The reviewer independently constructed the formulas below.

## Verdict

The support-level result is sound: the actual signed surface on the selected
first-block support open has a nonzero rational correspondence functional,
with value 16 and the required minus character. Its compactified divisor
has square −16. The numerical square and cohomological trace are different
observers on specified receivers and are not being conflated.

Neither calculation proves nonvanishing after pushforward into the endpoint
fourfold. The kernel of that support pushforward remains an essential open
obligation. There is no new all-eight assertion, ambient operational pairing,
motivic total cocycle, or Hodge-hard-gate discharge.

Two nonblocking clarity recommendations were incorporated before this review:
choose delta-stable opens, and spell out the pushforward convention in the
anti-character calculation. The more directly applicable self-intersection
projection source is Stacks 02SU, as explained below.

## 1. Literal product and actual maps

On the selected endpoint chart, impose b^4−d^4=epsilon h^4 and d h≠0.
The substitutions

    b=lambda u, d=lambda, h=lambda v

are inverse to the author's displayed coordinates. The ambient equation then
reduces exactly to a^2=q^8−1, while the support equation reduces to
u^4−1=epsilon v^4. Thus the support open is literally T0×C0×Gm, not merely
birational to it. T0 can be the full affine hyperelliptic curve and C0 its
affine quartic factor with v≠0. These opens are delta-stable. The inherited
Theory272 repair avoidance keeps this same actual endpoint chart.

The polynomial q^8−1 is squarefree, giving genus 3 for T. The smooth plane
quartic C also has genus 3. The genus-9 curve in Theory272 is their fiber
correspondence, not one of these factors; this distinction is essential.

For E:Y^2=X^4−1, f(q,a)=(q^2,a) has degree 2. For g put r=u^4 and use
v^8=(r−1)^2 and k^4=−4. Then

    Y=−i(r+1)/(r−1),       X^4=−4r/(r−1)^2,
    Y^2=X^4−1.

The inverse generic reconstruction is

    r=(Y−i)/(Y+i),
    u^2=epsilon (r−1) X^2/k^2,
    v^2=k u/X.

For a generic target point it has two distinct u choices and two distinct v
choices. Their fourth powers satisfy the original quartic equations; hence
there are exactly four preimages and deg(g)=4. These are genuine nonconstant
maps of irreducible curves, and properness of the target extends the rational
formulas uniquely from smooth projective source curves. Finite maps between
these smooth curves are flat and generically etale in characteristic zero.

At the two infinities of E, the ratio Y/X^2 distinguishes the points. Sigma
changes X to −X and preserves that ratio, so it fixes each infinity. With
either as origin it is the origin-preserving involution whose action on dX/Y
is −1. Therefore sigma=[−1], not a nontrivial translation composed with [−1].

## 2. Cycle identity and multiplicity

Use the graph convention Gamma_sigma={(x,sigma(x))}. The pullbacks of the
diagonal and this graph along f×g impose, respectively,

    q^2 v^2=+k u or −k u,    a=i(1−u^8)/v^8.

These are precisely Theory272's signed first-block surface equations after
adjoining the joining scale lambda. No arbitrary sign of a was introduced;
it is fixed by the actual reciprocal-Y formula. The two finite maps are
generically etale away from finitely many branch points, so these Cartier
pullbacks have generic multiplicity one. The half-difference restricts to
the actual signed support cycle with its inherited coefficient 1/2.

This statement concerns the first-block endpoint and fixed epsilon of the
packet. It is not silently transferred to the second-block formulas, where
the numerator order in the reciprocal-Y equation is different.

## 3. Independent square and trace computations

The normal bundles of Delta_E and Gamma_sigma in E×E are trivial because
the tangent line bundle of E is trivial. Both squares are zero. Their
intersection is the fixed locus of [−1], comprising four reduced 2-torsion
points; their tangent directions are transverse in characteristic zero.
Hence (Delta−Gamma_sigma)^2=−8.

The map f×g is finite flat of degree 8. For
L=O(Delta−Gamma_sigma), the Chern projection formula applied twice gives

    degree(c1((f×g)^*L)^2)=8 degree(c1(L)^2).

After dividing by four from the half-difference, D^2=−16. This formulation
handles self-intersection without claiming that a divisor intersects itself
properly. The directly applicable primary source is the Chern-class
[projection formula, Stacks 02SU](https://stacks.math.columbia.edu/tag/02SU).
The author's Stacks 0B10 is a valid proper-flat projection input for properly
intersecting cycle representatives, but its displayed hypothesis should not
be erased when discussing self-intersection.

For correspondences oriented H^1(T)→H^1(C), the two pullbacks act as
g^*f_* and g^*sigma_*f_*. Since sigma_* is −1 on H^1(E), their half-difference
is D_*=g^*f_*, and the transpose is f^*g_*.

Trace identities f_*f^*=2 id and g_*g^*=4 id imply that f_* is surjective,
g^* is injective, and D_* has rank 2. Moreover

    D^t_* D_*=4 f^*f_*,
    trace(4 f^*f_*)=4 trace(f_*f^*)=4*2*dim H^1(E)=16.

The mixed H^1 divisor class carries the usual negative intersection sign,
so square −16 is consistent with the positive transpose-composition trace.
Neither calculation is a surface self-intersection inside E_p.

## 4. Descent within the support and the delta sign

Let U=T0×C0. The kernel of CH^1(T×C)→CH^1(U) is generated by the removed
vertical and horizontal divisors: the boundary has exactly those curve
components. This follows from the exact
[Chow localization sequence, Stacks 02RX](https://stacks.math.columbia.edu/tag/02RX).
Each boundary divisor acts trivially from H^1(T) to H^1(C), so the action
descends to CH^1(U) without selecting a preferred compactified representative.

Homotopy invariance identifies CH_2(U×A1) with CH_1(U). The localization map
from CH_2(U) via the zero section is zero: U is an irreducible surface and
its zero section is the principal divisor of the line coordinate. Thus
restriction to U×Gm gives an isomorphism

    CH_1(U) ≅ CH_2(U×Gm).

The inverse of this isomorphism, followed by the descended correspondence,
makes ell(Z)=trace(f^*g_*Z_*) well-defined on the stated support group.
It evaluates to 16 on the supplied half-difference and therefore proves
that support class nonzero, even after all rational equivalences inside
the support have been imposed.

For alpha(q,a)=(−i q,a), delta on the product is
(alpha,id_C,lambda↦−i lambda). The Chow isomorphism is compatible with this
action. The correspondence of (alpha×id)_*Z is Z_* alpha^*, not alpha_* Z_*.
Since f alpha=sigma f, alpha^*f^*=−f^*. Consequently cyclic invariance gives

    ell(delta_*Z)
      =trace(f^*g_*Z_*alpha^*)
      =trace(alpha^*f^*g_*Z_*)
      =−ell(Z).

This verifies the required character with the actual endpoint deck action.

## 5. The support/ambient boundary is still real

For j:U×Gm→E_p^open, an ambient functional inducing ell can exist on
im(j_*) only if ell kills ker(j_*). The proof supplies no such assertion.
Indeed ell(D×Gm)=16 is logically compatible with j_*(D×Gm)=0: that would
be a counterexample to descent, not to the support calculation. Rational
equivalences in threefolds outside the support are exactly the missing tests.

Extending across the deleted endpoint locus and reconciling the epsilon
pieces are additional obligations. Theory273's split global inclusion starts
with the already-formed ambient group CH_2(E_p)^−; it gives no injection
from the support divisor into that group. Invariant operational divisor
pairings still vanish on the minus character and cannot substitute for ell.

## 6. Independent arithmetic and source scope

A separate standard-library sparse-polynomial calculation verified

    −(1−r^2)^2 +4r(r−1)^2 +(r−1)^4 =0,
    (8/4)*(-8)=−16,     4*2*2=16.

It did not import the author's checker. These are exact finite algebra
checks, not execution of projective geometry or a formal proof of the
Chow assertions. The local mathematical reconstructions above carry those
claims. No Lean verification is asserted.

Primary pages 02RX, 0B10 and 02SU were checked online; adjacent 0B1M was
inspected only to determine the projection-formula scope. No source mirror
was accessed or modified. The cited sources supply general localization
and projection tools, not the new elliptic maps, their degrees, the signed
surface identity, or an ambient descent theorem. Main adjudication alone
can admit the scoped result.
