# Theory262 — a genuine collision boundary on the inherited quotient family

Baseline `a2a15ffcd221b500a7f80146a6ccfe6a7800609e`; advisory mathematical
packet. `automatic_promotions = 0`. This reconstructs the semistable model
of the **same quotient curves** used by Theory248 and Theory249, supplies
its full reciprocal node-chart extension, and computes a new nonzero
higher-Chow localization boundary at their genuine excluded collision.
It does not resolve the octic fourfold or construct its singular join comparison.

Historical reopening: `theory249-hodge-agent.md`, Sections 2–3, already
contains the plane-curve and quotient-curve semistable components, the
reciprocal componentwise limits, quotient degrees, and the sixteen-line /
128-point octic obstruction. These are inherited mathematical results,
not Theory262 discoveries. They are reconstructed here because they are
necessary inputs to the new graph-unit boundary proof. The new result is
(9)–(12), with the node gluing (7) supplying a chain of actual geometric
maps rather than only componentwise cohomology. The source-role link is
the inherited `P44275` record.

## 1. The inherited family and the actual ramified cover

Retain Theory248's equations and choices:

\[
 D_t:\quad Y^2=1-tX^4-h(t)X^8,\qquad h(t)=1-t^2/4,
 \quad a^4h=1,\quad b=ia^2.
\]

The reciprocal isomorphism on the smooth locus is

\[
 j_t(X,Y)=(a/X,bY/X^4):D_t\longrightarrow D_{-t}.
\]

Compactify this **existing** parameter cover using `r=1/a`. Its equation is
`r^4=h(t)`. Near `p=(r,t)=(0,2)`, take the base

\[
 B=\operatorname{Spec}\mathbf C[r,t,(t+2)^{-1}]/(t^2+4r^4-4),
\]

or shrink it further without changing a neighbourhood of `p`.
The base is smooth at `p` and `r` is a uniformizer. Crucially,

\[
 (t-2)(t+2)=-4r^4,\qquad \operatorname{ord}_p(t-2)=4.       \tag{1}
\]

The four sheets over an ordinary `t` coalesce to one ramified point here;
they are not the four distinct unramified points above `t=0` from Theory261.
At the other collision use `(r,t)=(0,-2)` and invert `t-2` instead.

Let `z=1/X`, `v=Y/X^4` in the infinity chart of the proper double cover.
Then its equation is

\[
 v^2=z^8-tz^4-r^4.                                      \tag{2}
\]

Before the ramified base change, at `t=2` this is a tacnode at `z=v=0`:
`v^2=z^4(z^4-2)`. Its two local branches have the same tangent and intersection
multiplicity two. The original `t`-total surface is smooth there because the
derivative of `v^2-z^8+tz^4+1-t^2/4` with respect to `t` is `-1` at the point.
After base change (2) has a singular total space at `r=z=v=0`. Neither model
is already a regular semistable model at the collision.

## 2. Reconstructed explicit semistable charts

Blow up the point `(z,r)=(0,0)` on the ruled base
`P^1_X × B`. The normalized transformed double cover has the following charts.

On the tail chart `z=rw`, divide `v` by `r^2`, writing `v=r^2V`:

\[
 V^2=r^4w^8-tw^4-1.                                    \tag{3}
\]

On the other chart `r=zs`, put `v=z^2W`:

\[
 W^2=z^4-t-s^4,\qquad r=zs.                            \tag{4}
\]

On their overlap `w=1/s`, `V=W/s^2`; multiplying (3) by `s^4`
gives (4). Away from infinity retain the original affine `(X,Y)` chart.
For its overlap with (4), `X=1/z`, `Y=W/z^2`, `s=r/z`.
These substitutions also prove compatibility there.

Each new chart is finite free of rank two over the corresponding blown-up
base chart. The equations glue using the displayed square-factor changes of
the double-cover coordinate, giving a finite cover of the proper blowup and
hence a proper model `mathscr D_t → B`. It maps properly to the old double
cover by the displayed formulas, and is an isomorphism for `r != 0`.
Near the central fibre the charts are regular, as verified next; consequently
they give its normalized strict transform. No unspecified resolution theorem
is needed for this particular model.

At `r=0,t=2`, the two complete components are elliptic curves:

\[
 M:\quad Y^2=1-2X^4,\qquad
 T:\quad V^2=-2w^4-1.                                  \tag{5}
\]

The quartics have four simple roots. For a quartic `f=αx^4+β`, with
`αβ != 0`, the identity `f-(x/4)f'=β` proves coprimality of `f,f'`;
their smooth complete double covers of `P^1` therefore have genus one.
The node chart contains their two intersection points

\[
 z=s=0,\qquad W=\pm\sqrt{-2}.                         \tag{6}
\]

Since `2W != 0` there, `(z,s)` are local coordinates on the total surface
(with `t` determined by its base equation). The morphism is exactly `r=zs`.
The central fibre is reduced, both components have multiplicity one, and
they meet transversely at two distinct nodes. Away from the nodes the
smoothness of the quartics proves smoothness of the central morphism and
total space. Thus this is a regular **strict semistable curve** near the
central fibre. Its arithmetic genus is `1+1+(2-2+1)=3`, matching the smooth
genus-three fibre. The dual graph has two vertices and two edges, not a tree.

All formulas work at `t=-2` as well. The component equations then are
`Y^2=1+2X^4` and `V^2=2w^4-1`, and node values satisfy `W^2=2`.
The constructions are algebraic over `Q(i)` before adjoining the two node
labels; working over `C` retains all labels. Rational cycle coefficients do
not assert descent of the choices to `Q(t)`.

## 3. The reciprocal map extends and exchanges components

Over `r != 0` the inherited formula is

\[
 X'=1/(rX),\qquad Y'=iY/(r^2X^4),\qquad t'=-t.
\]

On the resolved charts it becomes regular:

\[
 \begin{array}{c|c}
 \text{source chart}&\text{target chart and map}\\ \hline
 \text{tail }(w,V)&\text{main }(X',Y')=(w,iV)\\
 \text{main }(X,Y)&\text{tail }(w',V')=(X,iY)\\
 \text{node }(z,s,W)&(z',s',W')=(s,z,iW).
 \end{array}                                           \tag{7}
\]

For example the target node relation becomes
`-W^2-s^4-t+z^4=0`, the negative of the source relation. Formula (7)
agrees on overlaps and extends `j_t` to an isomorphism of the two regular
semistable models. Composing with `j_-t` is the hyperelliptic involution,
not the identity; this supplies its regular inverse after that involution.
The main source component maps isomorphically to the target tail, and the
source tail to the target main. The two node labels are transported by
`W'=iW`, not merged.

The inherited involution `tau:X→-X,Y→Y` also extends. It acts in the
node chart by `(z,s,W)→(-z,-s,W)`, preserves each component and node, and
commutes with the reciprocal map. On both elliptic components it acts as
minus one on `H^1`: it sends the nonzero holomorphic differential
`dX/Y` or `dw/V` to its negative, and likewise on its complex conjugate.

## 4. A native boundary on a singular total product

Let

\[
 \mathcal P=\mathscr D_t\times_B\mathscr D_{-t},\qquad
 U=\mathcal P\setminus P_0,\qquad P_0=\mathcal P_{r=0}.
\]

The two curve models are regular but **their product is not**. At each pair
of nodes its local equation is `zs=z's'`, an ordinary threefold double
point. There are four such points. Away from those pairs at least one
factor is smooth over the base, so there are no further central total-space
singularities. The central fibre has four smooth normalization components
`M×M'`, `M×T'`, `T×M'`, `T×T'`; their Chow groups may not be identified
with a direct-sum Chow group of `P_0`.

The graph `Gamma_j` is nevertheless isomorphic to the regular source
`mathscr D_t`. It is flat over `B`, with central fibre

\[
 (\Gamma_j)_0=\Gamma_{M\to T'}+\Gamma_{T\to M'},          \tag{8}
\]

both coefficients one. It passes through the two matched node pairs, not
all four singular points. We do not need it to be Cartier in the singular
total product. On the smooth open `U`, its graph is a codimension-one cycle.

Take the nonconstant base unit `r` on `B\{p}` and pull it back to the
punctured graph. Push its actual cubical unit graph into `U`, and then apply
the rational projector `E=(1-tau_1^*)/2`. Equivalently,

\[
 \Xi= E[\Gamma_j|_U]\cdot\{r\}\in CH^2(U,1)_{\mathbf Q}.
                                                               \tag{9}
\]

This is an actual higher-Chow cycle: on each graph the rational function
`r` is invertible on `U`, so its internal cubical `0` and `infinity` faces
vanish there. It is decomposable by a unit on the total punctured family.
Proper pushforward can equally define (9), avoiding any operational
intersection product on the singular total product.

In the cubical `0-infinity` convention, localization gives

\[
 \boxed{\quad
 \partial\Xi=
 \frac12\left(
 \Gamma_{M\to T'}-\tau_1^*\Gamma_{M\to T'}
 +\Gamma_{T\to M'}-\tau_1^*\Gamma_{T\to M'}
 \right)\in CH_1(P_0)_{\mathbf Q}.\quad}                \tag{10}
\]

Proof directly on cycles: close each graph of the unit in
`mathcal P × (P^1\{1})`. Its boundary is the pushforward of `div(r)`
on the regular graph surface. At generic points of both components (8),
the order is one by `r=zs`. This proves (10), including signs and
multiplicities; the intersections of components add no new one-dimensional
boundary terms. It also gives the usual localization/product proof as a
second route. The singularity of `mathcal P` does not invalidate homological
higher-Chow localization and proper pushforward.

The degree is important: `dim U=3`, so (9) is `CH^2(U,1)=CH_1(U,1)`;
the target is `CH_1(P_0)` on a dimension-two singular fibre. Its Borel–Moore
degree is two; the source higher-Chow realization degree is three. This is
not the octic `CH^3(.,1) → CH_2(.)` boundary of Theory261.

### Nonzero in the actual Chow group, not only a labelled precycle

For a central product component `E_1×E_2`, project the class of a curve to
`H^1(E_1,Q)⊗H^1(E_2,Q)`. This yields a well-defined detector on `CH_1(P_0)`:
lift a curve not in the conductor to its unique product component and send
every conductor curve to zero. Indeed, conductor curves are horizontal or
vertical (`E×{node}` or `{node}×E'`), so their primitive tensor projection
is zero. Every rational-equivalence relation on the two-dimensional `P_0`
is a divisor of a rational function on one of its integral surface
components. Its cohomology class on that component vanishes; changing the
assignment of conductor terms does not change the projection. Thus the
detector descends without assuming a direct-sum Chow decomposition.

The primitive component of the graph of an isomorphism of elliptic curves is
nonzero: its corresponding map on `H^1` is invertible. On that primitive
part `tau_1^*=-1`, so `E` preserves the entire graph component. Therefore
both the `M×T'` and `T×M'` detectors of (10) are nonzero. In particular

\[
 \partial\Xi\ne0,\qquad \Xi\ne0.                        \tag{11}
\]

This does not claim that the two graph classes are independent in every
other quotient, or that a future fourfold join preserves them.

### Unit, branch, and ramification controls

For `c != 0` and integers `m,a`, use the actual unit
`u=c r^m(t-2)^a` on the punctured local base. Equations (1), (8) imply

\[
 \partial(E[\Gamma_j]\cdot\{u\})=(m+4a)\,\partial\Xi.   \tag{12}
\]

Thus `r^-1` reverses the sign, a constant such as `2` has zero boundary,
`t-2` gives four times (10), and `r^4/(t-2)=-(t+2)/4` has zero boundary.
The coefficient four belongs to the valuation of the **unit**, not to a
nonreduced component of the semistable fibre. Near a node
`dlog(r)=dlog(z)+dlog(s)`, so the elementary logarithmic residues of `r`
on the graph components are both one. This is an explicit logarithmic-form
calculation, not a constructed limiting mixed-Hodge or full singular
Deligne-regulator comparison.

On a smooth fibre a product-compatible regulator is of the expected form
`log(u(r)) cl(E Gamma_j)` in its degree-three, twist-two Deligne target,
with branch changes and period normalization retained. No finite limit,
indecomposable regulator, singular motivic-cohomology lift, or regulator
matrix at the central fibre is asserted.

## 5. Why this is not yet an octic collision boundary

The inherited octic is

\[
 F_t=x_0^8+x_1^8+t x_0^4x_1^4-x_2^8
      +x_3^8+x_4^8-t x_3^4x_4^4-x_5^8.
\]

At `t=2` its singular fibre locus is exactly the union of sixteen lines

\[
 x_2=x_5=0,\quad x_0=\zeta x_1,\quad x_3=\xi x_4,
 \qquad \zeta^4=-1,\quad\xi^4=1.                         \tag{13}
\]

This follows from the six fibre partial derivatives, not from a numerical
dimension count. The four lines at each of the eight end points may meet,
but on each line the **total `t`-family** has the additional derivative

\[
 \partial_tF=x_0^4x_1^4-x_3^4x_4^4=-(x_1^8+x_4^8).
\]

Its vanishing requires `x_1/x_4` to be one of the eight roots of `rho^8=-1`.
Both coordinates are nonzero, so no end point is counted. Different lines
are then disjoint at those points: their two coordinate ratios recover
`zeta,xi` uniquely. There are exactly `16×8=128` singular points of the
original total space over `t=2`. At `t=-2` interchange the two fourth-root
signs; the same count holds.

On the actual compactified cover `r^4=1-t^2/4`, `dt/dr=0` at `r=0`.
Consequently the ramified total octic is singular along **all sixteen**
lines (13). It is not regular, and no strict semistable reduction of it is
constructed here. Even the simpler local base change `xy=r`, `r=u^e`
produces a singular total space `xy=u^e` when `e>1`; base change alone is
not a resolution.

The original plane-octic factors have a different inherited model. At `t=2`,
`C_t:(x^4+y^4)^2=w^8` has two smooth quartic components
`x^4+y^4=±w^4`; they meet at the four points `w=0,x^4+y^4=0`, with
intersection multiplicity four. Its original `t`-total is regular at those
points because `x^4y^4 != 0`. Theory249 already constructs their regular
semistable model after `h=R^8`: two genus-three quartics and four genus-three
tails, with eight nodes. It also gives the degree-four maps from the two
quartics to the finite quotient component and the degree-two maps from the
four tails to the tail quotient component. Thus neither the plane-factor
model nor its componentwise quotient maps should be listed as absent.

The relation to the present base is `r=R^2`. Base change of our quotient
nodes produces `zs=R^2`, with an `A_1` total-space point; inserting a rational
bridge at each node gives the regular refined model, as already noted in
Theory249. The present exact graph boundary is on the smaller `r`-model.
To use the inherited plane-factor model, one must retain that base change
and the extra components, extend/check the complete quotient diagrams across
nodes, and establish the appropriate flat pullback or refined intersection
and proper join maps on compatible models. A list of component degrees does
not certify all those maps. The singular fourfold componentwise comparison
and its nonvanishing remain the genuine producer obligations.

A horizontal closure of the old graph-join cycle can of course be taken in
a proper singular octic model, and localization yields its abstract
specialization cycle with scheme-theoretic lengths. What is missing is an
explicit componentwise semistable fourfold description and a checked
pull/push comparison from (10), including nonvanishing. We do not deny the
existence of a closure or replace that missing adapter by a curve statement.

## 6. Evidence and successors

`apoly/theory262_semistable.py` exports:

- `semistable_quotient_charts(central_t=±2)`: nine exact Laurent-polynomial
  identities, two components, two nodes, reciprocal chart maps and guards.
- `graph_unit_boundary(m,a,c, central_t=±2)`: explicit signed graph cycles
  with valuation `m+4a`, the correct homological target, and wrong-carrier
  rejection. It does not accept an arbitrary labelled cycle packet.
- `octic_collision_packet(central_t=±2)`: explicit cyclotomic coordinates
  for the sixteen lines and 128 distinct total-space singular points, with
  ramified versus unramified distinction.
- `nodal_ramification_guard(e)`: exact origin Jacobian for `xy=u^e`.

Seventeen tests pass, including independently evaluated strict transforms,
all five nontrivial gradients at all 128 points in both collisions,
coefficient/constant/inverse-unit controls and detached outputs. The proof
of geometric existence, Chow nonvanishing and local-to-global boundaries is
the mathematical argument above, not a consequence of tests or source
proximity. There is no Lean proof or automatic atlas promotion.

The strongest new successor is to bind the inherited degree-eight quotient
component maps to compatible node-resolved models and prove a
specialization-compatible join map from this explicit nonzero boundary.
An orthogonal successor is an honest singular motivic-cohomology/hyperresolution
comparison, which must not be silently identified with homological Chow.
No standing classical-Hodge hard obligation is discharged.
