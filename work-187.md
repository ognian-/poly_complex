# Work 187 — a native overlap triangle wins the non-Boolean tournament

Status: complete.

Date: 2026-08-28.

Seventh work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 187 compares the smallest native non-cubical carriers by literal token
fidelity, semantics, regularity, subdivision preconditions, and metric demand.
The evidence selects Work-44 cell 23, a native overlap triangle:

\[
v_{11}\xrightarrow{e_{27}}v_{20}\xrightarrow{e_{45}}v_{10}
\qquad\text{versus}\qquad
v_{11}\xrightarrow{e_{29}}v_{10}.
\tag{187.1}
\]

Its boundary is the oriented token chain

\[
\partial F_{23}=e_{27}+e_{45}-e_{29}.
\tag{187.2}
\]

This is the smallest positive carrier that is both genuinely non-Boolean and
compatible with an ordinary simplicial subdivision.  The decision is a probe
choice, not an ontological promotion.

## 2. Literal native inventory

The Work-44 fiber is reconstructed narrowly from its public constructors.  It
has

```text
50 state vertices
111 occurrence-sensitive edge tokens
83 supplied path-pair 2-cells
0 unresolved branchings.
```

The exact route-shape census is

| route lengths | cells | interpretation |
|---:|---:|---|
| (1,1) | 33 | bigons |
| (2,1) | 9 | triangles |
| (1,3) | 5 | asymmetric quadrilaterals |
| (3,1) | 1 | asymmetric quadrilateral |
| (2,2) | 35 | square-shaped cells |

The 35 square-shaped cells were already the cubical subject of Work 141.  The
remaining 48 form this tournament.

For all 48, both boundary paths compose exactly, their endpoints agree, all
edge tokens remain distinct, the polygonal vertex tokens remain distinct, and
the established polynomial semantics agrees at every boundary state.  Thus
non-Boolean shape is not a defect: all 48 are regular tokenized CW boundaries
with supplied native fillers.

## 3. The tournament rule

The selection is lexicographic rather than based on an opaque score:

1. require a supplied native 2-cell with exact composable paths and semantics;
2. retain every boundary edge token and require a regular tokenized CW boundary;
3. for this probe, require ordinary simplicial compatibility and the
   preconditions for a token-preserving cone subdivision;
4. require no canonical metric and infer no proof role; and
5. minimize the number of boundary edges, then choose the least frozen cell id.

Triangles and asymmetric quadrilaterals satisfy the first four conditions.
Triangles have three boundary edges rather than four, so their class wins
uniquely.  Cell 23 is the least frozen triangle identifier.

## 4. Why the triangle is genuinely non-Boolean

At the source term

\[
(((0+0)\cdot0)+x),
\tag{187.3}
\]

the two-step route first applies `add-zero` inside the left multiplicand and
then `mul-zero`.  The direct route applies the overlapping outer `mul-zero`
immediately.  Both reach

\[
(0+x)
\tag{187.4}
\]

and both evaluate exactly to \(x\).

The events are nested, not independent axes.  The cell therefore cannot be
relabelled as a Boolean scheduling square.  Its unequal route lengths are the
new information to preserve.

## 5. Why the other candidates remain alive

The 33 native bigons are regular tokenized CW cells with two distinct parallel
edge tokens, but an abstract simplicial complex cannot represent two edges on
the same vertex pair.  They are deferred to a CW or \(\Delta\)-complex probe;
they are not declared invalid.

The six asymmetric quadrilaterals are ordinary positive candidates.  They are
deferred because they use four boundary edges without exposing a feature that
the smaller triangle cannot already test.  A one-versus-three-sensitive
invariant, or a failure of the triangle construction, reopens them immediately.

Work 144's coupled-color object remains the negative higher-dimensional
control.  It has ranks

\[
(5,9,3),\qquad H_*\cong(\mathbb Z,\mathbb Z^2,0),
\tag{187.5}
\]

three supplied squares, and eight subsets but only five outcomes.  Its colored
top combination has nonzero boundary and no supplied joint 3-cell.  Work 187
does not infer one.  A literal joint colored filler with an exact
token-preserving boundary is its reopening witness.

## 6. Metric and cell-role policy

Only combinatorial boundary incidence and orientation are used.  Unit edge
lengths do not force a canonical Euclidean realization, angle, curvature, CAT
condition, or Hodge weight.  Work 188 may declare an auxiliary reference
realization if needed, but the integral chain construction must not depend on
it.

Likewise, the native Work-44 path-pair cell remains a native rewrite 2-cell.
Its exact semantic equality neither turns it into a Boolean cell nor promotes
it to the proof-cell type separated in Work 186.

## 7. Consequence for the unified direction

The semantic-state campaign now has a concrete carrier beyond concurrency
cubes:

\[
\boxed{
\text{directed comparison geometry can have unequal boundary routes while
retaining exact semantics and integral incidence.}}
\tag{187.6}
\]

This is a useful bridge.  The polynomial rewrite line supplies the actual
overlap cell, the typed semantic line supplies the distinction between route
and value, and the topological line supplies the language needed to subdivide
and integrate without inventing commutation.

## 8. Retained boundaries

Work 187 does not assert:

* that bigons are invalid or permanently rejected;
* that asymmetric quadrilaterals are invalid or permanently rejected;
* a joint filler for the coupled-color control;
* that every non-Boolean cell is regular;
* erasure of edge or route tokens under semantic equality;
* cubical independence for the selected overlap triangle;
* a proof-relevant role for the selected cell; or
* a canonical metric, CAT condition, or curvature.

## 9. Verification

The release gate freshly enumerates the 83 native cells, audits all 48
non-cubical boundaries, reconstructs the unique selection, checks the frozen
coupled-color evidence without replaying its campaign, and rejects ten focused
mutations plus a corrupt seal.

The report identifier is

```text
Coh_poly/work187-nonboolean-candidate-tournament/v1
```

with digest

```text
53299a05c9277de4ef52f7041afb760b2dcdce79a64bb31c97c1ae30fa65084e
```

Work 188 will construct the token-preserving oriented subdivision, dual data,
semantic image, and local integral chain identity for cell 23.
