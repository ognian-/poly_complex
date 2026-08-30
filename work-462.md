# Work 462 — four typed weighted path folds

Status: complete. Date: 2026-08-30.

## Outcome

One finite directed carrier supports four exact but incompatible path
evaluations.  The carrier has two routes

~~~text
s -> a -> t
s -> b -> t.
~~~

With typed edge weights, folding path products by path sums gives:

| coefficient theory | result | meaning in this fixture |
|---|---:|---|
| Boolean | `true` | at least one route exists |
| tropical min-plus | `2` | the `s-a-t` route is cheapest |
| nonnegative rationals | `1` | two probability halves combine |
| Gaussian integers | `0` | amplitudes `+1` and `-1` cancel |

The zero complex amplitude does not mean that no paths occur.  Conversely,
deleting the `b` route leaves the Boolean and tropical results unchanged but
changes probability from `1` to `1/2` and complex amplitude from `0` to `1`.
The coefficient theory is therefore load-bearing: incidence alone does not
have one untyped scalar evaluation.

## Nested fold and refinement

For every coefficient theory, explicit path enumeration agrees with the
`(s,t)` entry of the semiring square of the weighted adjacency matrix.  Thus

~~~text
fold over paths
  = fold over intermediate states of products of edge weights.
~~~

Inserting a new vertex with a multiplicative-unit edge into the `a` route
also preserves all four evaluations exactly.  This is the first campaign
example in which the same incidence refinement and nested-fold law survives
Boolean, tropical, probabilistic, and complex observers while the observers
retain genuinely different information.

The stable-choice readings are correspondingly distinct:

- Boolean records availability;
- tropical evaluation selects a minimizing route;
- probability retains a mixture of alternatives;
- complex evaluation allows interference between alternatives.

This is a finite weighted path control only.  It does not promote a measure,
limit, action functional, or continuum path integral.

~~~text
report  Coh_poly/work462-typed-weighted-path-folds/v1
digest  7ed2ddfc7f180edb93cbf81b4aca9d8e2efeb3781a9e4c91c805c7177d582ee7
~~~

> **Freeze evidence, not ontology.**
