# Local coefficients make monodromy visible to the homological sieve

All tests use the same underlying circle, whose ordinary Betti vector is
`(1,1)`.  With local-system differential `T-1`, however, the trivial system
has signature `(1,1)` over `Q`, while sign and quarter-turn rotation systems
are both acyclic.  The ordinary topology observer therefore misses a
monodromy distinction that local coefficients detect.

Coefficient choice is equally active.  In characteristic two, both the
sign and rotation examples acquire signature `(1,1)`.  The rotation matrix
has invertible `T-1` over `Q` but rank one modulo two.  The sieve must retain
the coefficient rank rather than caching one universal verdict.

Different signatures safely reject a proposed equivalence.  Equal
signatures—such as sign and rotation over `Q`—remain a collision, not a
proof.  This is the intended role of a homological sieve in reflective
search: visibility and prioritization, followed by rigorous reconstruction.

