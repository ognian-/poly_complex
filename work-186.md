# Work 186 — semantic comparison cells are not proof cells

Status: complete.

Date: 2026-08-28.

Sixth work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 186 constructs witnessed semantic comparison cells for every supplied
enabled-pair square in the two positive sectors:

\[
24\text{ factor cells}+1\text{ guarded EML cell}.
\tag{186.1}
\]

It then compares them with the literal Work-126 proof inventory.  The exact
result is a separation with a typed adapter rule:

\[
\boxed{
\text{proof cell admitted}
\iff
\text{literal proof constructor}
+\text{ exact adapter matching both boundary paths}.}
\tag{186.2}
\]

No current Boolean state square satisfies the right side.  Work 126 does
contain one valid proof comparison cell, but its boundary is a named macro
versus its literal expansion, not an independent-event state square.

## 2. State squares retain two routes

For an ideal (I\) and two concurrently enabled events (e,f), a state-square
record retains:

* all four state-object type tokens;
* the two distinct route words ((e,f)) and ((f,e));
* both exact guarded composites;
* the supplied enabled-pair witness; and
* the fact that no proof constructor has been supplied.

The semantic comparison cell records the equality

\[
u_{I+e,f}u_{I,e}=u_{I+f,e}u_{I,f}
\tag{186.3}
\]

including the exact common domain.  It does not quotient the route words and
does not acquire proof rank merely because equation (186.3) holds.

## 3. Factor comparison cells

The factor (Q_4) has 24 enabled-pair squares.  Their source objects vary in
size, so the comparison is tested on

\[
864
\tag{186.4}
\]

guarded state inputs in total.  All 24 comparison cells verify with no
failure.  There are six event-pair word shapes, appearing at multiple
occurrence-sensitive source ideals; all 24 state-square tokens remain
distinct.

These cells witness semantic commutation of coordinate normalization.  They
do not assert a proof system in which the two normalization derivations are
identified.

## 4. EML comparison cell

The expanded EML occurrence diagram has one square, comparing

\[
(u_L,u_R)
\qquad\text{and}\qquad
(u_R,u_L).
\tag{186.5}
\]

Its two guarded composites agree on all seven rational input tokens.  The
resulting semantic comparison cell retains both occurrence words and the
positivity domains.  There is no supplied EML proof-comparison constructor,
so no proof cell is admitted.

## 5. Narrow Work-126 proof inventory

Work 186 reconstructs only the selected path and cell inventory needed for
the adapter test; it does not replay the Work-126 campaign or gate.

The inventory contains:

```text
22 named derivation paths
2 parallel-path families
1 declared comparison cell
0 endpoint-cell factories.
```

The one declared cell compares the named short E4 associativity macro with
its literal two-step expansion.  Its declaration identifier, macro digest,
and expansion-path digest all verify.  It is a positive proof-relevant
2-cell.

However, its boundary kind is

\[
\text{macro token}\Longleftrightarrow\text{literal expansion},
\tag{186.6}
\]

not a square of two independent state updates.

## 6. The Peiffer control

The two E46 Peiffer derivations both have length four.  Their middle rewrites
occur in opposite orders and their path digests and address traces are
distinct.  They supply:

* a fork/join state square;
* exact matching of the state routes to the two derivation boundaries; and
* common source and target terms.

They do **not** supply a declared comparison cell.  The sole Work-126 cell
matches neither Peiffer path digest, and the inventory has no endpoint-cell
factory.  Thus

\[
\text{state square}+
\text{parallel proof paths}+
\text{common endpoints}
\centernot\Longrightarrow
\text{proof 2-cell}.
\tag{186.7}
\]

The exact reopening witness is a declaration whose boundary binds those two
Peiffer path digests.

## 7. Adapter decision matrix

| boundary | state square | semantic equality | proof constructor | semantic cell | proof cell |
|---|:---:|:---:|:---:|:---:|:---:|
| factor enabled pair | yes | yes | no | yes | no |
| expanded EML enabled pair | yes | yes | no | yes | no |
| ETP Peiffer pair | yes | yes | no | yes | no |
| Work-126 macro/expansion | no | yes | yes | no | yes |

The table makes neither column privileged.  Semantic cells and proof cells
answer different questions and can coexist when an explicit adapter is later
supplied.

## 8. Higher missing-filler controls

Two closed lower-dimensional boundaries remain unfilled:

1. Work 136's checkerboard data supplies all twelve pair supports but no
   common joint source history.
2. Work 171's route hexagon supplies six adjacent-swap edges but no Boolean
   three-cell or proof-relevant 3-constructor.

Neither filler is inferred.  Their reopening witnesses remain respectively a
joint-lift token and a supplied source/higher constructor.

This prevents a dangerous bootstrapping error: once semantic comparison cells
exist, one still cannot fill every closed comparison boundary automatically.

## 9. Consequence for the global theory

The arrangement of operations now carries two rigorously distinct forms of
coherence:

\[
\begin{array}{rcl}
\text{semantic coherence}&=&\text{equality/comparison of state maps},\\
\text{proof coherence}&=&\text{a proof-relevant constructor between paths}.
\end{array}
\tag{186.8}
\]

The first follows from exact local diamonds.  The second requires an
additional layer.  A future global object can house both without identifying
them, with equation (186.2) governing any adapter.

## 10. Retained boundaries

Work 186 does not assert:

* quotienting of event-route tokens by semantic equality;
* proof rank for semantic comparison cells;
* a declared ETP Peiffer filler;
* that the Work-126 macro cell is a state square;
* an endpoint-based proof-cell factory;
* joint fillers from pairwise comparison cells;
* source cells from closed route-dual boundaries; or
* a global identification of semantic and proof-cell types.

## 11. Verification

The release gate freshly reconstructs all 25 semantic state squares and
cells, checks 871 guarded inputs, validates the narrow proof inventory and
four-way decision matrix, and rejects nine focused mutations plus a corrupt
seal.  Prior gates are not replayed.

The report identifier is

```text
Coh_poly/work186-semantic-proof-comparisons/v1
```

with digest

```text
c6aca818abc24b47e3526665a278bd4d6a0508e7e89806d2b1c95d40b7af7210
```

Work 187 now turns to the non-Boolean candidate tournament.
