# Work 181 — semantic-state charter

Status: complete.

Date: 2026-08-28.

First work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 181 freezes an executable boundary for asking when the state geometry of
Theory 9 carries actual semantics.  It does not construct the promised
functors and does not select a non-Boolean carrier.

The campaign's central object is provisionally written

\[
X:J(P)\longrightarrow\mathcal C,
\tag{181.1}
\]

where (P) is a finite dependency poset and (J(P)) is its thin category of
order ideals.  The notation deliberately does **not** choose one global
\(\mathcal C\).  Factor states and guarded EML valuations have different
types; the campaign tests whether they satisfy the same finite diagram laws.

The executable charter is
`apoly/semantic_state_charter.py`.  Its frozen report has identifier

```text
Coh_poly/work181-semantic-state-charter/v1
```

and digest

```text
aaf99191c454fd8bf27563e8c0c63e4d5f85cffa1de6b51319e31e996bc5164c
```

## 2. Minimal typed interface

The charter separates fourteen fields:

```text
dependency          finite poset P
ideal_category      thin category J(P)
state               sector-specific object X(I)
cover_update        typed partial morphism X(I) -> X(I+e)
guard               domain predicate retained by an arrow
diamond             witnessed comparison of concurrent covers
route_composite     composite along a maximal chain
semantic_cell       comparison of boundary composites
proof_cell          separately supplied proof-relevant constructor
diagram_map         object/arrow map with checked squares
sharing_fold        possibly noninjective diagram map
path_pair_cell      supplied directed cell between parallel paths
metric              optional declared carrier geometry
index               optional virtual family and schedule
```

The important choice is that these are fields, not consequences of one
another.  In particular,

\[
\text{diamond witness}
\not\Rightarrow
\text{proof 2-cell},
\qquad
\text{same terminal value}
\not\Rightarrow
\text{diagram isomorphism}.
\tag{181.2}
\]

## 3. The local-to-global target

For an ideal (I\in J(P)) and an enabled event (e\notin I), a cover update
has the form

\[
u_{I,e}:X(I)\longrightarrow X(I\cup\{e\}).
\tag{181.3}
\]

When (e) and (f) are concurrently enabled, the required local datum is
the typed diamond

\[
u_{I\cup\{e\},f}\,u_{I,e}
=
u_{I\cup\{f\},e}\,u_{I,f}.
\tag{181.4}
\]

Work 182 will test the precise theorem suggested by (181.4): cover updates
extend to a functor on the entire ideal category exactly when these local
diamonds cohere.  The route theorem from Work 170 suggests that adjacent
incomparable swaps should be enough, but Work 181 records this as a target,
not an accomplished result.

Guards are part of the arrow type.  For a partial EML update the correct
shape is therefore closer to

\[
u_{I,e}:X(I)|_{D_{I,e}}\longrightarrow X(I+e)
\tag{181.5}
\]

than to an unqualified total function.  Erasing (D_{I,e}) is an invalid
promotion even when a finite safe-real sample happens to pass.

## 4. Two independent positive sectors

### 4.1 Factor normalization

The Work-170 fixture has four independent affine-defect corrections.  Its
dependency poset is a four-element antichain, hence

\[
|J(P)|=16,
\qquad
|\operatorname{LinExt}(P)|=24.
\tag{181.6}
\]

Pinned evidence already shows that each correction preserves the named
release, all routes reach the zero section, coordinate permutations act on
the route geometry, and translations are natural only when their section is
translated too.  Work 183 must upgrade those tables to typed morphisms for
every ideal inclusion and prove identity and composition.

### 4.2 Guarded safe-real EML

For

\[
u=E(x,1),\qquad z=E(u,u),
\qquad E(a,b)=e^a-\log b,
\tag{181.7}
\]

the expanded occurrence presentation has five ideal states, two schedules,
and one scheduling square.  The shared DAG has three states and one schedule.
The known ideal map has fiber sizes

\[
(1,1,3).
\tag{181.8}
\]

It preserves the tested safe-real terminal meaning while collapsing the
square.  Work 184 must decide whether this map is a strict functor, quotient,
natural transformation, or weaker typed diagram morphism.  It may not be
called an isomorphism, and no complex branch information is present.

The factor and EML targets are intentionally different.  A shared theorem
must quantify only over the typed diagram laws they literally share.

## 5. Comparison controls

Three controls prevent semantic coherence from manufacturing proof or joint
structure.

1. Work 136 supplies two history ensembles with equal pair support but
   different triple support.  A source history or joint-lift token is needed
   to reopen the missing joint comparison.
2. Work 171 supplies a full route hexagon with all adjacent-swap edges but no
   source three-cell.  Its cycle is not filled merely because it closes.
3. Work 178 supplies an ETP scheduling square.  A proof-comparison cell still
   requires a matching proof-relevant Work-126 constructor.

Thus the campaign will distinguish at least

\[
\text{commuting maps},\quad
\text{witnessed semantic comparison},\quad
\text{proof-relevant comparison},\quad
\text{higher joint filler}.
\tag{181.9}
\]

## 6. Non-Boolean candidate corpus

The candidate screen is frozen but deliberately undecided:

| candidate | count | supplied cell? | exact boundary issue |
|---|---:|:---:|---|
| Work-141 native bigon | 33 | yes | parallel edge tokens |
| Work-141 native triangle | 9 | yes | two steps versus one |
| Work-141 asymmetric quadrilateral | 6 | yes | one step versus three |
| Work-144 coupled-color shell | 1 | no | eight subsets collapse to five outcomes |

The first three are genuine two-cells in the native operation complex.  The
last is a negative control with no admitted three-cell.  Work 187 will compare
them by literal criteria: token fidelity, directed source and target,
semantic comparison, regularity needed by the carrier model, integral
subdivisibility, and metric commitments.

The route language must change outside the Boolean sector.  A triangle may
carry two parallel boundary paths, but it does not carry

\[
2^2\text{ independent states and }2!\text{ event orders}
\tag{181.10}
\]

merely because it is two-dimensional.  A successful extension should retain
the path tokens and comparison while refusing that false count.

## 7. Why this is a global-theory probe

Theory 9 established a common combinatorial source:

\[
P\mapsto J(P)\mapsto
\{\text{states, routes, swaps, staircase chains}\}.
\tag{181.11}
\]

The present campaign asks whether semantics is a compatible decoration of
that source.  If the local-diamond theorem and two literal sector functors
survive, the common kernel becomes more than execution combinatorics:

\[
\boxed{
\text{local semantic updates}
+\text{ witnessed diamonds}
\Longrightarrow
\text{global semantic state diagram}.}
\tag{181.12}
\]

If the non-Boolean cell also admits a token-preserving integral subdivision,
then Boolean concurrency and directed comparison cells will share a chain
interface without being identified geometrically.  That is the desired kind
of unification: a shared law with typed distinctions intact.

## 8. Frozen nonclaims

Work 181 does not claim:

* that dependency-poset isomorphism identifies semantic targets;
* that a state diamond supplies a proof 2-cell;
* that pairwise comparisons infer a joint filler;
* that EML sharing is invertible or preserves state cells;
* complex branch or monodromy transport from safe-real evidence;
* that a native path-pair cell is Boolean or cubical;
* a canonical metric on a non-Boolean subdivision;
* schedule legality without a dependency guard;
* that either semantic functor or any subdivision has already been built; or
* a universal semantic category, higher category, compiler IR, or final
  ontology.

Every absent adapter remains a future discovery target if its missing witness
is supplied.

## 9. Verification

The release gate checks the eight source hashes without executing predecessor
reports.  It verifies the fourteen-field interface, both positive sector
boundaries, all comparison controls, the complete candidate corpus, ten
focused mutations, the Work-180 ancestry, and the exact Work-181 change
scope.

Run it with:

```bash
/home/ogi-agent/.local/glibc-chroot/lib64/ld-linux-x86-64.so.2 \
  --library-path /home/ogi-agent/.local/glibc-chroot/lib64:/home/ogi-agent/.local/glibc-chroot/usr/lib64:/home/ogi-agent/.local/sage-10.9/lib \
  /home/ogi-agent/.local/sage-10.9/bin/python3.12 \
  experiments/exp196_semantic_state_charter.py
```

The next work is the generic local-diamond extension theorem.
