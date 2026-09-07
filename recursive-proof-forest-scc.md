# Packed proof forests and recursive SCCs

Status: structural analysis of the heuristic chart. Date: 2026-09-07.

## 1. Five cyclic explanation regions

The 60-node dependency chart has 66 directed incidences and 54 strongly
connected components.  Five components are nontrivial:

1. split `tau` tower / finite dual tree;
2. trace relation / trace monodromy;
3. successor equivariance / transfer cylinder;
4. angular coordinate / principal coordinate / unit normal form; and
5. unit-orbit reconstruction / stratified atlas.

Their internal cycle ranks are `1,1,1,2,1`.  Every one has a nonempty
external premise boundary.  For example, the unit-normal-form cycle still
requires Kähler `dlog`, `mu_3` translation, residue sign, and p-adic
logarithm.  It cannot prove itself by circulating around the SCC.

This gives a precise rule for reflective cycles:

\[
 \boxed{\text{contract an SCC for search, but retain its external support
 and every internal derivation.}}                       \tag{1859.1}
\]

The contracted graph is a 54-vertex DAG with 54 cross-component edges.

## 2. Proof support rather than shortest paths

Minimal seed supports are computed as antichains of seed sets.  The unit
normal form needs four independent seeds; the norm-fibre question needs
seven; the stratified atlas needs eight; the unified packet needs eighteen;
and the final guarded attack request needs twenty.

These supports provide two useful views:

- a lower bound on which observers a proposed proof must actually use; and
- an ablation test—removing any indispensable seed should break the route.

They are not proofs.  The packed chart retains six parallel derivation
nodes even when they have the same minimal support.  Cost and shortest-path
views never delete longer histories.

## 3. Under-connected components

The undirected chart has four components.  Three small pieces contain the
two-colour trace/norm packet, finite-trace coherence, and the finite window.
Their separation is useful search output: the next meta-grammar should ask
whether stacky transport links the trace packet, whether witness
base-change links finite coherence, and whether the finite window is a
required premise of the completion diamond.

No edge is inserted merely to improve connectivity.  Those are candidate
rules for mathematical review.

> **Freeze evidence, not ontology.**
