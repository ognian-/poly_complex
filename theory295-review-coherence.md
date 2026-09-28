# Theory295 — independent all-arity coherence review

Baseline `c4996fefc4a6a92a3be6655652651d16dc997d08`; reviewer
`t295_correspondence`; 2026-09-28. Advisory review only,
`automatic_promotions=0`. Reviewed-file SHA-256 values and new finite checks
are frozen in the companion JSON. No authoritative implementation or proof
file was edited during this review.

## Verdict and exact scope

**Accept the written all-arity theorem and its implementation, with the
stated boundaries. No mathematical or implementation fix was found.** The
quantifier is supplied by the obstruction-contraction argument, not by
extrapolating the new arity-six/eight checks. The theorem is over Q, for
ordered intervals/triangles and their specified finite face-gluings, and
natural only for increasing face inclusions. It gives a differential
coalgebra isomorphism on finite tensor words/direct sums. It gives neither
a continuous naive completed-bar map nor a higher-dimensional or arbitrary
vertex-permutation-natural comparison. The literal service cap of 12 is an
operational guard, not the mathematical arity bound.

This review takes the already established Theory294 lower comparison seed
as input. It checked literal preservation and read its implementation; it
did not repeat the complete inherited lower-arity campaign. It is not a
Lean/kernel verification or exhaustive triangle computation at new arities.

## 1. Polynomial contraction and transferred structure

The all-polynomial repair in section 2 is valid. For a one-form, the stated
Stokes sign gives `h_j h_i(d alpha)=A_j-A_i+c_ij`; the barycentric sum then
cancels the `d lambda_i A_i` terms. For a two-form the oriented sum
`B_01-B_02+B_12` is the integral over the full triangle. The remaining
coefficient is precisely the normalized Whitney top form `2 dx wedge dy`.
Face restriction proves `IH=0`; the listed evaluations on Whitney generators
prove `HW=0`. Consequently `dH^2-H^2d=0`; in dimension two the only possible
nonzero `H^2` output is a constant function with zero vertex values, hence
zero. There is no remaining polynomial-degree cutoff in this argument.

I checked the convention against Cheng–Getzler's pinned
[math/0610912v2](https://arxiv.org/html/math/0610912v2), Definitions 1–2 and
Theorems 6 and 10. Under `|sa|=|a|-1`, their contraction convention becomes
`DH+HD=WI-1` for `D=-d`; their product conversion gives
`T(A,B)=(-1)^|A| A wedge B` in ordinary form degree. The local recursion
therefore uses the correct homotopy and product signs. Every fixed arity has
finitely many trees. The source supplies the transfer theorem and unital
criterion, while the native polynomial identities supply its local premises.

## 2. Obstruction recursion, signs, normalization and faces

Writing `delta U=b1 U-(-1)^|U| U D`, the comparison residual has the form
`delta f_n-R_n`. The implementation's source-insertion and target-product
signs agree with this identity. Its use of only comparison components of
arity below n makes the recursion well-founded. At fixed arity, interval
values are constructed before triangle boundary values.

The coderivation identity `B_A E+E B_W=0`, with
`E=B_A F_<n-F_<n B_W`, proves `delta R_n=0`. Subtracting the boundary
extension differential preserves closedness. Restrictions of the resulting
obstruction are zero by the lower-dimensional equation, so the obstruction
lands in the top relative cochain line, whose differential is zero. Unit
normalization follows from the adjacent binary-insertion cancellation,
including the odd shifted degree of the unit; endpoint terms cancel the
target multiplication. Thus the obstruction factors through the tensor
power of `ker epsilon`, not just through a selected sample of inputs.

The crucial independent sign check is:

```text
q = id - unit epsilon,       ds+sd=q,
K = -s on the first shifted normalized factor,
DK+KD=id,
|O|=1 and delta O=0  =>  delta(OK)=-O,
f_n=t_n-OK.
```

Accordingly the top coefficient is `O(s q a1,q a2,...,q an)`, exactly as
implemented. Koszul cancellation removes the other-factor terms in
`DK+KD`. Although the cone uses vertex 0, it does not have to commute with
every face: the correction has zero proper-face restriction, and `t_n`
already has the prescribed face values. This distinction avoids a false
vertex-permutation naturality claim. Zero degree-zero higher components
also agree with all vertex restrictions.

## 3. Inverse, direct sum, completion and lower preservation

Ordered partitions define a coalgebra map without additional signs because
all shifted Taylor components have degree zero. Its difference from the
identity strictly lowers word length. The geometric-series inverse is
therefore finite on each finite word, and the implementation's Taylor
recursion solves `F G=id`; local nilpotence then gives `G F=id` as well.
The empty word is retained. There is no illegitimate infinite sum in this
direct-sum argument. Higher components have zero degree-zero output, so
every vertex augmentation and its augmentation ideal are preserved.

The completion warning is necessary and correct. The interval identities
`f_n(u,...,u)=u/n!` and `g_n(u,...,u)=(-1)^(n+1)u/n` imply that arbitrarily
long words contribute to tensor length one. Thus no neighborhood `F^N` is
sent into `F^2` for the decreasing word-length topology. This disproves
continuity for that topology, not the possibility of an additional
filtration or an analytic completion. The separate reversal hostile at
arity two correctly excludes arbitrary vertex permutations.

For `n<=5`, `f` and `inverse_f` dispatch directly to the frozen functions;
this is stronger than agreement of selected numerical values. The new `b`
calls the same inherited rooted-tree kernel. The new deterministic sample
in section 4 additionally checks both dispatch object identities and `b`
equality in dimensions one and two at every arity 1 through 5.

## 4. New orthogonal finite validation

I ran ten triangle fixtures, five at each of arities 6 and 8. These add
top-cell-first and multiple-top/vertex patterns to the author's validation.
Let `e0,e1,e2` be vertex basis cochains, `e3,e4,e5` the edges in increasing
order, and `e6` the oriented top basis cochain. The five fixture families are

```text
(e6,e5,...,e5),
(e0,e6,e6,e4,...,e4),
(e6,e1,e6,e3,...,e3),
(e6,e6,e2,e5,...,e5),
((5/7)e6,(-2/3,4/5,1/2),(-3/11)e6,
 (2/5,-1/3,4/7),...,(2/5,-1/3,4/7)).
```

All 20 directed morphism equations, 20 directed inverse equations, 60
directed edge restrictions, ten obstruction-cocycle equations and ten
coderivation-square equations passed exactly over Q. The run took
136.044 seconds. For example the top-first values were `1/720` and
`1/40320`; the dense two-top values were respectively
`-103908567209/92417371200000` and
`-45643361770269833/27232458739920000000000`.

The companion freezes every output and fixture description. These checks
use the implementation's independent residual evaluators, not a second
independently coded mathematical implementation. They stress signs and
mixed degrees but do not prove the all-arity theorem. No complete old
report was replayed as a trust ritual.

## 5. Secondary Work2 integral-Gysin premise

The claimed integral retraction is valid. Let `pi:X->Spec C` and set
`L(alpha)=pi_*([E_x] cup alpha)`. For `z in CH^2(C,3)`, integral products and
the projection formula give

```text
L([D] cup pi^*z)
 = pi_*([E_x] cup [D]) cup z
 = deg(E_x.D) z = z.
```

This uses a degree-one transverse intersection, so no division or
rationalization can destroy the relevant 2-torsion. It is a homology-group
map, not an everywhere-defined intersection on arbitrary cubical chains.
The explicit chain reduction to `T=C eta+eta C` and the unresolved
vanishing/nonvanishing of that specific class remain distinct claims.

Two independently inspected primary references support the integral premise:

- Bae–Schmitt, [arXiv:2107.09192v1, Appendix A](https://arxiv.org/html/2107.09192v1),
  explicitly starts with Z coefficients. Definition A.1 constructs regular
  embedding Gysin pullback; equations (50) and (51), the latter in Lemma A.2,
  give the divisor projection formula and divisor intersection identity.
- Fu–Nguyen, [Documenta Mathematica 24 (2019), section 2.2](https://ems.press/content/serial-article-files/26493),
  Remark 2.4 and Proposition 2.5 explicitly retain integral coefficients
  for compatibility with ordinary Chow intersection and the projection
  formula. A citation only to a rationalized product theorem would not
  suffice here.

Recommended documentation enrichment, not a mathematical correction: attach
these precise integral references to Work2's final general attribution.
This review does not identify `T` with the nonzero torsion class, construct
its regulator, fill it by a four-chain, or settle the original `Z`.

## Remaining review boundary

No fix requested. Acceptance is conditional only on the explicitly inherited
lower comparison seed and the standard source-verified transfer/intersection
inputs, with all native conversions above inspected. Atlas adjudication
remains with the main agent. Higher simplex dimensions, geometric partial
cochains, stronger naturality and alternative completed-bar topologies are
separate frontiers, not hidden consequences of this review.
