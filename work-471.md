# Work 471 — formal action time slicing

Status: complete. Date: 2026-08-30.

## Outcome

Integer edge actions specialize the universal history polynomial to the
formal Laurent semiring

\[
\mathbb N[q,q^{-1}],
\qquad
w(e)=q^{S(e)}.
\]

For the two-route fixture with total actions two and three,

\[
Z_{s,t}(q)=q^2+q^3.
\]

This one exact object has several controlled shadows:

~~~text
Boolean support             true,
tropical valuation          2,
q=1/2 weight                3/8,
q=-1 amplitude              0.
~~~

The last equality is destructive interference between even- and odd-action
histories.  The rational value is an unnormalized finite weight, not a
probability measure.

## Exact finite time slicing

Let `K_n(x,y;q)` be the fixed-length formal-action kernel.  Matrix
associativity gives

\[
\boxed{
K_{m+n}(x,z;q)=\sum_yK_m(x,y;q)K_n(y,z;q).}
\]

All 25 splits with `0 <= m,n <= 4` commute exactly.  This is the finite
algebraic time-slicing law underlying the earlier semiring observers.

Splitting an action-one edge into actions one and zero also preserves the
all-path kernel exactly, confirming the deterministic refinement law at the
action level.

## Coboundary gauge law

For a vertex potential `f`, change the edge action by

\[
S'(e)=S(e)+f(t(e))-f(s(e)).
\]

Then every path from `x` to `y` changes by the same endpoint amount, so

\[
\boxed{
K'_{x,y}(q)=q^{f(y)-f(x)}K_{x,y}(q).}
\]

The executable obtains

\[
q^2+q^3\longmapsto q^4+q^5=q^2(q^2+q^3)
\]

for endpoint shift two.  A separate closed two-edge cycle retains total
action five exactly.  Thus closed-history action depends only on the action
cochain modulo coboundaries, while open kernels transform by boundary data.
This is a direct new bridge from the path-fold line to cellular cohomology.

## Effective-action obstruction

Eliminating two branches of actions two and three produces

\[
q^2+q^3,
\]

not one monomial `q^S`.  Local scalar action labels are therefore not closed
under coarse-graining.  Keeping the polynomial macro-weight is exact.  If one
insists on a single analytic scalar action, an additional logarithm of a sum
of exponentials is required.

This identifies a precise future EML port:

~~~text
finite branch elimination -> sum of exponentials -> guarded logarithm.
~~~

No safe EML adapter, measure, oscillatory regularization, or continuum limit
is constructed here.  The promoted result is the finite formal-action fold,
time-slicing law, and coboundary transformation rule.

~~~text
report  Coh_poly/work471-formal-action-time-slicing/v1
digest  2ae7b01569df36d77b3dc352c385e99551340c810309d6ddc08ba882bd33c60c
~~~

> **Freeze evidence, not ontology.**
