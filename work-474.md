# Work 474 — stable choices commute with weighted transfer

Status: complete. Date: 2026-08-30.

## Outcome

Stable-choice contraction and weighted history transfer commute, provided
the comparison cells are typed **inside individual history fibers**.

Let `H` be a finite set of history words and let `K_h` be a nonempty finite
rationally acyclic choice complex presenting history `h`.  The fiberwise
augmentation gives a special deformation retract

\[
p:\bigoplus_{h\in H}C_*(K_h;\mathbb Q)
\rightleftarrows \mathbb Q[H]:i.
\]

For every linear observer

\[
\omega:\mathbb Q[H]\longrightarrow A,
\]

the source-level release is exactly

\[
W=\omega p.
\]

Hence the square commutes, `W` annihilates the choice kernel, and the result
is independent of the section selecting one representative per fiber.

Conversely, on a connected choice fiber, a degree-zero weight factors through
the augmentation exactly when it kills every edge boundary, equivalently
when it is constant on all vertices.  The executable exhausts all Boolean
weight assignments on the three-vertex Work2-style `V` and confirms both
directions.

## Presentation multiplicity versus history multiplicity

The exact fixture has three distinct histories:

| history | action | choice presentations |
|---|---:|---:|
| `sa.at` | 2 | 3 |
| `sb.bt` | 3 | 2 |
| `sc.ct` | 2 | 1 |

Contracting choices first and then specializing the history basis gives

\[
2q^2+q^3.
\]

Naively summing all presentation vertices gives instead

\[
4q^2+2q^3.
\]

The former is correct: choice multiplicity is redundancy, whereas the two
different action-two histories remain two genuine summands.  Choosing the
first or last vertex in every fiber yields the same three weights exactly.

This supplies a precise answer to a long-standing ambiguity:

\[
\boxed{\text{quotient choices; add histories.}}
\]

## Two obstruction squares

An illicit edge from the action-two `sa.at` fiber to the action-three
`sb.bt` fiber has weight boundary

\[
q^3-q^2\ne0.
\]

It visibly fails to descend through the stable-choice augmentation.

More subtly, an illicit edge between the distinct action-two histories
`sa.at` and `sc.ct` has zero action-weight boundary.  That one scalar observer
cannot see the error.  The universal history boundary is nevertheless

\[
[\texttt{sc.ct}]-[\texttt{sa.at}]\ne0.
\]

Therefore observer equality does not reflect valid history equivalence.  The
free history type must guard the contraction before Boolean, tropical,
probabilistic, complex, or action specialization.

## Work2 consequence

Each Work2 local compatible-choice `V` has the required contractible shape.
The global typed factorization is not asserted because Work 472 showed that
the cross-frame source/target incidence is not serialized.  Once that export
is supplied, Work 473's consumer can test whether every comparison remains
inside its declared history fiber and this theorem applies immediately.

No twisted-local-system repair is constructed here.  Nonconstant weights
related by edge transport remain a distinct future extension rather than an
unstated weakening of the theorem.

~~~text
report  Coh_poly/work474-choice-weighted-transfer/v1
digest  3eb853ccf40270178864ed1a12fa4ddd34d2f29af4c77f3354b7c90e71845863
~~~

> **Freeze evidence, not ontology.**
