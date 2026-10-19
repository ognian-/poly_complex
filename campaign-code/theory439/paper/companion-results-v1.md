# Separate octic and moving-cycle results

Root-admitted companion note for the research record. These results concern the
signed octic fourfold and its marked deformation; they are independent of the
K3 carrier theorem. The geometric proofs, finite computations and supplied-input
checkers retain their separate authority. No full integral Chow theorem follows.

## Actual scheme orbits and integral descent

Let `X: x0⁸+x1⁸−x2⁸+x3⁸+x4⁸−x5⁸=0`, `z=ζ8`, and
`L=Q(z,c)` with `c²=z+z³`. The diagonal translates of the residual `(2,2,4)`
surface have the normalized ideals

    x2²−c z^u x0x1,
    x5²−c z^v x3x4,
    x0⁴+(-1)^u x1⁴−i(-1)^e x3⁴−i(-1)^(v+e) x4⁴,

where `(u,v,e)∈(Z/8)²×Z/2`. There are128 distinct geometrically integral
schemes. Their reduced monic Gröbner bases prove scheme equality directly;
the128 primitive classes also happen to be distinct. Each scheme occurs256
times in the diagonal phase group, but its arithmetic Galois stabilizer is
trivial. These are different actions and their stabilizers cannot be exchanged.

For every subgroup of `Gal(L/Q)`, invariant reduced unions descend integrally
to its fixed field. The sixteen full-group orbit cycles generate precisely
the norm image in the fixed rank-six lattice: Smith factors `(1,1,2,2,8,8)`
and index256. All ten subgroup images and actual orbit-expression witnesses
are computed. This describes the image of this particular128-scheme family;
the full integral Chow descent image and rational-equivalence kernel remain
undetermined.

One nonzero descended cycle has literal rational equations. Put
`A=x0x1`, `B=x3x4`, `U=x0⁴+x1⁴`, `W=x3⁴−x4⁴` and
`T=x2²x5²+AB`. Its ideal is

    (x2⁸+2A⁴, T²+(AB)², ABU−TW):(AB)^∞.

It is the reduced orbit of the `(0,1,0)` seed, has degree128, and its primitive
class has fixed coordinates `(2,0,0,0,-5,0)`. The separately callable checker
accepts supplied subgroup, seed and fixed-vector data, and returns exact
membership and minimal-multiple witnesses only for this restricted family.

## A complementary integral direction and a singular surface calculation

The actual plane `Pi: x0=ζ16 x1, x2=x3, x4=x5` has primitive character
support disjoint from the residual36-character support. Two phase planes have
intersection0 and1 with Pi and are orthogonal to the old residual lattice.
Their integral pairings prove

    (Qh²+V_A+QPi) ∩ H⁴(X,Z) = Zh²+L_A+ZPi.

This primitive rank38 lattice has Gram equal to the old36-block plus
`[[8,1],[1,43]]`, and determinant `343·2^276`. It adds one integral direction;
it does not classify the whole343-character plane support or its arithmetic
closure.

The central residual surface has16 ordinary double points. Explicit blowup
charts give16 geometric exceptional(-2)-curves. Its embedding into smooth X
is nevertheless regular: the normal quotient is everywhere surjective.
The resulting `c2(N)=20h²` gives refined self-intersection320 and primitive
square288; the Segre class through surface dimension is `(1−20h²)[Z]`.
Resolving this singular surface does not resolve a singular ambient family.

## Moving bounds, markings and the remaining geometric obstruction

For the inherited marked smooth moving family, equality of the actual saturated
surface ideals under an order128 subgroup compresses the rational recipe for
`p v1+q v2` to at most16 displayed coset terms. Their coefficients are signed
copies of `(q−p)/128` and `(p+q)/128`. Thus each basis target has moving
coefficient bound128, improving16384; `8v_i` has bound16, improving2048.
The ambient lower denominator bound8 and the achieved central optimum8 remain
separate. Neither moving optimality nor an integral moving representative is
proved. The collected recipe retains the previously established rational
quadratic-field descent.

All eight cover components now have actual original marking matrices
`J^δ`, where

    J=[[0,0,0,-1],[0,0,1,0],[-1,0,0,0],[0,-1,0,0]].

Even and odd δ lie over the retained and reflected base branches respectively;
there are four marked sheets over each of two branches. These maps preserve
the actual ambient integral lattice and transport the stated bounds.

For the central128 permuted residual supports, Villaflor's tangent criterion
in the full Jacobian ring gives64 tangent kernels each `t′=s′` and `t′=−s′`.
The retained curved slope is neither, so every individual displayed support
is obstructed. The complete integral combinations `C1,C2` cancel at first
order; a changed slope2 fails. Alternate supports, non-componentwise flat
objects and higher-order integral families remain open.

At the singular boundary `s=±2`, `t²≠4`, the target has four isolated local
singularities of Milnor number2401; the marked parameter reaches this boundary
with order4. A regular or semistable family and refined specialization are
still missing. Separately, the old degree64 map now has an explicit smooth
principalization: blow up64 surface centers, then16 surface centers, then512
rational curves. The exceptional degree-four summands are specified, but the
coefficients of a marked target's pullback in those summands remain uncomputed.
Consequently no integral inverse-image construction is claimed.

Proofs and exact data: [octic packet](../octic/arithmetic-and-geometry-proof-v1.md),
[moving constructions](../moving/moving-advances-proof-v1.md), and
[degree64 resolution](../moving/inverse-resolution-proof-v1.md).
The actual residual surfaces are Aoki–Shioda objects; linear planes, Galois
scheme descent, refined intersections and the tangent criterion retain their
primary-source priority. No exhaustive novelty claim is made.
