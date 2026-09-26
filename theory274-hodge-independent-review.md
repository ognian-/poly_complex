# Theory274 — independent review of the block-exchange lower bound

Advisory review after the blind freeze. Baseline
`edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc`; `automatic_promotions=0`.
Reviewed `theory274-hodge.md` at SHA256
`6cd1d5e702ee9dcabe131c5ed788fdec3dd4f8b5ea071927ca4ed1629253fb52`.
No authoritative atlas or grammar mutation is made here.

## Verdict

The bound dim_Q CH_2(Y')^- >= 8 is supported on the specified Theory269
model, conditional only on the inherited Theory273 split summand and
same-cycle nonzero input already used for the bound four. The potentially
fragile point is the lift through the *chosen* toric fan. It checks: the
permutation preserves the lattice, the entire descending subdivision,
the original base character and the projective height, not just the
unordered collection of new rays. The following reconstruction makes
that assertion explicit.

## Coordinate and ideal reconstruction

Writing pullbacks, g^*A=-B, g^*B=A and g^*(z,w)=(w,z).
Thus g^*U=iU and g^*V=-iV. Since alpha^8=1, the eighth-power base term is
also preserved. The map is an invertible monomial linear projective map,
fixes R,t and commutes with delta.

More locally, take x1=1 at a first-block endpoint. In the target second
block use x4'=alpha. Put b=x3, c=x4, z=x2, w=x5 and
A=x0^4+t/2. Target affine coordinates give exactly

    B_aff' = -A,
    (x0'/x4', x1'/x4', x2'/x4', x5'/x4', R)
       = (b, c/alpha, w/alpha, z/alpha, R).

Therefore the target endpoint ideal pulls back to

    (-A)+(b,c/alpha,w/alpha,z/alpha,R)^4
       = (A)+(b,c,z,w,R)^4.

This is equality of the coherent ideals, not merely their supports.
The endpoint ratio goes from beta^4=-1 to (beta/alpha)^4=1, so the
two endpoint blocks are indeed exchanged. The inverse gives the
converse chart assertion. Coherent normalized blowup and strict
transform are functorial for this ideal-preserving isomorphism.

For the second modification the globally ordered forms transform by
nonzero diagonal factors and z,w are exchanged; all weight-one
generators stay within their common weight. Hence the exact ideal
(U,V)+(z,w,R)^4 is preserved after the inherited affine/slope unit
normalizations. Ordered U and V sections are individually retained.
Fourth-root choices for a U- or V-cover differ by the original mu4
action, so the quotient lift is independent of the chosen local root.

## The chosen fan, checked as a fan

Use coordinates (q,a,b,c), with a,b corresponding to z,w. The lattice is

    N = Z^4 + (1,-1,-1,-1) Z/4.

Swapping a,b preserves N. It fixes e_q,e_c and every
v_k=(k,4-k,4-k,4-k)/4. At every stage the remaining cone
(v_(k+1),e_a,e_b,e_c) is invariant; inserting the fixed ray v_k
therefore commutes with the swap. This proves invariance of the
specified star-subdivision sequence, not an arbitrary equivariant
resolution.

An independent integer-scaled enumeration of the ten cones, without
importing the main checker, gives their zero-based permutation

    [1,0,2,4,3,5,7,6,8,9].

The three side-cone pairs are exchanged; the remaining four cones are
fixed. The base character q+c is unchanged, including its product with
the inherited old endpoint factor. The height h(v_k)=-k(4-k), zero on
old rays, is invariant, so the fixed projective Cartier data also glues
equivariantly. Diagonal units preserve the same monomial ideals.
Consequently the local lifts descend and agree on overlaps. Commutation
with delta upstairs follows from the common functorial construction,
or equality on the dense unchanged open and separatedness.

## Why eight independent classes follow

Pick one nonzero endpoint minus class c given existentially by the
inherited same-cycle theorem and split retractions. The fourth-root
block action gives a nonzero class in each of four summands. Since g
commutes with delta, its transport is a nonzero minus class in each of
the four opposite-block summands. For a rational relation among their
global inclusions, applying r_p leaves a_p v_p=0. Over Q, v_p != 0
forces a_p=0. All eight classes are independent.

No equality g_*beta=beta is needed. Indeed graph equations with a
retained sign are not preserved merely because the ambient equation
is. The transported opposite-block classes are not thereby identified
with the original boundary coefficients c_p.

## Hostiles and remaining debt

The argument would fail if a coordinate permutation moved a subdivision
center, violated the quotient lattice or mixed U,V into an unpreserved
ordered repair. None occurs here. Rational projectors remain required;
there is no integral-character-splitting claim. Removing the inherited
nonzero endpoint input would yield only isomorphic summands, not a rank
bound.

This is not an exact rank, an evaluated local Chow class, all32-term
independence, numerical nonvanishing, smooth-fibre transport, period
comparison or motivic totalization. All three Hodge standing gates remain
open. The finite fan test supports this receiver-local proof but is not a
formal verification of geometry. Main-agent adjudication alone owns admission.

