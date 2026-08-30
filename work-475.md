# Work 475 — adversarial history-transfer boundary audit

Status: complete. Date: 2026-08-30.

## Outcome

Ten adversarial panels leave the finite universal history theory intact while
showing exactly which extra types are needed for more aggressive claims.

| attack | counterexample | surviving rule |
|---|---|---|
| multiplicity | coefficients one and two have the same Boolean and tropical shadows | retain `N<E>` until specialization |
| cancellation | two histories of amplitudes `1,-1` have zero total | keep support distinct from amplitude |
| noncommutativity | `E12 E21 != E21 E12`, although traces agree | use literal words or an explicit cyclic quotient |
| floating point | `(1e16-1e16)+1 = 1`, but `1e16+(-1e16+1) = 0` | type schedule and error semantics |
| Laurent truncation | discard `q^3`, yet `q^3 q^-2=q` survives | require a compatible filtration or error term |
| subdivision horizon | one coarse step becomes two fine steps | transport the grading with refinement |
| infinite limit | unit loops diverge and sign loops oscillate | supply topology/completion/summability |
| probability | `3/4+3/4=3/2` | require normalization or a measure contract |
| policy | CPU chooses recomputation; GPU chooses caching | keep extraction policy as extra structure |
| effective logarithm | `q^2+q^3` vanishes at `q=-1` | keep the polynomial or guard the analytic adapter |

## Three especially important separations

### Support, multiplicity, and amplitude

For two coincident projected histories, the universal natural coefficient is
two.  Boolean support and tropical minimum are unchanged when one copy is
deleted.  Conversely, complex cancellation can give amplitude zero while
support remains nonempty.  Therefore

\[
\boxed{
\text{support}\ne\text{multiplicity}\ne\text{amplitude}.}
\]

No one of these observers reflects the other two.

### Exact algebra versus execution algebra

Finite time slicing and reduction reassociation are exact over their declared
semirings.  IEEE floating addition is not associative, so an exact proof does
not authorize an arbitrary floating schedule.  This is not a failure of the
history theorem; it means IEEE semantics and an error policy are a different
coefficient object.

Similarly, an upper cutoff on a Laurent ring is not multiplicative when
negative actions are allowed:

\[
T_2(q^3)=0,
\qquad
T_2(q^3q^{-2})=q.
\]

For nonnegative exponents, the guarded post-product law

\[
T_N(T_N(a)T_N(b))=T_N(ab)
\]

passes exhaustively on the tested monomials.  The repair is a compatible
filtration, not a blanket rejection of truncation.

### Finite consistency versus an infinite object

Every finite partial sum obeys its recurrence.  Nevertheless the one-loop
families have partial sums

\[
1,2,3,\ldots;
\qquad
1,0,1,0,\ldots;
\qquad
1,\frac32,\frac74,\ldots\to2.
\]

Thus finite cylindrical or time-slicing consistency alone supplies no
infinite limit.  A topology, completion, convergence theorem, summability
method, or formal-series interpretation must be named.

## Consequence for the unified line

The campaign's robust core is now clearer:

1. form the finite free history object with order and multiplicity;
2. quotient only declared choice redundancy inside typed history fibers;
3. apply an explicit coefficient observer;
4. transport refinements with their grading map;
5. add numerical, infinite, analytic, and hardware policies only as further
   adapters.

The audit promotes no continuum path integral, no IEEE-equivalence theorem,
and no claim that any scalar observer reflects universal history equality.

~~~text
report  Coh_poly/work475-history-transfer-attacks/v1
digest  5932dc6ab60fc29bc267e2f3446bc39e484270402dfae0366458a5bfe70a15b0
~~~

> **Freeze evidence, not ontology.**
