# Theory270 — independent Hodge attack

Advisory independent reconstruction after the blind freeze. Baseline
`7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b`.
`automatic_promotions = 0`. The inherited proofs and exact source pins are
listed in the JSON companion and separate source review. No old theorem was
rerun solely as a trust ritual; these proofs are necessary inputs to the
new boundary calculation.

Final reviewed main proof SHA256:
`37dae8812993f08bde2f9febd60a4245ee6be2e171ee31ec1e9b234ce4933a6d`;
the final finite receipt is `theory270-hodge-v2.json`, SHA256
`f825c4b98b798115b9f340a32d2fadf2e6dcf646c00934897bf0a5a2aee6e837`.
The earlier coarse-only computational proof remains preserved separately;
the new source argument is not attributed to that earlier finite receipt.

## Verdict

The named odd graph-unit has zero pushed coarse boundary as an actual
rational surface cycle. The degree-two coefficients are correct, and the
calculation can be made on the finite-flat model without any assumed
injectivity of the central join. The source challenge additionally yields
a nonzero exceptional-support boundary class on the smooth Theory269 model,
conditional on the inherited same-cycle Kummer singularity. It is not a
full exceptional-cycle enumeration or a motivic hypercover construction.

## 1. Actual closure and all multiplicities

Let `Gamma` be the reciprocal graph on the Theory263 refined quotient
product and `Pi` Theory264's finite locally free product map of degree 64.
The inverse image `Zsharp=Pi^-1(Gamma)` is finite locally free over Gamma.
Gamma is the regular refined quotient curve surface and is flat over the
R-base. Hence Zsharp is flat over that base: it has no vertical
irreducible surface components. Its horizontal cycle is the closure of
the actual generic pulled graph, not a cycle chosen later on the central
fibre. This addresses the possible generic-versus-central replacement.

The unit is exactly `R`, so the four graph components downstairs occur
with divisor multiplicity one. Flat pullback is taken on the scheme
central fibres. Main and tail components upstairs have multiplicity one;
the node exceptional curves have multiplicity two. Those latter
multiplicities cannot be erased before pullback.

On each `M_i times T'_beta`, the pulled graph is

    M_i times_(M via j) T'_beta.

Projection to `M_i` is a base change of a finite degree-two tail map.
Its full fundamental cycle therefore pushes to `2[M_i]`, regardless of
splitting or ramification of that fibre product. Contraction gives
`2[M_i times p'_beta]`. The degree-four main map matters for the degree
over the quotient graph, not for this projection degree. There are eight
such pairs, each of degree `4*2`, giving the required total 64. Reversing
the factors gives `2[p_beta times M'_j]` for each of eight further pairs.

There are no hidden curve terms over a point of a quotient graph: the
product map is finite. All one-dimensional components over a bridge graph
lie in products of source exceptional curves, and both factors contract
to points. Their proper one-cycle pushes are zero. As an optional degree
audit, each quotient bridge receives four source exceptional curves of
degree one and multiplicity two in either factor. Its graph preimage has
16 reduced supports of generic flat length four each, totaling 64; there
are two quotient bridge graphs. This is compatible with, not a replacement
for, their dimension-drop vanishing.

## 2. Projector and orbit completeness

On the original central plane product the unsigned push is exactly

    c = 2 sum_(i,beta) [M_i times p'_beta]
      + 2 sum_(beta,j) [p_beta times M'_j].

The first-plane map `(x,y,w) -> (-x,y,w)` preserves each equation
`x^4+y^4=+/-w^4`, hence each main quartic as a cycle. On its four
contraction points it acts by `beta -> -beta`. Thus `tau_1(c)=c`.
The source node blowups are stable under this involution and Theory264's
coordinate formulas identify the lifted action with the quotient action.
Flat pullback and equivariant proper push therefore commute with
`(1-tau_1)/2`. On an involution, star and inverse-star have the same
cycle action; no variance mismatch is hidden. This proves odd cancellation
in the cycle group, stronger than numerical or Chow equality.

Sharp hostile version: assigning source-tail weights `w_beta` changes the
odd coefficient at `p_beta times M'_j` to `w_beta-w_-beta`. Thus equal
weights on each antipodal pair are exactly the orbit guard. The supplied
four-tail sum meets it. The entire four-element set is not necessary:
an antipodal pair alone also cancels. A single main-quartic times a
target-point term is already fixed by the FIRST-factor involution; a
single FIRST-plane tail term is generally not. These weighted controls
are formal cycle-group tests, not a claim that every weighting arises from
a genuine generic higher cycle.

## 3. Join and coarse localization

The two tautological line bundles descend to the original plane product.
Their projectivized sum upstairs is therefore a base change of the
projective-line bundle downstairs. Proper-flat cycle base change gives
`q_* psharp^* = p^* h_*`. The subsequent incidence map to the octic is
proper and is the same map on the punctured family as Theory266's join.
Consequently the zero odd curve cycle pushes to zero in `Z_2(Y)_Q`.

For an unsigned `M_i times p'_beta`, the projective-line bundle maps
birationally onto the cone joining that quartic and point: on the locus
where both coordinate blocks are nonzero, the two projective endpoints
and line coordinate are recovered. Thus each of the sixteen cone surfaces
has coefficient two. Intersections of cones are not extra surface terms.
An exceptional-source curve contracted to a point pair produces at most
a line under the join, and its surface push is still zero.

The cubical boundary is computed by closing the actual R-unit graph and
taking its zero-minus-infinity face. This remains valid on the singular
product and singular target via the direct cycle construction. It avoids
asserting an operational intersection product there. Comparison with the
regular source S uses the same generic higher cycle and proper
localization, not equality of arbitrary chosen closures. The cycle-level
zero claim refers to this pushed representative; the localization class
has no separately asserted canonical cycle representative on every model.

Constants, inverses, `R^m`, and `d R^m(t-2)^a` have the inherited
valuation `m+8a`. Such a scalar cannot change the zero coarse result.
The factor eight is base valuation, not another cover degree or central
component multiplicity. No spurious factor 128 is introduced.

## 4. Smooth-model boundary and source challenge

On Theory269's model the same punctured higher cycle has
`beta' = partial Xi_U in CH_2(Y')_Q`. Proper localization and the coarse
calculation give `pi_* beta'=0`. The inherited support quotient then gives
membership in the image of `CH_2(E)_Q` and zero common-open restriction.
This is a statement about the Chow CLASS; an arbitrary representative need
not literally have its support inside E.

There is also an abstract nonvanishing test now available. If beta' were
zero, exact higher-Chow localization would extend Xi_U to the smooth
total X'. The cycle class would extend, hence its cohomological residue
would be zero. The elevator theorem `limThm(a)` would force zero
singularity. This contradicts the inherited nonzero Kummer singularity of
the SAME Xi_U, which the modification does not change. Therefore beta'
is nonzero, provided the inherited Theory266 nearby result and source
foundations are retained. The separate source review checks this theorem's
hypotheses and distinguishes it from Sasaki's inapplicable dimension-
restricted comparison proposition.

The coarse singular total may admit an extension of the pushed cubical
cycle despite this obstruction on the smooth model. Conflating those
ambient categories would generate a false contradiction. Neither
exceptional support nor this nonvanishing supplies individual exceptional
surface coefficients, a regulator matrix on their strata, or a motivic
hypercover cocycle.

## Checks and residuals

Independent exact rational orbit checks on the current finite bookkeeping
kernel gave: 16 unsigned cone labels, total coefficient 32, zero odd
residual, zero residual for an antipodal-pair subset and for rational
pair-symmetric weights, and four residual terms after removing one
first-plane tail. These checks validate finite bookkeeping only; they do
not prove the geometric maps, flatness, or source theorems.

The next concrete mathematical input is an exceptional-stratum
representative of this now-detected nonzero support class, or an explicit
compatible motivic total cocycle with all restriction/Bloch-boundary
corrections. The generic extension route for Xi_U on the smooth total is
blocked by its nonzero boundary. All three standing Hodge hard gates
remain open; authoritative admission belongs to the main agent.
