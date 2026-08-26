# Work 135 — literal witnessed operation-fold substrate

Status: complete. First work of the contextualized `x`-fiber witnessed-fold
campaign.

Date: 2026-08-26

Artifacts:

- `operation-fold-geometry.md` — the governing discovery charter, landed at
  commit `bb8121e`;
- `apoly/operation_fold.py` — generic typed histories, occurrence unfolds,
  witnessed quotients, display snapshots, fingerprints, and scoped exactness;
- `apoly/operation_fold_work135.py` — frozen Work-44/126/132 imports and the
  selected ETP and scalar/tree/DAG/copy adapters;
- `apoly/operation_fold_review.py` — a standard-library clean-room
  reconstruction using different records and quotient code;
- `experiments/exp150_operation_fold.py` — release, adapter, independent,
  open-ontology, and mutation gate;
- this log.

## 1. What is now literal

Work 135 turns the charter's preliminary record into executable data. A
source history retains:

- a qualified carrier and presentation;
- a typed open interface;
- occurrence identities namespaced by source history;
- ordered typed ports, operation and wiring roles, guards, branch and
  orientation data, and rank annotations;
- arbitrary finite incidence rather than a simple-graph surrogate;
- one or more versioned normalized encodings and evidence references.

The unfold is the literal coproduct of source occurrences and incidences. It
keeps identity, support, and multiset fingerprints separate. The quotient map
is total, functional, and surjective. Its classes partition the unfold, every
class is homogeneous for its full stored key, and every nontrivial class has
one explicit admitted merge decision. Candidate keys only form search
buckets; equal candidates never merge anything automatically.

Quotient incidence is recomputed as the exact image of source incidence.
Parallel preimages may share one quotient-incidence record, but their source
members remain explicit. Interfaces remain namespaced and are not silently
folded. Induced self-incidence is legal; invented incidence is not.

The core uses open, qualified, versioned tags. It does not contain an enum of
ETP, EML, polynomial, Work2, or carrier operation kinds. An experiment-only
novel carrier with a genuine induced self-loop passes the same validator.
Thus this evidence cut freezes the obligations of a fold, not a final
operation ontology.

## 2. Keys, displays, and exactness

Stored and candidate key specifications and assignments are distinct sealed
objects. The Work-135 stored key retains:

```text
carrier, presentation, operation, role, ordered ports,
local state, guards, branch, orientation, ranks.
```

The candidate key retains only the component, operation, and semantic
coordinate. The ETP fixture deliberately has one large `E4` candidate
collision while retaining four quotient classes. This is the positive
control that bucketing is not folding.

The first display policy is deliberately conservative:

```text
source-lifted-only/v1.
```

Every display record carries its source lift. Support and multiset use
different domain-separated fingerprints. The clean-room review duplicates a
source display and confirms that support stays fixed while the multiset
changes.

Exactness is a ten-coordinate vector, not a boolean:

```text
incidence-derived
type-safe
pairwise-phantom-free
joint-patch-phantom-free
display-image-valid
display-support-exact
display-multiset-exact
semantic-support-exact
source-lineage-exact
proof-history-exact
```

Every coordinate has its own disposition, scope, policy/normalizer, evidence,
and missing obligations. Work 135 certifies the structural and enumerated
source-image coordinates. Pairwise and joint phantom freedom remain explicitly
unclaimed. No implication between exactness coordinates is registered.

## 3. Frozen evidence imports

The changed cone byte-pins ten direct sources from Work 44, Work 126, and Work
132. It trusts their completed results and does not recursively execute their
experiments.

The Work-44 import retains the exact control:

```text
383 bounded AC objects
50 objects in F_x
111 internal occurrence-typed edges
24 exits
83 native cells = 77 overlap joins + 6 disjoint squares
pi1 = 1
H0 = Z, H1 = 0, H2 = Z^21.
```

It also retains the three legacy fixture digests as provenance. The mutable
`EvaluationFiber`, polynomial grammar, bounded BFS join choice, SymPy/Sage
analysis, and automatic branching-cell builder remain in the Work-44 adapter
layer. In particular, the BFS join policy is not made a generic cell axiom.
The literal Work-44 occurrence fold is deferred to Work 136.

The Work-126 import retains its sealed report identity and the exact
eight-law-panel counts: 19 positive and 45 negative entries, 22 named paths,
33 primitive step occurrences, parallel-family lengths `(2,3)` and `(1,4,4)`,
one declared comparison cell, and no endpoint cell factory.

The Work-132 import retains its safe-real value/domain/directional-JVP cospan,
the 27-gate EML and seven-gate direct-five views, and the exact `9/5/1`
tree-node/DAG-node/copy count. It retains the explicit absence of an
EML-to-direct-five target-language or representation arrow.

## 4. Work-126 proof-path fold

The selected ETP family is the two known `E4` associativity derivations:

```text
short length 2
long  length 3.
```

Their five primitive occurrences remain distinct in the unfold. The only
admitted identification is the byte-identical final `E4` forward step shared
by the two histories. Therefore the quotient has:

```text
2 source histories
5 unfold occurrences
4 fold classes
7 source incidences
7 quotient incidences
2 source-lifted displays.
```

The short and long proof histories remain separate displays and separate
normalized encodings. Their common endpoints create zero new comparison
cells. The existing Work-126 macro-definition cell is retained in the frozen
import but is not involved in this selected fold.

## 5. Work-132 tree/DAG/copy fold

The source is the shared square of the subterm

```text
log(x) + y,  x > 0.
```

The literal tree has nine deterministic occurrence positions. Four admitted
pairs identify the repeated `x`, `log(x)`, `y`, and `log(x)+y` occurrences;
the root multiplication stays singleton. The quotient therefore has five
classes and retains its complete incidence image:

```text
1 source history
9 unfold occurrences
5 fold classes
13 source incidences
10 quotient incidences
1 source-lifted display.
```

A separately typed explicit-copy DAG has the five identity-distinct semantic
nodes plus one structural copy occurrence and nine incidences. It is not the
same carrier as the tree quotient. The tree quotient retains four separate
input-interface seams and therefore has ten incidences; the explicit-copy DAG
has consolidated inputs and one copy node and therefore has nine.

This distinction was found by the independent reconstruction. An initial
neutral manifest accidentally copied the DAG edge count `9` into the tree
quotient row. The clean-room projection recomputed `10`; inspection showed
the four separately namespaced tree input edges, and the production gate was
changed to derive both counts from their actual carriers. No released digest
contains the mistaken count.

The named source tree for `exp(log(x)+y)` is also materialized. The 27-gate EML
and seven-gate direct-five carriers remain frozen lazy views for Work 143,
rather than guessed incidence graphs. Their exact value/domain/JVP arrows
continue to form a cospan through the source.

## 6. Independent review and attacks

The clean-room reviewer imports no Work-135 production module. It uses only
standard-library dataclasses, literal pinned fixture facts, a separate
partition audit, and direct projected-incidence set construction. Its neutral
projections agree exactly with production for both fixtures.

It checks totality, surjectivity, stored-key homogeneity, exact incidence
image, support and multiset fingerprints, policy versioning, candidate
collisions, and the structural copy role. Twelve focused controls reject:

1. an invented quotient incidence;
2. a dropped projected incidence;
3. an unmapped unfold occurrence;
4. a duplicated class member;
5. a stored-key-incompatible merge;
6. automatic merging of one candidate bucket;
7. a cross-component merge;
8. an ordered-port reversal hidden under an equal opcode;
9. substitution of a support digest for a multiset digest;
10. silent display-policy version drift;
11. loss of the source-history occurrence namespace;
12. confusion of semantic operations with structural copying.

The production gate separately attacks invented and dropped incidence,
partial and nonsurjective quotients, port-sort drift, missing merge witnesses,
unlifted displays, fingerprint substitution, evidence-free exactness
promotion, frozen-source drift, an invented ETP-to-EML arrow, and a copy-role
mutation.

Experiment 150 closes with:

```text
45 PASS, 0 FAIL, 12 attacks rejected.
```

No Lean theorem was added. Work 135 promotes a structural data contract and
two finite adapters, not a new generic mathematical theorem. Its central
claims instead receive a clean-room executable implementation.

## 7. Earned promotion

The following structural statement is promoted:

> A finite typed open operation family can be unfolded occurrence-for-
> occurrence and quotiented by explicitly witnessed, full-stored-key-safe
> classes so that the quotient map is total and surjective, every quotient
> incidence is exactly source-derived, source multiplicity remains visible,
> and display and exactness policies remain separately versioned.

This is an implementation theorem about the admitted finite data contract. It
does not claim that the present keys are maximal or that the present witness
language is complete.

Work 135 also earns two adapter facts:

- the selected Work-126 parallel E4 paths admit a one-step-sharing fold while
  retaining distinct proof histories and no inferred filler;
- the Work-132 shared tree admits the literal `9 -> 5` occurrence fold while
  structural copy and semantic multiplication remain different objects.

## 8. Retained nonclaims and next gate

The release retains:

- no ETP-to-EML semantic, syntax, representation, or carrier arrow;
- no EML-to-direct-five target arrow;
- no Work-44 occurrence fold yet;
- no joint-display or self-witnessing theorem;
- no partition-forest identification;
- no geometric realization, metric, curvature, or Hodge claim;
- no historical evidence or presentation status change.

The next coherent scope is Work 136: add literal patch lifts and the
witness-labelled lineage nerve, construct equal-pairwise/different-joint
fixtures, and adapt Work 44's occurrences far enough to distinguish lineage
phantoms from semantic phantoms. Work 135 has deliberately left those axes
`not-claimed`, so Work 136 must earn them rather than inherit them.
