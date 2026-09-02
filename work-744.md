# Work 744 — Typed inside/outside actions

## Result

The chart's “outside” is now an action, not an informal surrounding picture.
For an inside item `P` with interface `B`, an outside context `C[-]` attaches at
`B` and closes some or all exposed ports.  Every observer tested obeys the same
three structural laws:

1. the empty context acts as identity;
2. nested contexts act by composition;
3. equal typed denotations remain equal after contextual action.

This commonality is categorical, not literal.  The five concrete actions are:

| observer | outside action |
|---|---|
| polynomial | multiplication by a spectator polynomial |
| proof address | two-sided whiskering |
| guarded analytic jet | dual-number chain rule |
| fold | outer-map composition |
| metric | contravariant Gram pullback |

All identity, composition, and congruence equations are checked exactly on
bounded witnesses.  The jet panel keeps the guard `x != 0`; the metric panel
detects reversing the pullback order.

## Relational inside/outside theorem

The native chart example is especially small.  The inside relation has ports
`(x,y)` and the outside relation has `(y,o)`.  Natural join glues `y`, and
projection closes it:

\[
 C[R]=\exists y\,\bigl(R(x,y)\wedge C(y,o)\bigr).
\]

Two independently derived equality relations give the same exterior
inequality relation.  Replacing the inside by inequality gives exterior
equality, so a merely interface-compatible but semantically unequal item is
not conflated.  This is the finite exact inside–outside principle the campaign
needs.

## Consequence

The global relation complex may share one combinatorial notion of attachment
while each lineage supplies its own representation of contexts.  This avoids
two opposite failures: a silo per lineage, or an untyped claim that polynomial
multiplication, proof whiskering, analytic substitution, fold composition, and
metric pullback are the same operation.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/geometric_chart_contexts.py
```

Frozen evidence: [geometric-chart-contexts-v1.json](evidence/geometric-chart-contexts-v1.json).
It records 24/24 checks and four caught mutations, archive SHA-256
`8653c01aeaa35fc1d99ce2a612d50049f3191ac7f46b2ba265f74307f2e96df4`,
and report digest
`c1c7c71be15615ea23335722e949dc6fe6bf6c6395c64925ceb97cc1c89a94d0`.

## Status

**Promoted for the five typed panels and finite relational kernel.**  A general
functorial semantics for every lineage remains a target, not a consequence.
