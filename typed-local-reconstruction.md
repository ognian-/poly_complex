# Typed section–residual reconstruction

The strongest common statement earned by Works 1125–1130 is not that every
local fibre is a torsor or every comparison is a stack.  It is the following
typed coordinate lemma.

For every admitted local section (s), suppose there are mutually inverse
maps

\[
F \underset{\operatorname{decode}_s}{\stackrel{\operatorname{encode}_s}{\rightleftarrows}} R_s.
\]

Then changing sections from (s) to (t) gives

\[
\tau_{s,t}=\operatorname{encode}_t\operatorname{decode}_s.
\]

These changes automatically satisfy identity, inverse, and cocycle laws.
Along a cover nerve, a tree section therefore reconstructs the local object;
the chord composites are precisely the residual obstruction to global
effectivity.  If a chosen section respects composition only up to a factor,
that residual occurs one coherence degree higher.

This one pattern has six genuinely different realizations:

| Subject | Section | Residual | Transport |
|---|---|---|---|
| nonabelian Čech | chart gauge | conjugacy-class holonomy | invertible action groupoid |
| Kummer | chosen root | finite cyclic ratio | finite torsor |
| EML | logarithm lift/tree | integer chord class | partial deck groupoid |
| Kähler offset | rooted spanning tree | affine rational (H^1) | affine torsor |
| group extension | quotient section | factor 2-cocycle | crossed product |
| Coxeter support | chosen fibre label | pointed label fibre and (D) | identity then support collapse |

The Coxeter row is the decisive hostile case.  Its support maps compose and
reconstruct the native basis, but exits are noninvertible collapses.  The
coefficient diagram is recovered after free-abelian linearization, not by
inventing a group action on descent fibres.

Accordingly the reconstruction packet must retain at least:

```text
carrier type
domain
section type
residual degree and carrier
transition/action law
incidence exit law
observer and its information loss
effectivity certificate or obstruction
```

The obstruction vocabulary is `DOMAIN`, `HOLONOMY`, `ISOTROPY`, `FACTOR`,
`AFFINE`, `COLLAPSE`, and `OBSERVER_LOSS`.  These are admissible outcomes,
not failure labels.  Their separation prevents the useful common geometry
from erasing the mathematical distinctions that make it informative.

> **Freeze evidence, not ontology.**
