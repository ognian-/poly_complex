# Work 468 — the universal finite history polynomial

Status: complete. Date: 2026-08-30.

## Outcome

The four weighted path folds are not merely analogous.  They factor through
one stronger finite object: the free noncommutative history polynomial

\[
Z_{s,t}\in\mathbb N\langle E\rangle.
\]

For the two-route carrier

~~~text
s -sa-> a -at-> t
s -sb-> b -bt-> t,
~~~

the universal value is

\[
Z_{s,t}=sa\,at+sb\,bt.
\]

The words retain edge order; natural coefficients retain path multiplicity.
For any semiring `A` and any assignment of the edge generators to `A`, there
is a unique semiring homomorphism

\[
\mathbb N\langle E\rangle\longrightarrow A
\]

obtained by ordered multiplication along each word and finite addition over
histories.  This is the exact universal property behind evaluation.

## Four specializations

The frozen Work 462 weights give:

| target | specialization of `Z` |
|---|---:|
| Boolean | `true` |
| tropical min-plus | `2` |
| nonnegative rational probability | `1` |
| Gaussian-integer amplitude | `0` |

Deleting the second history always changes `Z`.  Boolean evaluation does not
detect the deletion because one route still exists.  Tropical evaluation does
not detect it because the removed route was nonminimal.  Probability changes
from `1` to `1/2`; amplitude changes from `0` to `1`.

Observer blindness is therefore information lost under specialization, not
absence from the underlying history object.

## Nested fold

The universal polynomial obtained by explicit path enumeration equals the
`(s,t)` entry of the square of the adjacency matrix whose entries are free
edge generators.  Hence matrix time slicing already holds before choosing a
coefficient theory:

\[
Z_{s,t}^{(2)}=\sum_m Z_{s,m}^{(1)}Z_{m,t}^{(1)}.
\]

Every semiring observer inherits this law by specialization.

This remains a finite algebraic history sum.  No measure, analytic limit, or
continuum path integral is claimed.

~~~text
report  Coh_poly/work468-universal-history-polynomial/v1
digest  166927c42f63572ef157cb1fecd2b43dda20fb86fe95ab41a34761e9032a7be6
~~~

> **Freeze evidence, not ontology.**
