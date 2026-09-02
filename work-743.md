# Work 743 — The geometric inside–outside chart kernel

## Constructed object

The first executable chart is not a linear-string CYK table.  It is a finite
boundary-indexed relational chart on a typed incidence hypergraph.

A factor carries named ports, port types, incidence ranks, a finite exact
relation, and the strongest realization gate proved for it.  Composition is
natural join on shared ports.  Closing an internal port is existential
projection.  A chart item stores

\[
(\partial K,\;\text{type},\;\Gamma,\;Z(K),\;
 \text{realization level},\;\text{derivations},\;\text{cost}).
\]

Items are packed only when this full semantic key agrees.  Equal interfaces
alone are insufficient.

## Arbitrary-incidence probe

Four binary factors form the cycle

\[
a=b,\qquad b\ne c,\qquad c=d,\qquad d\ne a.
\]

Their incidence ranks include the skip `1 -> 3`; the kernel never assumes
adjacent ranks or a tree carrier.  Eliminating the internal ports leaves the
exact boundary relation `a != c`.

Three different factor orders give the same two-row result.  Their costs are
not the same: a boundary-aware order reaches frontier width 3, while joining
two initially disconnected factors reaches width 4.  This is the central
chart distinction:

\[
\boxed{\text{semantics is join-order invariant; search cost is boundary-width dependent.}}
\]

It is the geometric analogue of CYK's span discipline, generalized from
intervals to separators in an incidence hypergraph.

## Packed ambiguity

The second fixture supplies direct equality and an existential equality-chain.
They have identical typed boundary relations and are packed as two derivations
of one item; the cheaper local cost is retained.  An inequality relation with
the same interface remains separate, as does equality carrying a `principal`
guard.  The chart therefore compresses derivational ambiguity without
identifying different meanings or domains.

Natural join associativity/commutativity (up to canonical port order),
projection deduplication, and the identity relation are checked directly.
Four mutations target missing joins, order-dependent meaning, interface-only
packing, and guard erasure.

## Limits

This Work establishes an exact finite kernel and one cyclic fixture.  It does
not claim a complete parser for arbitrary infinite domains, tractable worst
case complexity, geometric realizability, or completeness of any rewrite
grammar.  Width is observed here, not promoted as a global complexity theorem.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/geometric_chart.py
```

Frozen evidence: [geometric-chart-kernel-v1.json](evidence/geometric-chart-kernel-v1.json).
It records 24/24 checks, four caught mutations, archive SHA-256
`007e4a1c950b85d0200bbe5d4223fc371148a16a2a5df7739d6357637a8dc28a`,
and report digest
`2876ec4a1a01a786d3d99e0d381eb98607ecf2393ca80881ffafd15d7d23c55f`.

## Status

**Kernel promoted, complexity and completeness open.**
