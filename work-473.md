# Work 473 — Work2 history-descent contract

Status: complete. Date: 2026-08-30.

## Outcome

Work2's published aggregate descends faithfully to a coarse graph signature,
but not to a placement-sensitive history polynomial.  A complete typed
consumer is now implemented, and the exact missing input is one file:

~~~text
work2-history-incidence-v1.json
~~~

No Work2 rows were guessed and no predecessor builder was called.

## Why aggregates cannot supply incidence

Two explicit generation-graded DAGs were constructed.  Each has:

- six vertices, split `2 + 2 + 2` across generations two, one, and zero;
- two compatible-choice edges from generation two to one;
- two disjoint-erasure edges from generation one to zero;
- two connected components;
- the same edge-kind and generation-pair profiles;
- two generation-two frontier sources and no residue.

The first consists of two separated chains.  The second merges both upper
vertices into one middle vertex while leaving the other middle-to-lower
chain isolated.  Their maximum indegrees are respectively one and two, so no
generation-preserving graph isomorphism exists.

More decisively, from upper port `b` to lower port `e` their free history
polynomials are

\[
0
\qquad\text{and}\qquad
e_1e_2.
\]

Thus even vertex count, edge count, component count, edge-kind counts,
generation counts, and generation-pair counts together do not determine the
portwise history fold.  Work2's stream digest commits to its hidden row order,
but is not treated as an invertible encoding of those rows.

## Seven-field consumer

The new `IncidenceExport` accepts exactly:

1. `format_version`;
2. `source_commit`;
3. `certificate_digest`;
4. `connector_stream_digest`;
5. `vertices`;
6. `edges`;
7. `residual_rows`.

The validator checks unique indices, absence of dangling incidence, the
declared edge-kind profile, strict decrease of history generation, digest
provenance, and the exact Work2 frontier partition

\[
436+157=593.
\]

It can additionally require the frozen Work2-50 commit, certificate, and
connector-stream pins.  Both nontrivial synthetic exports pass the same
consumer, and their ordered edge words are evaluated in the free
noncommutative history semiring.

## Exact descent boundary

Already available:

\[
(900\text{ vertices},72\text{ disjoint edges},
436\text{ compatible edges},157\text{ residual rows}).
\]

Not available:

\[
\text{which source is joined to which parent, with which witness.}
\]

Accordingly:

~~~text
aggregate signature descent              proved
actual Work2 placement-sensitive descent  not performed
consumer contract                         complete
missing ontology                          none
missing evidence                          one incidence export
~~~

Once that evidence file exists, the adapter needs no redesign: it validates
the archive and immediately exposes the universal history polynomial and all
of its Boolean, tropical, probabilistic, complex, or action specializations.

~~~text
report  Coh_poly/work473-work2-history-descent-contract/v1
digest  464cf0890d6f1fcd9d0cd16af0d97cd96c2849aba316d0e8abaa9a3ae48a3e12
~~~

> **Freeze evidence, not ontology.**
