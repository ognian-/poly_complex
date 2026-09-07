# Typed EML on the higher-response carrier

Status: exact finite theorem. Date: 2026-09-07.

Let `L=log/3` and represent both the lattice input `3a` and unit input
`exp(3b)` by coordinates `a,b` in `R/9`.  The typed p-adic EML gate becomes

\[
 \widehat E(a,b)=L\bigl(\exp(3a)-3b\bigr).             \tag{1893.1}
\]

Exhaustive evaluation shows that every left and every right translation of
`Ehat` is a permutation of its 81-element carrier.  It is therefore a
quasigroup, with a unique right identity `0`, no left identity, and genuine
nonassociativity and noncommutativity.

This supplies ETP with a new finite operation cell and lets an EML-shaped
tree fold entirely in response coordinates.  It does **not** make the gate
semantically one-sorted.  An incidence still records one of two adapters:

\[
 a\mapsto3a\quad\text{for the lattice port},\qquad
 b\mapsto\exp(3b)\quad\text{for the unit port}.         \tag{1893.2}
\]

In particular, a gate output feeds a right port directly as a unit, while a
left-port use passes through logarithm.  The common carrier compresses the
calculation; the port colour preserves its meaning.

Evidence: [certificate](evidence/typed-eml-higher-response-v1.json).

> **Freeze evidence, not ontology.**

