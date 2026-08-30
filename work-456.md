# Work 456 — Finite typed dynamics beyond terminal SCCs

Status: complete. Date: 2026-08-30.

## Outcome

Terminal strongly connected components are an insufficient model of the
proposed stable-choice object.  Three carriers have the same directed cycle
and hence the same single terminal SCC, but their oriented cellular homology
is respectively

~~~text
open cycle             (H0,H1,H2) = (1,1,0)
one filling face       (H0,H1,H2) = (1,0,0)
two opposite fillings (H0,H1,H2) = (1,0,1).
~~~

Thus a declared higher comparison can kill recurrent ambiguity, while a
second competing comparison can create a genuine secondary class.  SCCs see
neither event.

## Pairwise compatibility is not a stable family

Three finite choice sets were constructed with every pair intersecting but
empty triple intersection.  Their nerve has simplex counts `(3,3)` and Betti
numbers `(1,1)`.  Adding one joint completion gives counts `(3,3,1)` and
Betti numbers `(1,0,0)`.

This is the exact cheap distinction needed for Work2:

~~~text
every frame has an alternate compatible choice
does not imply
all choices assemble into a contractible coherent family.
~~~

Subdivision of one recurrent edge preserves both the single SCC and
`(1,1,0)` homology, providing the first harmless-refinement control.

## Decision

The beyond-SCC gate passes.  The earned candidate is a directed carrier plus
its supplied higher cells or compatibility nerve.  No Conley index is yet
promoted: isolating neighborhoods, multivalued dynamics, and continuation
data remain to be supplied rather than inferred from the examples.

~~~text
report  Coh_poly/work456-typed-finite-dynamics/v1
digest  675bf3101780cd624b8bc1c13aa868ca588acfdff4b89571a3288dcecdade34b
~~~

> **Freeze evidence, not ontology.**
