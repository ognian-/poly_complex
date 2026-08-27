# Work 145 — guarded histories across the frozen/current split

Status: production and formal core complete; integration facts to be appended.
Eleventh work of the witnessed operation-fold geometry campaign.

Date: 2026-08-27

Core artifacts:

- `apoly/guarded_history_adapter.py` — inert frozen-Work2 aggregate
  projections and fresh exact v4 histories;
- `env-lean/EnvLean/GuardedHistoryAdapter.lean` — generic typed-history,
  path-weight, common-sink, guarded-inverse, metric-collapse, and filler
  obstruction theorems; and
- this log.

## 1. The adapter is intentionally asymmetric

The Work2 evidence is pinned at

```text
a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e
```

and the current audit lineage is anchored at

```text
ec8e8447f47e54efe0d000b2a81c4a746bb88e71.
```

Their common ancestor is

```text
49d0fb7b9d5bbc2ebd1d881386c6fbb46560f143.
```

Work2 is 50 commits beyond that ancestor and the selected current anchor is
49 commits beyond it.  No checkout, merge, Work2 import, or Work2 experiment
execution is part of the production build.

The asymmetry is mathematical as well as historical.  The selected Work2
witness rows were constructed in memory and not serialized.  We can therefore
expose their exact public row schemas, counts, ranks, certificate and stream
digests, but cannot honestly enumerate the original rows.  The current v4
fixture has only four occurrences, so all four are rebuilt literally.

The default self-check follows that boundary.  It performs the fresh v4
construction and the focused mutation attacks without reading old Git blobs.
An explicit replay flag may read the ten pinned Work2 blobs with `git show`
and `git cat-file`, parse the three theorem-ledger records, and compare inert
bytes and canonical digests.  Even that mode imports and executes no Work2
module.

## 2. Three frozen relation projections

The adapter parses, only in explicit replay mode, these canonical ledger
records:

```text
homology.graded-residual-orbit-completion          computed
topology.graded-inverse-law-simple-connectivity    proved
coherence.graded-endpoint-gap-completion           computed
```

Their canonical JSON record digests are respectively

```text
fe360c4c65ae3708242415111d67d5c301272e6218722eb6fd4e60fd7f1d445d
9eef2bc7834e8b494c45e4670d061c94ca24bcc24a4ac1c2ebdb01229578a5a1
a5c6d512ee1ecb42889c65c522138f099a0cebb7f2f7c2e424239bb0bf57292d.
```

All three retain the coefficient tag

\[
\mathbb F_2^4/\operatorname{XOR}.
\tag{145.1}
\]

They are relation-valued evidence, not a deterministic function selecting one
history or sink.

### Existing-skeleton joins

The Work2-41 projection records 315 deterministic rooted basis cycles, 267
accepted length-four joins of branch depth `(3,1)`, and 48 unresolved cycles.
The accepted peak profile is 256 mixed `1-3/2-2` and eleven `2-2/2-2`.
Post-240, 42 of 75 coordinates are resolved, covering 25 of 44 orbit keys and
leaving rank 33.

The graph keeps 61,786 vertices, 143,982 edges, and cycle rank 82,197.  Since
every accepted boundary uses old edges, the new cells add no vertices or
edges.  Boundary rank rises

\[
81882\longrightarrow82149,
\tag{145.2}
\]

and finite named-torus

\[
\operatorname{rank}H_1:315\longrightarrow48.
\tag{145.3}
\]

The retained higher accounting has

\[
C_2:199413\longrightarrow199680,
\qquad \ker\partial_2=117531,
\qquad H_2=H_3=0.
\tag{145.4}
\]

This does not kill finite \(H_1\), and it does not prove a global theorem.

### Guarded inverse completion

The alternative Work2-46 rooted presentation has 81,882 generators, 90,846
old polygon relators, and 315 guarded inverse bigons.  The inverse words have
length profile

\[
1^{279},\qquad2^{36},
\tag{145.5}
\]

and evaluation-support profile

\[
1^{279},\qquad3^{36}.
\tag{145.6}
\]

All 315 selected pairs are composable, exact reverses, equal-defect, and
zero-total-defect.  The replayed Tietze trace has 49,212 singleton pivots and
32,670 two-generator pivots, of which 81,567 come from old relations and 315
from inverse cells.  It leaves zero generators and zero relators.  Thus this
alternative finite named-torus completion has trivial \(\pi_1\).

The complete finite inverse registry has 16,956 pairs and 16,119 exact local
types, with multiplicity profile

\[
1^{16092},\qquad32^{27}.
\tag{145.7}
\]

The 315 selected instances occupy 284 types.  This finite theorem does not
transport to arbitrary descendants or to v4.

### Bounded compatible extensions

Work2-50 closes all seven selected slide misses by six alternate slides and
one unit slide, so all 59 child descriptors have literal transport.  None of
the 436 originally selected sink pairs has the same complete carrier.  Their
\(\Phi_M\) and defect values already agree in 426 cases.

All 436 endpoint gaps acquire exact-support common extensions with depth
profile

\[
(0,1)^{393},\quad(1,1)^{26},\quad(1,2)^{16},\quad(2,0)^1.
\tag{145.8}
\]

There are four replayed paths per frame, hence 1,744 complete paths.  Of the
436 endpoint maps, 148 are identity and 288 are nonidentity.  The closed
boundaries split into 70 square, fifteen mixed, 346 long, and five same-face
stellar-prism candidates; there are no six-square cubes.

The sixteen productive boundary buckets still carry zero declared coherent
three-cells.  The 436 new history edges join the 72 old disjoint edges,
leaving 392 graph components and making 499 of 656 generation-two vertices
reach a lower generation.  The remaining 157 composite-side-cell laws are
not erased.  Bounded endpoint saturation is evidence for possible compatible
choice, not a compatible-choice or global coherence theorem.

## 3. The exact integral v4 diamond

The current lineage contributes two literal histories:

\[
0000\to0001\to0011,
\qquad
0000\to0010\to0011.
\tag{145.9}
\]

Every step is one promoted full-collar shielded relabelling.  In path order,
the columns, centers, and variants are

\[
\begin{array}{c|c|c}
(-3,3,0)&3&\texttt{A/link-000}\\
(-1,-1,2)&2&\texttt{B/link-010}\\
(-3,3,0)&2&\texttt{A/link-000}\\
(-1,-1,2)&3&\texttt{B/link-001}.
\end{array}
\tag{145.10}
\]

Thus both paths have coefficient tag

\[
\mathbb Z^3/\operatorname{addition}
\tag{145.11}
\]

and exact total

\[
(-3,3,0)+(-1,-1,2)=(-4,2,2).
\tag{145.12}
\]

Every occurrence keeps the literal carrier, oriented tetrahedra, boundary
chain, complete link collar, exterior complement, and \(\Phi=0\), and every
one has an exact typed reverse.

The two first composed occurrences are literally equal to occurrences built
from their canonical sources.  The two second occurrences differ from fresh
ones only by the inherited semantic lineage name.  After forgetting exactly
that name, all four occurrences agree structurally with their fresh versions.
This is a useful distinction:

\[
\boxed{\text{same schema or column}\ne\text{same occurrence lineage}.}
\tag{145.13}
\]

The four occurrence digests are distinct.  The only safe literal sharing
between the two paths is their source and sink state.  Their intermediate
states, operation occurrences, and history edges remain separate.

The composed sink and canonical `G(empty)` have the same labelled semantic
vertices, faces, and carrier, but differ literally in semantic name and cone
origin.  The adapter records this carrier/semantic structural equality without
rewriting the provenance.

## 4. Carrier collapse is not operation collapse

The four v4 states and four forward edges form a diamond with two length-two
paths.  Adding the four separately typed reverse occurrences does not identify
them with the forward ones.

The unit undirected operation metric has

\[
d_{\mathrm{op}}(0000,0011)=2,
\qquad \operatorname{diam}=2.
\tag{145.14}
\]

All four decorations project to one unchanged carrier object.  Consequently
all six unordered state pairs are identified, all four forward edges contract,
the maximum state-fibre diameter is two, and

\[
d_{\mathrm{carrier}}=0.
\tag{145.15}
\]

The projection has neither a left inverse nor a positive co-Lipschitz lower
bound.  Work 142's one-step carrier/operation distinction is therefore visible
on an exact two-step history diamond.  Carrier equality remains evidence for
safe reuse of the carrier object, not authority to share operation
occurrences.

Finally, the parallel paths form one open boundary candidate and zero declared
two-cells.  A common sink is data of dimension one; it does not manufacture a
filler of dimension two.

## 5. Formal surface

`EnvLean.GuardedHistoryAdapter` proves, without proof escapes:

1. a generic weight fold on endpoint-typed paths and its append law under an
   explicit left unit and associativity;
2. common-sink records and prefix whiskering;
3. guarded forward/reverse round-trips of length two;
4. inverse-weight cancellation from an explicit cancellation hypothesis, and
   from equal weights in an exponent-two additive commutative monoid;
5. equality of the two exact face-word path totals and inequality of their
   occurrence paths;
6. equal A/B columns for distinct occurrence tokens;
7. failure of a left inverse and of every positive integral co-Lipschitz bound
   for the constant-carrier projection; and
8. the generic obstruction that parallel paths cannot inhabit an independently
   empty filler type.

The final Lean source SHA-256 is

```text
0159b00e54e1b4280f54078f33653cc87dcfe4bb8fb61f75e4ebdd5aefedba81.
```

## 6. Precise missing arrows

The adapter records ten absent arrows rather than collapsing adjacent ideas:

1. Work2 named-torus carrier to v4 tetrahedral macroball carrier;
2. Work2 guarded presentation to v4 shielded presentation;
3. \(\mathbb F_2^4/\mathrm{XOR}\) to \(\mathbb Z^3/\mathrm{addition}\);
4. Work2 Pachner occurrences to v4 shielded relabellings;
5. Work2 simple connectivity/coherence to the v4 diamond;
6. the sixteen productive buckets to coherent three-cells;
7. the v4 parallel boundary to a two-cell;
8. bounded compatible extensions to unique or contractible choice;
9. the finite canonical chain to arbitrary descendants; and
10. this adapter to the ETP/EML representation layer.

These are targets for discovery, not permanent impossibility declarations.
The earned common substrate is narrower and more useful: operations live as
typed occurrences in histories; histories may carry algebra-specific weights;
guards justify local reverses; common sinks certify joins; and higher cells
must still be supplied as evidence.

## 7. Executable boundary

The production report digest, frozen after the formal compile, exact v4
construction, optional inert provenance replay, and 24 focused fail-closed
attacks, is

```text
3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817.
```

The attacks reject commit/blob substitution, ledger-record forgery, aggregate
count drift, coefficient merging, relation-to-function promotion, selected
sink equality, endpoint-map census drift, invented coherent cells, erasure of
the remaining 157 laws, path deletion, A/B and variant confusion, collar
corruption, lineage/structural equality confusion, carrier/operation metric
collapse, a manufactured v4 filler, canonical-target provenance collapse,
missing-arrow deletion, invented Work2 bulk rows or execution, and occurrence
sharing inferred from equal schemas.

## 8. Independent review and release gate

The independent implementation reconstructs the selected Work2 projections
from the frozen Work2-50 Git blobs and ledger records, then constructs the
four-state v4 diamond through the pre-Work-145 public APIs.  It does not import
or execute a Work2 implementation.  During review, an initial comparison to
Works 48/49/50 was rejected because the production adapter actually selects
Works 41/46/50; the corrected clean reconstruction now matches that literal
scope.

The frozen reviewer source and its three layered seals are:

```text
review source  d444e5c929d53ad6ea9917781068ab52ac64d3b5882970d7eeb90d1e013925ef
clean           38e9618e97a0b90ae91104f43bcbe180b5d2235c6e5849046824eaba6bdaac77
public          a147e03b524ae3c5c36a0b33e61b5755f54179adb76b37238c422639d3290be5
combined        5be7fde9f99e56896f2f1eb697ee0978175b0ea359a699c38d0fdd1379a4f9fb
```

All 19 clean-review mutations and all 24 production mutations reject.  The
release experiment reports 118 passes, zero failures, and 44 total rejected
attacks, including the extra resealing attack on coefficient compatibility.
The focused Lean dependency cone compiles under Lean 4.33.0 with warnings as
errors and no proof escape.
