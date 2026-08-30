# Work 459 — Policy, refinement, and truncation attacks

Status: complete. Date: 2026-08-30.

## Outcome

An attractor selected by one deterministic rewrite policy is not an invariant
of the typed transition relation.

The charged fork

~~~text
       -> a
start
       -> b
~~~

has policy-independent terminal family `{a},{b}`, but left and right
tie-breakers select different point attractors.  Adding supplied connectors
`a->joint<-b` makes both policies converge to `joint`.  Stable alternatives
must therefore be retained as a family until a comparison actually joins
them.

## Harmless refinement requires a map

Subdividing one edge of the recurrent cycle preserves its terminal SCC and
homology.  More strongly, explicit chain maps `p,i` and homotopy `h` satisfy

~~~text
p i=id,
d h+h d=id-i p
~~~

on the five-vertex subdivision.  This is a genuine special-retract
continuation witness, not invariance inferred from equal Betti numbers.

Orientation reversal is not declared harmless.

## Truncation falsifier

Successive finite prefixes of the one-way path have terminal states

~~~text
2, 3, 4.
~~~

Each old terminal becomes transient after extension.  A finite terminal SCC
is therefore not evidence of an infinite-system attractor without a
continuation or isolating argument.

## Incorporation boundary

Promoted:

~~~text
multivalued terminal family
+ policy decoration
+ explicit refinement/continuation comparison.
~~~

Not promoted: a canonical selected sink, policy-free orientation changes,
or a Conley continuation theorem.  Dynamics remains a typed chart rather
than an intrinsic consequence of semantic equality.

~~~text
report  Coh_poly/work459-stable-choice-robustness/v1
digest  a9d099efbb282a3939831df337464762dd62546ba590d0c82ce028ffd0c7e2e0
~~~

> **Freeze evidence, not ontology.**
