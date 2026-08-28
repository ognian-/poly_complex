# Work 194 — displayed totalizations of factor and EML state

Status: complete.

Date: 2026-08-28.

Second work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 194 makes the charter's first candidate construction literal.  For each
of the bounded total semantic-state functors

\[
X:J(P)\longrightarrow\mathsf{FinSet},
\tag{194.1}
\]

it constructs the displayed total space

\[
\int X=\{(I,x):I\in J(P),\ x\in X(I)\}.
\tag{194.2}
\]

An ideal inclusion \(I\subseteq J\) contributes the unique displayed arrow

\[
(I,x)\longrightarrow (J,X(I\subseteq J)(x)).
\tag{194.3}
\]

This is an exact category-of-elements construction for the supplied finite
fixtures.  It is useful because dependency position and semantic value now
live in one carrier, but it remains a candidate representation—not an
ontology for every complex.

## 2. Exact total spaces

The construction retains the base ideal in every point.  Repeated integer
state codes at different ideals therefore remain distinct displayed points.
Identity arrows are included in the arrow counts.

| fixture | base objects | base arrows | total objects | total arrows | cover arrows |
|---|---:|---:|---:|---:|---:|
| factor zero section | 16 | 81 | 256 | 2,401 | 768 |
| EML expanded | 5 | 14 | 35 | 98 | 35 |
| EML shared | 3 | 6 | 21 | 42 | 14 |

Every represented cover and every ideal inclusion has exactly one outgoing
lift from every state over its source.  Thus each projection

\[
\pi:\int X\longrightarrow J(P)
\tag{194.4}
\]

is a discrete opfibration on the bounded fixture.  A deliberately partial
guarded update is rejected: the present construction does not erase the
difference between a total state functor and a partial one.

## 3. Routes and lifted diamonds

The total space retains route occurrences even when their composite displayed
arrow agrees.  The exact census is:

| fixture | complete base routes | lifted routes | base diamonds | lifted diamonds |
|---|---:|---:|---:|---:|
| factor | 24 | 1,944 | 24 | 864 |
| EML expanded | 2 | 14 | 1 | 7 |
| EML shared | 1 | 7 | 0 | 0 |

All lifted route endpoints and all lifted square boundaries agree.  The
factor figure \(1,944=24\cdot81\) records every event order from every initial
defect state.  Its \(864\) squares are state-indexed lifts of the 24 base
diamonds; they are displayed semantic comparisons, not inferred native or
proof cells.

## 4. The total space sees different kinds of semantic geometry

For factor normalization, all 256 displayed points lie in one undirected
cover component.  Distinct defect states coalesce as coordinates are
normalized.

For EML, the exact rational input token is preserved by every update.  Hence
the expanded total space has seven components of size five and the shared
space has seven components of size three:

\[
\pi_0\!\left(\int X_{\mathrm{expanded}}\right)
\cong
\pi_0\!\left(\int X_{\mathrm{shared}}\right)
\cong \{\text{seven input tokens}\}.
\tag{194.5}
\]

This is the first small indication that totalization can expose semantic
behavior geometrically: normalization connects state fibers, whereas EML
evaluation preserves input-indexed components.  Component counts alone do
not classify either semantics.

## 5. Natural maps become maps of total spaces

Two factor transformations were lifted:

* translation from the zero section to anchor \((1,2,0,1)\); and
* coordinate reversal \((0,1,2,3)\mapsto(3,2,1,0)\), with the named bases
  reindexed too.

Each has 16 natural components and 32 naturality squares.  On total spaces,
each is bijective on all 256 objects, all 2,401 arrows, all 1,944 lifted
routes, and all 864 lifted diamonds.  Both are literal totalization
isomorphisms.  This strengthens the earlier endpoint description: the whole
displayed carrier, not just released values, is transported.

## 6. EML sharing is a precise lossy fold

The Work-184 natural transformation induces

\[
\int X_{\mathrm{expanded}}
\longrightarrow
\int X_{\mathrm{shared}}.
\tag{194.6}
\]

Its behavior is now visible at every layer:

| layer | source | target/image | largest fiber |
|---|---:|---:|---:|
| base objects | 5 | 3 | 3 |
| displayed objects | 35 | 21 | 3 |
| displayed arrows | 98 | 42 | 5 |
| complete route lifts | 14 | 7 | 2 |
| lifted diamonds | 7 | 0 nondegenerate | — |

The map is surjective on displayed objects and arrows, faithful because these
categories are thin on each fixed pair, but not full: two incomparable
expanded midpoints can map to the same shared point, whose identity arrow has
no arrow between that exact source pair.  It is not an isomorphism.

Both expanded routes map to the one shared route for each input.  Every one
of the seven lifted expanded diamonds becomes degenerate: its two independent
\(u\)-occurrences have been identified.  Thus sharing preserves the guarded
semantic endpoint while contracting route and comparison geometry.

## 7. What this earns—and what it does not

The evidence supports four bounded statements:

1. the factor, expanded EML, and shared EML state functors have literal finite
   displayed totalizations;
2. their projections have unique lifts of every represented base arrow from
   every displayed state;
3. factor translation and reindexing induce totalization isomorphisms; and
4. EML sharing induces a surjective non-full fold that contracts routes and
   lifted diamonds.

It does not support:

* identifying every computational complex with a category of elements;
* totalizing arbitrary partial guarded maps by silently dropping domains;
* treating a state code without its ideal as a point;
* promoting lifted semantic diamonds to native, proof, or branch cells;
* calling EML sharing an equivalence;
* treating connected components as complete semantic invariants; or
* reconstructing an arbitrary source carrier from its projection.

The result therefore passes the intended test: totalization is constructive
and discriminating enough to retain, while its exact admission boundary stays
visible.

## 8. Verification

The release gate reconstructs only the pinned Work-183 and Work-184 fixtures,
then checks every displayed point, interval arrow, cover lift, route lift,
diamond lift, naturality square, induced object/arrow image, component, and
lossy fold fiber.  It rejects eleven focused mutations and never runs a
predecessor experiment.

The executable report has identifier

```text
Coh_poly/work194-displayed-state-totalization/v1
```

and digest

```text
947be04cd1d6d7e9075e028c1ca5eadbcdc4f7915ef25184ce4960f6fe324153
```

Work 195 next supplies something totalization cannot invent: a native
non-Boolean polynomial patch with nonconstant semantics and oriented integral
incidence.
