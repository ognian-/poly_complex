# Theory292 — a real AW–Whitney higher comparison, not a law cast

Baseline `396544ed7a16d16c1f3ea611f6314e70f5ce98fa`; Q coefficients;
`automatic_promotions=0`. The carrier is the actual ordered interval or
triangle cochain complex, and by shared-face assembly the two complexes
`[0,1] union [1,2]` and `[0,1,2] union [1,2,3]`. The result is an
identity-linear A-infinity comparison **through arity three**, with a
two-sided inverse through that bound. No all-arity comparison is claimed.

## The two unequal operations

Write `B^W` for the Whitney transferred coderivation and `B^A` for the strict
Alexander–Whitney coderivation. Both have `b1=-d` and
`b2(sa,sb)=(-1)^|a| s product(a,b)`. AW has no operations of arity greater
than two. Whitney does. In ordinary degrees,

\[
 (a\smile b)[v_0,\ldots,v_{p+q}]
 =a[v_0,\ldots,v_p]b[v_p,\ldots,v_{p+q}].
\]

The strict AW operation remains associative on the infinite underlying
Q-vector space. Whitney's associator on `(e0,e0,u01)` is `u01/4`.
The linear identity consequently is not a strict magma homomorphism.

## Actual higher components and their construction

We construct shifted degree-zero maps `f1=id`, `f2`, `f3`, with ordinary
output degree `sum |a_i|-n+1`. For arity n the defining equation is

\[
 b_1f_n-f_nB_1=
 \sum_{k=2}^{n}\sum_{j=0}^{n-k}
 (-1)^{\sum_{i=1}^j(|a_i|-1)}
 f_{n-k+1}(a_1,\ldots,b_k^W(\ldots),\ldots,a_n)
 -\sum_{i=1}^{n-1}b_2^A(f_i(\ldots),f_{n-i}(\ldots)).
\]

The notation `f_n B1` includes all signed unary insertions. No Koszul sign
is added to a tensor product of f-components because their shifted degree
is zero. This is the actual length-one projection of `B^A F=F B^W`.

Here is a reproducible finite construction rather than a declaration that a
comparison ought to exist. Set higher output vertex values to zero. For a
triangle, prescribe every edge value by the already constructed interval
component on its restricted inputs. Only the top-face coefficients remain
unknown. On a d-simplex at arity n these unknowns are indexed by basis
tuples of total ordinary degree `d+n-1`. Evaluate the displayed equation
on tuples of degree `d+n-2`. Its top coordinate is the linear system

\[
 \sum_j(-1)^{\sum_{i<j}(|a_i|-1)} f_n(\ldots,da_j,\ldots)
 = R_n(a_1,\ldots,a_n)+d(f_n^{\mathrm{boundary}}(a_1,\ldots,a_n)).
\]

All arithmetic is exact Q arithmetic. Deterministic sparse row reduction
uses lexicographic homogeneous-basis tuple order and sets remaining free
coefficients to zero. The interval systems have one unknown and rank one
at each of arities two and three. The triangle systems have respectively
six unknowns/rank five and 36 unknowns/rank 28. These free choices are
explicit; no uniqueness or canonical choice is asserted for the triangle.
The complete nonzero forward tables are retained in the companion JSON.

The full morphism equation—not only the equations used to solve the top
coefficients—is then checked independently on all homogeneous basis inputs.
On the interval,

\[
 f_2(u,u)=\tfrac12u,\qquad f_3(u,u,u)=\tfrac16u,
\]

and all other higher basis values vanish. Omitting f2 on `(e0,u)` leaves
`u/2`; omitting f3 on `(e0,u,u)` leaves `u/6`. Thus both correction levels
are genuinely necessary for this chosen identity-linear comparison.

## An inverse and actual truncated bar construction

Set

\[
 g_1=1,\qquad g_2=-f_2,\qquad
 g_3(a,b,c)=-f_3(a,b,c)+f_2(f_2(a,b),c)+f_2(a,f_2(b,c)).
\]

These are the coefficients of the inverse ordered-partition coalgebra map.
Both `FG=id` and `GF=id` through arity three are checked. The reverse
morphism equation `B^W G=G B^A` includes Whitney's ternary operation; it is
not accidentally tested only against the strict binary target. On the
interval `g2(u,u)=-u/2` and `g3(u,u,u)=u/3`.

The exact complete-basis certificate has 856 forward/reverse morphism
equations and 856 two-sided-composition equations, plus 2352 directed edge
restriction equations. A further 388 exact checks show that both higher maps
vanish when any input is the strict unit.

The code also constructs the actual noncounital tensor coalgebra
`direct_sum_{r=1}^3 (sC)^{tensor r}`. Its coderivation inserts the b_k with
the shifted prefix sign; its F and G sum ordered partitions using the
actual Taylor coefficients. All 876 directed basis chain-map equations,
876 inverse equations, and 876 differential-square equations vanish. This
is a chain isomorphism of these finite-length tensor coalgebras, not merely
a comparison of dimensions or homology. The length cutoff is essential:
length four would require a new fourth morphism equation and coefficient.
This is not merely untested: keeping these f1,f2,f3 and setting f4=0 leaves
the arity-four morphism residual `u01/24` on `(e0,u01,u01,u01)`. The separate
hostile test evaluates every lower-component term exactly. It rules out
that zero extension, not the existence of a nonzero f4 or an all-arity map.

## Native gluing and strict ETP boundary

The actual face equations make f and g well-defined on the shared edge and
vertices of the two-triangle complex. Gluing checks equal face values and
rejects mismatches. Joint injectivity of facet restrictions transports the
local morphism and inverse equations to these declared global cochains.
Dense global examples are computed and retained, not substituted for the
complete local proof.

The pinned ETP law E4512 is independently rechecked by coordinate-polynomial
normalization for AW on the infinite 11-dimensional Q-cochain carrier.
There are 33 independent variables and eleven zero coordinate polynomials.
There is no new ETP edge. Higher comparison does not transport a strict
magma law to an operation with nonzero associator. Finite-magma scope is
still rejected on this infinite underlying set; a linear isomorphism and
higher homotopies do not change that guard.

`apoly/theory292_etp.py:service` accepts exact `dimension`, two or three
homogeneous `inputs`, and `direction` equal to `whitney-to-aw` or
`aw-to-whitney`. It returns the actual higher coefficient and its exact
morphism residual. `strict_magma_transport` is always false. Four inputs,
unknown directions, floats, and changed receivers are rejected.

The convention follows the shifted morphism equation in
[Cheng–Getzler, Definition3](https://arxiv.org/html/math/0610912v2); the
specific face-compatible coefficients and their inverse are independently
constructed here. The new corpus bar-construction challenge is recorded in
`theory292-corpus.md/json`. Full bar equivalence, a complete Leibniz/Leinster
object, geometric link cochains, and every standing benchmark's native
receiver remain unconstructed in this bounded lane.
