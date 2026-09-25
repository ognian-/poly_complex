# Three native finite incidence receivers

These constructors have explicit, different hypotheses. They do not identify
all folds, all trace graphs or all hypergraph rewrites with a single operation.
Their implementations are in `apoly/theory259_incidence.py`; `construct(kind,
payload)` returns actual data, a scoped obstruction, guard rejection, or budget
stop. Shape and exact integer guards reject booleans and floating values.

## Block-incidence restriction and Möbius inversion

Native kind: `incidence_fold`.

Input is an actual finite poset order matrix and a partition into nonempty
blocks (or the empty poset/empty partition). With element indicator inclusion I
and zeta matrix Z, `ZI=IB` exists exactly when each source block has a constant
downset count across every target block. The algorithm either returns two
targets with unequal counts or constructs the integral B and its inverse.

The proof from Theory258 is native here: `Z=1+N`, `N^n=0`; injectivity of I
implies `(B−1)^n=0`. Thus the integer geometric-series inverse satisfies
`Z^-1 I=I B^-1`. No block ordering or averaging is required. Matrices act over
any abelian group; no rationalization is hidden in the resulting integer
identities, although rational elimination is used to calculate the inverse
and its integrality/equations are independently checked. A block indicator
does not reconstruct the original poset or make all its operations descend.

The Boolean diamond yields restricted matrices
`B=[[1,0,0],[1,1,0],[1,2,1]]` and
`B^-1=[[1,0,0],[-1,1,0],[1,-2,1]]`. Reordering block labels still works;
merging elements with different source-block counts gives an explicit failure.

## Partial trace-action cubical chains

Native kind: `partial_trace_chains`.

Input consists of finitely many partial state maps and specified unordered
independence pairs. For independent a,b, the two partial composites must be
equal as partial maps: both their domains and endpoints agree. Pairwise
commutation is exactly what is needed for the maps to factor through the
presented trace monoid. Endpoint agreement only where both happen to exist is
insufficient.

A d-cell is `(s;a1<...<ad)` with pairwise independent labels whose composite
is defined at s. Every reordered composite has the same domain; all its faces
therefore exist. Define

    d(s;A) = sum_i (-1)^i ((a_i.s;A\a_i) - (s;A\a_i)).

For each unordered label pair, the two orders in d² have opposite signs;
partial commutation identifies their shifted states. All terms cancel. The
constructor retains these addressed basis cells, returns integral boundary
matrices and verifies d²=0. Optional rational homology ranks are labelled as
such, not treated as a computation of integral torsion.

The two-state strip with a loops at both states and b defined only from 0 to 1
has ranks (2,3,1) and rational homology (1,1,0). Removing a at state 1 causes a
domain-mismatch obstruction. Three commuting loops on one state give ranks
(1,3,3,1) and zero boundaries. Enumeration is explicitly bounded; a budget stop
does not prove absence of higher cells.

## Monic graph DPO with retained boundary

Native kind: `monic_graph_dpo`.

The input is a span of injective finite directed multigraph maps `L←K→R`,
an injective matching `L→G`, and a list of exposed vertices of G. Parallel
edges and loops are occurrences, not collapsed pairs. First remove the matched
vertices/edges of `L\K`. An edge retained in G cannot meet a deleted vertex;
if it does, the constructor returns the addressed dangling obstruction.
Exposed vertices cannot be deleted by an interface-preserving rewrite.

If these conditions hold, the remaining graph D contains K. Construct H by
gluing a fresh copy of `R\K` to D, identifying only the supplied K images.
The returned maps form the two pushout squares `G=L+_K D` and `H=D+_K R`.
Proof: the vertex and edge sets are the indicated disjoint unions modulo the
injective K identifications. Incidence descends because all supplied maps
preserve it and the dangling condition makes D a subgraph. A compatible pair
of graph maps factors uniquely on vertices and edges, and its incidence
equations follow on each summand. This is the graph-presheaf pushout universal
property, with the actual maps retained.

The path replacement pilot deletes an internal path vertex and creates one
edge, while retaining the external boundary and an unrelated edge. An extra
edge at the deleted vertex is a genuine obstruction. A requested exposed
deleted vertex is a different interface obstruction even when plain graph
DPO would exist. Nonmonic matching is outside this receiver, not impossible
in every rewrite formalism.

This finite graph subcase is not a general hypergraph, ribbon or free-Frobenius
semantic equivalence theorem. Those source hypotheses remain separate. The
project gain is an actual native receiver and its witnesses, not a claim of
new universal categorical mathematics. `automatic_promotions=0`.
