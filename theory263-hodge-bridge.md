# Theory 263: the quadratic bridge refinement preserves the odd graph boundary

Baseline `c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9`.
Authority: new native mathematical argument with exact chart/valuation checks,
advisory pending main-agent adjudication; not Lean verified.
`automatic_promotions = 0`.

## 1. Precise new input and output

Theory249 already constructed the plane-factor semistable model on the
eighth-root base and noted the quotient's rational bridges. Theory262 supplied
the full reciprocal node extension and a nonzero graph-unit boundary on the
smaller fourth-root base. We do not claim either result anew.

Write the smaller base as

\[
B: t^2+4r^4-4=0,
\qquad B':t^2+4R^8-4=0,
\qquad g:B'\longrightarrow B,
\quad r=R^2.
\]

Work near either labelled point `t=c`, `c=2` or `-2`, with `t+c`
invertible, over `C` and with rational cycle coefficients. The base morphism
is finite flat of degree two and is étale away from `R=0`. Let `D,D'`
denote Theory262's proper regular semistable models of `D_t,D_{-t}`,
with reciprocal `j:D→D'` and involution `τ`. At either of the two source
nodes their coordinates are

\[
zs=r,\quad W^2=z^4-t-s^4,\quad
j:(z,s,W)\mapsto(s,z,iW),\quad
\tau:(z,s,W)\mapsto(-z,-s,W).
\tag{1}
\]

The new construction resolves the two nodes after `r=R²`, extends these maps
over the two rational bridges, and proves the actual proper-pushforward /
localization compatibility for the resulting graph-unit classes. The source
and target are named homological Chow groups on these curve products, not
the octic fourfold or a singular regulator receiver.

## 2. Explicit proper resolution and map lifts

The base-changed node is `zs=R²`. Blow up its closed singular point. The
strict transform is covered by

\[
\begin{array}{c|c|c}
\text{chart}&\text{contraction}&\text{base map}\\\hline
(z,a)&s=za^2&R=za\\
(s,b)&z=sb^2&R=sb
\end{array},
\qquad ab=1\text{ on the overlap}.
\tag{2}
\]

The nominal `R`-chart has `z=Ru,s=Rv,uv=1`, so is already covered by the
two charts. The remaining double-cover equations are, respectively,

\[
W^2=z^4(1-a^8)-t,
\qquad W^2=s^4(b^8-1)-t.
\tag{3}
\]

At the exceptional locus `W²=-c`, so `2W≠0`; also `2t≠0` on the
base. Consequently `(z,a)` or `(s,b)` are étale local coordinates on the
strict transform. Formula (2) makes its central fibre reduced and nodal.
The exceptional curve `B_λ` over the node `W=λ` is `P¹`, with coordinates
`a,b=1/a`; it joins the two strict elliptic components. Doing this at both
nodes produces a proper regular semistable curve `\widetilde D→B'` with
components `M,T,B_+,B_-`, genera `1,1,0,0`, and four nodes. Its dual graph
is the subdivision of the two-edge cycle, so arithmetic genus is still three.

These local constructions glue to the proper blowup of the two singular
points, identical off the nodes. They give the contraction
`κ:\widetilde D→D×_B B'`; the target factor has the analogous contraction.
No resolution of the product total space is being claimed.

Both maps in (1) preserve the singular centers and therefore lift to the
blowups. More explicitly, the source `z`-chart maps under `j` to the target
`s'`-chart by

\[
s'=z,\quad b'=a,\quad W'=iW,\quad t'=-t.
\tag{4}
\]

The analogous opposite-chart formula agrees on the overlap. In the same
`a`-coordinate convention on each bridge this reads

\[
j:B_\lambda\longrightarrow B'_{i\lambda},\quad a' =1/a;
\qquad \tau:a\mapsto-a.
\tag{5}
\]

The involution in the source `z`-chart is `(z,a,W)↦(-z,-a,W)` and fixes
`R`. It commutes with the lifted reciprocal. The reciprocal squared is the
hyperelliptic involution, **not** the identity; in particular it sends the
node label `λ` to `-λ` after two applications. All node labels and the
choice `i` are retained.

## 3. Graph-unit localization with all bridge terms

Put

\[
\widetilde P=\widetilde D\times_{B'}\widetilde D',\quad
\widetilde U=\widetilde P\setminus\widetilde P_0,\quad
f:\widetilde P\longrightarrow P=D\times_BD'.
\]

The map `f` is proper and on the punctured family it is the finite étale
degree-two base change. The total product can remain singular; the lifted
graph `\widetilde Γ` is nevertheless the regular surface `\widetilde D`.
Its central fibre has the four graph components, all with multiplicity one,

\[
\widetilde\Gamma_0=
\Gamma_{M\to T'}+\Gamma_{T\to M'}+
\Gamma_{B_+\to B'_{i+}}+\Gamma_{B_-\to B'_{i-}}.
\tag{6}
\]

For `E=(1-τ_1^*)/2` define the genuine cubical graph-unit class

\[
\widetilde\Xi_R=E[\widetilde\Gamma|_{\widetilde U}]\cdot\{R\}
\in CH^2(\widetilde U,1)_{\mathbb Q}=CH_1(\widetilde U,1)_{\mathbb Q}.
\]

The same direct closure-of-unit-graph argument as Theory262 gives, in its
`0−∞` face convention,

\[
\partial\widetilde\Xi_R=\widetilde\beta
 :=E\widetilde\Gamma_0\in CH_1(\widetilde P_0)_{\mathbb Q}.
\tag{7}
\]

Indeed `R=za` has order one along both axes in each resolution chart.
This checks all exceptional and strict component multiplicities. Nodes are
zero-dimensional and add no new one-dimensional terms to this divisor.
Proper push of the unit graph constructs the class without an operational
intersection product on a singular total space.

For any `u=d R^m(t-c)^a`, with `d∈C*` constant and `m,a∈Z`, the exact base
equation gives

\[
\operatorname{ord}_{R=0}(t-c)=8,
\qquad
\partial(E[\widetilde\Gamma]\{u\})=(m+8a)\widetilde\beta.
\tag{8}
\]

The executable receipt restricts the constant to exact nonzero rationals;
the native proof permits every nonzero complex constant. Negative exponents
reverse signs; a constant has zero boundary. The coefficient eight is a
valuation of a unit, not a component multiplicity.

## 4. An extra cancellation: the odd bridge classes vanish in Chow

Retaining bridge cycles before simplification matters. On
`B_λ×B'_{iλ}≅P¹×P¹`, the reciprocal graph and its first-factor translate
are `ab=1` and `ab=-1`. In homogeneous coordinates, the rational function

\[
F=\frac{A_0B_0-A_1B_1}{A_0B_0+A_1B_1}
\]

has divisor `Γ(ab=1)−Γ(ab=-1)`. Both sections have bidegree `(1,1)`,
have no common curve component, and no extra divisor at infinity. Pushing
this principal-divisor relation from the integral surface
`B_λ×B'_{iλ}` into `\widetilde P_0` proves

\[
E[\Gamma_{B_\lambda\to B'_{i\lambda}}]=0
\quad\text{in }CH_1(\widetilde P_0)_{\mathbb Q}.
\tag{9}
\]

Thus the refined **odd Chow class** can be represented by only the two
elliptic graph differences, even though its defining divisor has all four
components. No direct-sum decomposition of the singular-fibre Chow group is
used. Without the odd projector the bridge terms are not thereby declared
zero; they are removed only by the proper dimension-drop pushforward below.

## 5. Proper localization and the ramification coefficient

Let `β=∂Ξ` be the nonzero Theory262 boundary. Each strict elliptic graph
maps isomorphically onto its old graph. Each bridge graph maps to its matched
node pair, so its one-cycle pushforward is zero by dimension drop. Since
the maps commute with `τ`, at the actual Chow-group level

\[
f_{0*}\widetilde\beta=\beta\ne0.
\tag{10}
\]

In particular `\widetildeβ≠0`; this is not only labelled cycle bookkeeping.
The inherited nonvanishing detector is used as a necessary input to this new
proof, not replayed as a trust ritual.

For the old class `Ξ=E[Γ]{r}`, its flat pullback on the punctured smooth
family is represented by `E[\widetildeΓ]{R²}`. Therefore

\[
\partial f_U^*\Xi=2\widetilde\beta,\qquad
f_{0*}\partial f_U^*\Xi=2\beta
 =\partial f_{U*}f_U^*\Xi.
\tag{11}
\]

The last equality can be proved in two compatible ways. First, close the
actual unit graphs, compute `div(R²)`, and push each component as above.
Second, proper pushforward commutes with homological higher-Chow
localization, while finite flat degree-two pull/push on `U` is multiplication
by two. This supplies the specified proper localization square

\[
\begin{array}{ccc}
CH_1(\widetilde U,1)&\xrightarrow{\partial}&CH_1(\widetilde P_0)\\
f_{U*}\downarrow&&\downarrow f_{0*}\\
CH_1(U,1)&\xrightarrow{\partial}&CH_1(P_0).
\end{array}
\]

For the old unit `d r^m(t-c)^a`, the refined boundary coefficient is
`2m+8a=2(m+4a)`. This is the exact base-change/specialization compatibility
on the requested same quotient family. We claim no ordinary flat pullback
on the **reduced singular central fibres**; ramification and exceptional
contraction are precisely why that shortcut is unavailable.

## 6. What the literature contributes, and what remains

The pinned `2609.26239` theorem concerns proper smooth DM families over a
smooth base, labelled relative SNC boundary and fixed pole orders. Its
arbitrary base-change assertion is internal to that smooth family. The paper
expressly excludes degenerate central fibres. Our nodes have `R=za`, so the
relative morphism is not smooth at `z=a=0`; the curve product is also singular.
There is no supplied Landau–Ginzburg potential/Yu complex or regulator adapter.
Consequently that source does **not** prove (7)–(11). It served as the
challenge that led to the separate native construction above.

Theory249's plane-factor model uses exactly this `B'` base, but its
componentwise degree-four and degree-two quotient maps still need their full
node-level extension into this refined target and a compatible fourfold
join. We have now made the **target quotient model, reciprocal, odd bridge
cancellation and localization pushforward** explicit. We have not supplied
the source plane-cover node maps, semistable octic resolution, join pull/push,
fourfold nonvanishing, limiting mixed-Hodge comparison or singular regulator.
No standing Hodge hard obligation is discharged.

Validation: 11 tests in `tests/test_theory263_hodge_bridge.py` pass. They check
eight exact Laurent-polynomial identities, both collisions, independent
overlap substitutions, bridge inversion/sign, signed unit valuations,
ramification-two coefficients, dimension-drop bookkeeping, constant/inverse
controls, rejected wrong carriers and detached outputs. Their authority is
computational receipt; the geometric and Chow claims are the derivation above.
