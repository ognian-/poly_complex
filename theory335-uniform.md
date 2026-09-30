# Theory335 — the comparison image has an exact approximation criterion

Baseline `356588eb99e2352a48da994fb4ac23d5d40635b0`. Prospective questions
and the fresh four-client packet precede conditioned corpus work. This is
root's native written proof; its named formula checker is not a generic
continuity or infinite quotient decision procedure. Automatic promotions0.

## 1. Same ordinary receiver, two independent questions

For compact T, keep A=k[[x]], K=k((x)), D=direct sum_j K/A, with globally
discrete D_u and coordinate-discrete product-subspace D_w. Set

`Xu=C(T,D_u), Xw=C(T,D_w), Wu=direct sum_r Xu,`
`Ww=C(T,(direct sum_r D)_weak),`
`Hu=Xu^N/(Wu+Delta Xu), Hw=Xw^N/(Ww+Delta Xw)`.

These are ordinary abstract A-modules. F:Hu->Hw is induced by the actual
inclusion of continuous section modules. Neither topology on a derived
quotient nor a solid/perfectoid functor is assumed. The previously proved
compact kernel split is preserved, as is the compact-product cokernel.
No new point-set cell dimension is inferred from this coefficient topology.

Let P_b be the finite inner-coordinate projection onto copies0,...,b.
For q in Xw, P_b q is globally discrete-continuous: its finite coordinate
tuple maps continuously into a finite product of discrete modules, itself
discrete, and the finite-coordinate inclusion into D_u is continuous.
Compactness then makes its image finite. This is a topological proof, not
an assumption that all of K/A is finite or that finite samples prove continuity.

## 2. Exact image criterion and actual absorption of the weak diagonal

For any q=(q_r) in Xw^N the following are equivalent:

1. [q] is in image F.
2. There exist finite nonnegative integers b_r such that for
   every t in T there is R(t) with
   `support_inner(q_r(t)) subset {0,...,b_r}` for every r>=R(t).

**Necessity.** Write q=u+w+Delta c with u in Xu^N, w in Ww and c in Xw.
Every u_r has finite image by compactness, hence a uniform finite bound a_r
on all its inner supports. At each fixed t, w(t) has finite outer support;
beyond that support q_r(t)=u_r(t)+c(t). The single c(t) has finite inner
support J(t). Choose b_r=max(a_r,r); for r>=J(t) its support is contained
in {0,...,b_r}. This proves the displayed condition, without pretending c
has a uniform global support bound.

**Sufficiency, with actual producer.** Put
`u_r=P_(b_r)q_r` and `w_r=(1-P_(b_r))q_r`.
The finite projection argument gives u_r in Xu. Each w_r is in Xw.
The displayed condition gives finite outer support of w at every point.
Coordinatewise continuity into the ambient product and the subspace property
then show w in Ww. Consequently q=u+w, so F([u])=[q].
These are actual section formulas, not a formally adjoined lift.

Only the necessity uses compactness. Without compactness a discrete row
can have unbounded image/support, so this exact equivalence is not claimed.
For an exact hostile example take T=N^N with the **discrete**, not product,
topology, and q_r(t)=e_(t_r)d for nonzero d. Every q_r is then a genuine
globally discrete-continuous row, so q itself is a uniform lift. But for any
proposed b_r the single point t_r=b_r+1 violates the eventual-support condition
at every r. This disproves necessity without compactness; it is a written
counterexample, not an added generic noncompact backend.
The sufficient approximation producer remains valid whenever its hypotheses
are actually supplied. R(t) need not be uniform in t, and b_r need not be
uniform in r. Neither choice is assumed canonical or additive in q.

Here is the precise diagonal absorption. Put `S(c)_r=P_r c` and
`w_c,r=(1-P_r)c`. Each S(c)_r is in Xu and for each t, w_c,r(t)=0 for
r beyond the finite support of c(t). Coordinate continuity makes w_c a
genuine Ww section. Therefore `Delta(c)=S(c)+w_c`. This producer proves
that the weak diagonal is already inside `Xu^N+Ww`; it can be absorbed
when testing the image, not simply deleted from the quotient definition.

The criterion is invariant under changing q by w0+Delta c0 in Hw: replace
b_r by max(b_r,r). At each t the finite outer support of w0 and finite
inner support of c0 affect only a finite initial interval. Adding uniform
rows changes the bounds by a pointwise maximum of uniform row bounds.
Thus it genuinely concerns the quotient image, not a selected representative.

Absorption is NOT equality of preimages in Hu. If c is weak-continuous but
not globally discrete-continuous, S(c) is a nonzero element of ker F: if
S(c)=v+Delta a with v in Wu and a in Xu, taking the unique eventual value
at each t would give c(t)=a(t), contradicting c not in Xu. This is precisely
the independently proved Xw/Xu summand of the compact kernel split.
The new image theorem and the old kernel theorem now share an actual
truncation constructor while keeping their different information losses.

During drafting root initially proposed that the image criterion needed c
as an essential separate parameter. The explicit S(c) construction refutes
that necessity and strengthens the result above. This correction precedes
proof freezing/publication; no historical evidence is changed.

## 3. A nonzero native image on an uncountable compact parameter

Take the actual T=(omega+1)^omega from Theory334 and its continuous common
projection pi(t)=t_s onto one fixed factor. Fix nonzero d in K/A. Set

`q_r(t)=e_(pi(t)+r)d if pi(t) is finite;0 at infinity`,
`u_r(t)=q_r(t) if pi(t)<=r;0 otherwise`,
`w_r(t)=q_r(t) if r<pi(t)<infinity;0 otherwise`.

Each inner coordinate of q_r is a clopen-cylinder function: it is nonzero
precisely on pi(t)=j-r, when j>=r. Hence q_r in Xw for all r. The uniform
row u_r is constant on the finite clopen partition0,...,r,tail, with actual
finite image and support bound2r. Thus u_r in Xu, and u_r=P_(2r)q_r.
At pi(t)=n finite, w_r(t) is nonzero only for r<n; at infinity all rows
are zero. Every w_r is continuous in D_w, so w in Ww. The identity q=u+w
constructs the native lift F([u])=[q] on this uncountable compact space.

This is not just the zero-diagonal control. At a point with pi(t)=0,
q_r(t)=e_r d. No finite-inner-support c(t) can equal e_r d for all large r,
while any w(t) has finite outer support. Thus q cannot be w+Delta c;
[q] is genuinely nonzero in Hw and its emitted preimage is nonzero in Hu.
The parameter is unchanged from the nonimage example; the shared factor,
not uncountability alone, is what enables this family.

More generally, if all q_r factor through ONE continuous map T->S for a
countable compact S, the countable enumeration construction on S from
Theory334 pulls back an actual uniform lift and weak residual. A different
countable factor for each row is insufficient for that proof. This is a
sufficient producer class, not a classification of all compact T.

## 4. Independent coordinates remain a real separator

Replace only the common coordinate by independent ones:
`q_r(t)=e_(t_r+r)d` at finite t_r, zero at infinity.
If q=u+w+Delta c with uniform rows, obtain b_r from compact finite images
and choose ONE point t*_r=1+max(b_r,r). At that point w eventually vanishes
in outer r and c(t*) has finite inner support J. For r large enough,
the offending inner index t*_r+r exceeds b_r and J, so the equation forces
d=0. This contradicts nonvanishing and proves a nonimage class modulo the
entire denominator. No finite-prefix observation proves this infinite result.

The positive and negative examples have the same coefficient, same compact
parameter and same shift+r. Their difference is common versus independent
parameter access. This is a typed fold/approximation mechanism with an actual
producer in the positive branch and an exact residual in the negative one.
It does not contradict the compact kernel theorem or prove a solid failure.

## 5. Strict native execution and remaining scope

`apoly/theory335_uniform.py` has shared-factor-lift, representative-change,
and independent-obstruction modes, with full symbolic row formulas and
declared support/diagonal data. It emits exact sparse Laurent point values,
uniform bounds and denominator decompositions. Generated inner indices may
exceed the entered sparse row limit; they are not falsely reparsed through
that input-only bound. Finite checks remain companions to the all-point
arguments. Unknown/global keys, bool-as-int, wrong topology, repeated
indices, zero d, invalid primes and entered uniform bounds are rejected.

General unknown families require actual b_r and eventual-support witnesses;
the criterion is not a search-complete decision procedure. Solid tensor/
product exchange, ComparisonNerve realization and perfectoid transport remain
separate missing native receivers. Full derivations and alternative routes
remain stored. Freeze evidence, not ontology.
