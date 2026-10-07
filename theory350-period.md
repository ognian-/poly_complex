# Theory350 coupled retained-period geometry

Theory349's sharp **restricted-circle** hostile has unrestricted distance
`55/648`, exactly one quarter of its circle-algorithm distance `55/162`.
The producer spreads its defect through all four directions of the actual
retained complex, and supplies an integral cochain and an actual retained
two-cochain primitive for the class comparison. More generally, it proves
the exact distance of a one-parameter affine family in the rank84 period
torus. This is a receiver-local discovery from the previously open coupled
curl frontier; it does not replace the global bounds `[10/81,55/162]`.

Code: [apoly/theory350_period.py](apoly/theory350_period.py).
Independent incidence and hostile checks:
[tests/test_theory350_period.py](tests/test_theory350_period.py).
Addressed constructions and cut/cycle certificates:
[theory350-period-evidence.json](theory350-period-evidence.json).
Authority is a written mathematical proof with exact rational construction
checks; no Lean/kernel verification or automatic promotion is claimed.
`automatic_promotions=0`.

## Receiver and theorem

Keep the retained ranks `(81,324,486,324)`, primitive top rank84 and **C4=0**.
The named cycles `B_v` are the existing81 attachment cycles, with their one
relation `sum B_v=0`; they are not boundaries in this receiver. Its four
primitive coordinate tori remain `T_j`, with increasing primal orientation
and missing axis `j`. The signed torus flux is

\[
 \Phi_j(f)=(-1)^j f(T_j).
\]

Use the cell infinity norm and the original periods modulo integers. A lift
`g` of `f` must change **all85 entered periods** integrally; equivalently,
`g-f=J+delta h`, where `J` is an integral retained three-cochain and `h` is
an actual retained two-cochain. This is the primitive integral statement of
Theory348, not an inference from rational rank or an adjoining of four-cells.

Let `F` be any real subfield. Fix a distinguished axis `a`. Suppose the81
attachment phases of `f` are all `1/3`, the other three signed torus phases
are zero, and `Phi_a(f)=t mod Z`. Write `d(t,Z)` for its centered absolute
phase. Then the **unrestricted** period-class distance is

\[
 \boxed{\operatorname{dist}([f],0)
       =\frac1{12}+\frac{d(t,\mathbb Z)}{108}.}             \tag{1}
\]

The same theorem applies to all attachment phases `2/3` by negating `f`.
In particular, the family maximum is `19/216`, strictly smaller than the
previous global lower example `10/81`. Thus this family cannot settle the
whole rank84 covering radius. The executable adapter takes rational addressed
cochains, checks every family guard, and does not apply (1) to a generic
retained input.

The original restricted hostile has axis0 signed coefficients
`f_0(v)=v_0/3+1/162`, with other directions zero. Its signed torus phase is
`t=27/162=1/6`. Formula (1) gives `55/648`. This is exactly the original
cochain, not a changed period normalization or a different receiver.

## Explicit coupled producer

Choose the centered representative `-1/2 <= t <= 1/2`. Address a primal
three-cell missing axis `j` at `v` by its signed dual edge value
`G_j(v)=(-1)^j g(v,hat j)`. The oriented dual edge goes from `v-e_j` to `v`.
Set `chi(v)=v_0+v_1+v_2+v_3 mod3`, and define

\[
 G_j(v)=
 \begin{cases}
  1/12+t/108,&\chi(v)=0,\\
 -1/12+t/108,&\chi(v)=1,\\
  5t/54,&\chi(v)=2,\ j=a,\\
 -t/54,&\chi(v)=2,\ j\ne a.
 \end{cases}                                             \tag{2}
\]

The actual inherited incidence gives
`g(B_v)=sum_j(G_j(v+e_j)-G_j(v))`. Summing (2) over its four directions at
the three colors gives respectively `-2/3,1/3,1/3`. All81 attachment phases
are therefore `1/3`. On any coordinate hyperplane there are nine vertices
of each color; its flux is `9(A+B+C_j)=t` for `j=a` and zero otherwise.
The exact four signed torus phases are correct. The other phase family is
produced by multiplying the entire cochain by `-1`.

The largest magnitude in (2) is exactly `1/12+abs(t)/108`; the color2 values
have magnitude at most `5/108`. This proves the upper half of (1).
On an axis other than `a`, the three phases along a coordinate circle are
different. Hence the construction is not obtainable by integral cell changes
and the parallel-circle circulations used in Theory349. It uses genuinely
coupled directions; it does not claim to optimize every dimension of the
full rank240 retained coboundary space.

For an arbitrary entered representative in this family, the implementation
computes all85 differences `n`, builds `J` from the inherited **integral**
omitted-root dual, sets `w=g-f-J`, and takes `h=H_2^* w`. It verifies
`delta h=w` on all324 actual cells. It also verifies that `g-J=f+delta h`
has exactly the original81-entry attachment defect in the completed
incidence used only as a diagnostic. No completed filler is inserted.
The cochain need not have the original axis-only coefficient presentation.

## A low-radius cut forces a maximum independent set

For the lower bound, let `g` be **any** lift of the family class, without
restricting its curl directions or integral shifts. Negate first in the
`2/3` phase case. If its norm is at least `2/21`, it already exceeds (1),
since `19/216 < 2/21`.

Suppose instead `r=norm(g)<2/21`. Every attachment cycle has eight cells.
Its period has phase `1/3` and absolute value at most `8r<16/21`, so the
only possibilities are `1/3` and `-2/3`. Their sum is zero. Exactly27
vertices therefore have period `-2/3`; call that set `N`.

If two members `v,w` of `N` are adjacent, their actual attachment cycles
share one cell with opposite coefficients. The literal cycle `B_v+B_w`
has cell l1 norm14 and pairing `-4/3`, forcing

\[
 r\ge(4/3)/14=2/21,
\]

a contradiction. Thus `N` is independent in the dual graph `H(4,3)`.
Every coordinate circle is a clique of three vertices; its27 circles give
the upper bound27 for an independent set. Our set meets every circle in
exactly one vertex.

## Order3 Latin rigidity, proved locally

Every maximum independent set in `H(4,3)` has the form

\[
 N=\{v: \sigma_0v_0+\sigma_1v_1+\sigma_2v_2+\sigma_3v_3=c\},
 \qquad \sigma_j\in\{+1,-1\}.                            \tag{3}
\]

Here is a complete argument. Project along one axis: the set is the graph
of a function `f:F_3^3->F_3`, and meeting every other coordinate circle once
means that this function is bijective in each argument. Every permutation
of `F_3` is affine, `x -> b+sigma x`. In any two-dimensional slice, if two
parallel rows had different slopes, their difference would be a nonconstant
affine function and vanish in some column, contradicting the column
bijection. All row slopes coincide; the row translations are distinct and
therefore affine in the other coordinate. Every two-dimensional slice is
affine with both slopes nonzero. Consequently the first difference along
any coordinate is independent of every other coordinate. It follows that
the whole function is a constant plus a sum of three nonzero coordinate
slopes. Taking its graph proves (3).

Simultaneous sign reversal gives the same set. Fixing `sigma_0=+1` leaves
24 distinct sets, three offsets for eight sign choices. The evidence gives
all24 actual vertex sets and their108-cell layer cycles. The tests independently
enumerate all12 Latin squares of order3 and verify that they are exactly
the affine squares. That finite check supports the first lemma; the written
coordinate-independence argument proves the higher-dimensional statement.
This is not an unexplained exhaustive classification of arbitrary subsets.

## Literal108-cell cycles and the flux obstruction

Use (3) to color vertices by `chi(v)=sum sigma_j v_j-c`, with `N` at color0.
Reorient each axis so a forward edge increases this color. Let `Y_k` be the
sum of its signed edge values over forward edges ending at color `k`.
There are108 edges in each layer. Summing divergences over the three colors
gives the exact equations

\[
 Y_1-Y_0=-18,\qquad Y_2-Y_1=9,\qquad Y_0-Y_2=9.           \tag{4}
\]

Each color has nine vertices in any coordinate hyperplane. Its divergence
sum in that hyperplane is zero. Summing the native divergence formula across
such a hyperplane shows that the three parallel axis fluxes are equal.
Thus the sum of all reoriented edge values is

\[
 Y_0+Y_1+Y_2=3\sum_j\sigma_j\Phi_j(g)=3S.                 \tag{5}
\]

Equations (4)-(5) yield `Y_0=9+S`, `Y_1=-9+S`, `Y_2=S`. Since the original
three other torus phases vanish, `S=sigma_a t+integer`. Consequently

\[
 r\ge\frac{\max(|9+S|,|-9+S|)}{108}
   =\frac1{12}+\frac{|S|}{108}
   \ge\frac1{12}+\frac{d(t,\mathbb Z)}{108},              \tag{6}
\]

which proves (1) for **every** possible unrestricted lift.

These are actual retained cycle pairings. The layer cycle `Z_k` contains
the108 cells whose forward endpoint has color `k`, with coefficient
`sigma_j(-1)^j` in the primal orientation. Its boundary is zero. One proof
is to choose a periodic function `u:F_3->Q` satisfying
`u(q)-u(q-1)=1_(q=k)-1/3`. Then the signed layer coefficients are a constant
axis one-form plus the gradient of `u(chi)`. Equivalently, if `Q_j` is the
sum of all three parallel coordinate tori,

\[
 Z_k=\tfrac13\sum_j\sigma_j Q_j-\sum_v u(\chi(v))B_v.
\]

Both summands are combinations of the already retained3cycles. The left
side is an integral addressed chain with l1 norm108. The code checks its
literal boundary and primitive integral coordinates; no retained four-cell
is created. For the producer (2), its three actual pairings are
`9+t,-9+t,t`. For arbitrary low-radius candidates the adapter reconstructs
their maximum independent set and checks the same identities with their
actual signed fluxes, after an85-period class comparison.

## Guards, validation and successor frontier

The JSON-native mode `coupled-latin-period-lift` consumes explicit retained
receiver, distinguished axis, omitted root and324-address rational rows.
It rejects generic attachment phases, a nonzero other torus phase, completed
receiver casts, floats, booleans, duplicate/illegal addresses and invalid
roots. The existing256-bit coefficient limit applies at ingress; local
arithmetic guards handle generated fractions without reapplying that limit.
Its output includes the actual cochain, all85 periods, integral correction,
324-cell primitive equality and literal108-cell cycle certificates.

Seven tests independently reconstruct cubical incidence, all family axes,
both attachment polarities, representative perturbations by coboundaries
and integers, all24 affine maximum independent sets and their closed cycles,
the actual14-cell adjacent-pair cut, Latin-square rigidity, native transport
and hostile scopes. Full witnesses in the evidence are companion receipts
for this single mathematical family, not independent training examples.

The omitted root, centered phase branch and affine producer coloring remain
retained choices. No natural or parallel-compatible section is inferred;
the earlier parallel-choice obstruction remains. No global rank84 upper
improvement, universal Latin reduction, generic flow optimization or sharp
whole-quotient volume is claimed. The discovery does show that the previous
restricted sharp family is a poor proxy for the full norm geometry.

The successor is **arbitrary attachment phases with simultaneously nonzero
four torus phases**: construct exact coupled flow/cut primal-dual certificates
and identify which bounded-divergence patterns admit useful rigidity. The
primary gap `[10/81,55/162]` remains open. A further useful subfrontier is
the all-one-third family with all four flux phases, where the choice of
affine signs changes the combined period obstruction. Neither failed bounded
search nor the24-set classification freezes the ontology of that frontier.
