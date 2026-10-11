# New original Work2 phase law and native history tests

These are candidates for root adjudication. All calculations use the original
81-vertex, 324-edge, 486-face, 324-three-cell receiver. No fourth cell is attached.
The complete arrays and exact rational certificates are in the associated JSON
receipts. Earlier solvers and the original incidence matrices are engineering
inputs to new cochains, not replayed discoveries.

Let the four compact phases be `(1/2,-1/2,1/3,-2/5)`. On each orientation put
the corresponding phase divided by 27 at every vertex. Add the actual
two-cochain coboundary with coefficient `((31*a+377)%47-23)/37` at face `a`,
and the integral three-cochain `((13*a+377)%19-9)` at address `a`.
Call this new, everywhere nonzero three-cochain `f_0`. With the retained
integral top-dual sections put

`f_t = f_0 + t*(boundarydual_7-boundarydual_29)`.

For every real `0 <= t <= 1/6`, its original unweighted Work2 radius is

`R(f_t) = max(1/54,t/8)`.

The certificate supplies one identical integral three-cochain `J` at
`t=0,4/27,1/6`. At these endpoints it supplies full real primitives `h_t`
on all 486 faces and residuals `r_t` on all 324 three-cells satisfying
`f_t-J-delta h_t=r_t`, with norms `1/54,1/54,1/48`. Interpolate `h_t` and
`r_t` linearly on the two intervals. The equations remain exact and convexity
of the infinity norm gives the displayed upper bound. This argument works over
R, not only at the rational probe points. The compact half-integer period on
a 27-cell coordinate cycle gives the lower bound `1/54` for every integral
J and every primitive. The puncture-7 cycle has eight signed faces and phase
an integer plus t, so its distance to any integer is t on this interval;
it gives the lower bound `t/8`. Thus no missing integer sector can improve
the displayed continuous law. The finite solver independently exhausts the
bounded sectors at each endpoint, but the lower-bound proof does not rely on
a numerical optimality declaration.

At t=0 exactly four minimizing compact-sector choices occur. At t=1/7 one
survives at `1/54` while the other three cost `1/42`; the additional tested
sector has radius `26/945`. These facts use complete rational primal/dual
certificates and all 85 retained constraints, with their one relation. They
do not classify arbitrary 84-phase chambers or replace the older unequal,
overlapping, and ordered-circuit questions.

For an independent ordered-history test choose the original graph's explicit
80-edge product-root tree. The four coordinate wrap edges and one further
non-tree edge define five independent free generators as based tree-edge
loops. Assign them successively to `I+E12,...,I+E56` in UT6(Z), and all other
non-tree edges to I. The full signed native paths are recorded. Direct
matrix multiplication, or the identity `[I+Eij,I+Ejk]=I+Eik`, gives

`[a1,[a2,[a3,[a4,a5]]]] -> I+E16`.

The expanded word has 46 letters. Its first four superdiagonals and all
abelian coordinates vanish. This is a real deeper observer on the native
free graph of rank 244. It is not a full-tail decoder: UT6 is nilpotent and
cannot distinguish all free words. In particular the actual torus relation
`[a1,a2]` maps to `I+E13`, so the observer cannot descend over the native
two-cells. The source tree-clique presentation mechanism was reread with
its clique and ordered-relator hypotheses; it does not identify this graph
with the original F570 or authorize fixed-generator AC moves.

Finally let z be the actual integral coboundary of the single edge at
`[(0,0,0,0);0]`. Its translation orbit has 81 distinct degree-two cochains,
every one with all six compact periods zero. This is checked on all 486
addresses and all 81 translations. The constructed rank-one native map F
has F2=0, so every member pulls back to the zero cochain. The unlabelled
output law has entropy zero; the law retaining the original orbit label
has entropy log(81). This concretely separates minimization of cochain
orbit entropy from recovery of retained object or machine history, and
tests the variance demanded by root's new degree-two stabilizer result.
It supplies no inverse history transition merely from vanishing readout.

The prospective guard receipt additionally checks the exact branch metric
diag(16,0,0,0), a flat Gamma defect 1 versus 0, the required restricted sign
character, the nonunitarity of the UT6 assignment, and a characteristic-three
unit-differential collision. These reject these particular proposed imports
into full metric/state, fixed-sign, unitary, and global-inverse receivers.
