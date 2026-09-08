# Complex-torus logarithms form a deck-factorization groupoid

Status: general complex torus covering calculation and exact lattice witness
at Work 2135.

For a rank-`n` lattice `N` with character lattice `M`, the dense complex
torus and its logarithmic cover are

\[
 T_N=\operatorname{Hom}(M,\mathbb C^*),\qquad
 \mathfrak t_N=\operatorname{Hom}(M,\mathbb C),\qquad
 \exp:\mathfrak t_N\to T_N.                                      \tag{2135.1}
\]

The deck lattice is `2 pi i N`.  A logarithm is a local lift/section of this
cover, never a global scalar function on `T_N`.

For two factors, deck addresses fit into the split exact sequence

\[
 0\to N\mathrel{\mathop{\longrightarrow}^{q\mapsto(q,-q)}}
 N\oplus N\mathrel{\mathop{\longrightarrow}^{(a,b)\mapsto a+b}}
 N\to0.                                                            \tag{2135.2}
\]

Thus a fixed total branch address `c` has a factorization groupoid:

- objects are pairs `(a,b)` with `a+b=c`;
- an arrow labelled `q` sends `(a,b)` to `(a+q,b-q)`.

This action is free and transitive on the objects.  Its groupoid quotient is
equivalent to a point, but that equivalence is conservative only for data
equivariant under the kernel action.  A branch-dependent jet/local-system
decoration can transform nontrivially along the arrows and must be retained.

For `r` factors, the codiagonal kernel has rank `(r-1)n`.  This identifies
the old `(1,-1)` obstruction as the first basis vector of a general deck
factorization lattice, rather than an isolated counterexample.

## Toric meaning

Every normal toric chart contains `T_N` as its dense orbit.  Its invariant
logarithmic one-forms `d chi^m / chi^m` and logarithmic tangent fields are
single-valued even though scalar logarithms are not.  The toric boundary
records where characters vanish or blow up, so logarithmic lifts are typed
by both deck address and domain stratum.

## Boundary

This Work constructs the covering/action groupoid.  It does not yet assert
that a particular R03 branch-jet sheaf is equivariant or descends; that is
the Work 2136 gate.  Singular boundary logarithmic geometry is not covered
by the dense-torus calculation.

> **Freeze evidence, not ontology.**  The codiagonal is retained together
> with its kernel action, not rejected and not declared conservative.

