# BGP ambient component obstruction

Status: established at Work 2193.

Orient the two edges of the `A3` quiver independently relative to vertex 2.
There are four orientation components: one sink, one source, and two mixed.
Restriction to the supported edge `1--2` forgets the right-hand orientation.
For example, the sink and one mixed orientation have the same supported
arrow `1 -> 2`, but only the sink admits reflection at vertex 2.

Varying the scalar on the forgotten right arrow through all five values of
`F5` does not change its orientation.  In particular setting it to zero does
not turn a mixed quiver into a sink: BGP admissibility belongs to the quiver's
discrete orientation component, not merely to a representation's tangent
coordinates.  The opposite pair gives the same result for sources.

Thus the supported tangent carrier cannot manufacture guarded ambient BGP
mutation.  One must retain a `pi0` orientation address before applying the
kernel/cokernel deformation calculation.  No derived equivalence for mixed
vertices is asserted.
