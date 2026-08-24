# Audit 5 — versioned minimal-generator campaign

Status: complete through Work 108.

Audit 5 continues the `theory-1.md` / `work-*.md` lineage after the completed
Audit-4 capstone.  It does not reopen or edit Audit 4.  Its purpose is to ask
one finite, versioned question prompted by the exact Work-86 obstruction:

> Among a frozen finite universe of reversible ground horizontal generators,
> what is the smallest presentation that connects certified `K0` to
> `G(empty)` while preserving semantic `Phi` and certified carriers?

The campaign must classify every candidate in that universe.  A successful
answer repairs only this witness in a new presentation version.  It is not a
proof of universal normalization or geometric kernel completeness.

## 1. Immutable predecessor boundary

The predecessor is commit `e573d89`, `Work 98`, with accepted presentation

```text
M_total/Work85/v1
```

and exact digests

```text
Work-84 semantic candidate  3d303ba9ac4120c63d3aed3f9f33902147dbda2c834a55d0c96ac872e965f481
Work-85 empty M_h            321c8f59cce8f0b7821d79a3f61868e813235aea83efc069c7d9b4bcc7d95b5d
Work-85 M_total              9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8
```

Works 84--88 and 98, `audit-4.md`, `audit-4-coverage.md`, and the five
production modules which implement the old branch are exact byte-frozen
inputs.  The current `theory-1.md` and `theorem-ledger.json` are frozen
ancestry surfaces.  Audit 5 will write its synthesis to `theory-2.md` and
`theorem-ledger-2.json`; it will not smuggle a new result into an old signed
capstone.

The endpoints remain exact:

| datum | `K0` | `G(empty)` |
|---|---:|---:|
| binary label word | `0000` | `0011` |
| macroball digest | `09b4d3e2...ada51c` | `178ae594...85632` |
| constant incidence profile | `(12,0,0)` | `(6,6,0)` |
| semantic `Phi` | `0` | `0` |

Their certified canonical carriers have the same literal carrier-snapshot
digest

```text
f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70.
```

This equality is an input to a later horizontal-lift certificate.  Work 99
does not treat it as that certificate.

## 2. Version namespace and object boundary

Every successor candidate belongs to

```text
M_total/post-audit4/tetra-zero/v2/candidate-<four hexadecimal digits>.
```

The semantic objects are the fixed oriented tetrahedral sphere with one
binary label on each of vertices `0,1,2,3`.  Only label words of Hamming
weight at most two enter the universe.  There are exactly

```text
C(4,0) + C(4,1) + C(4,2) = 11
```

such states.  The restriction is literal and finite, not an inferred global
description of all zero-valued macroballs.

## 3. Generator and presentation universe

A generator joins two admitted states whose words differ in one bit.  It is
inverse-closed and changes one `0`/`1` semantic vertex while inspecting the
entire fixed tetrahedral sphere.  Thus this campaign chooses bounded ground
generators, not a new variable-valence schema or an implicit locality oracle.

The graph has

```text
4 edges between weights 0 and 1
12 edges between weights 1 and 2
16 reversible generators in total.
```

Work 99 enumerates those edges independently by unordered state pairs and by
zero-bit toggles.  A candidate presentation is any subset of the sixteen
generators, so the exhaustive presentation universe has exactly

```text
2^16 = 65,536
```

members.  Integer-mask sorting and lexicographic combination generation must
produce the same complete stream.  Its independent commitment is

```text
d197e8539cd3502071785db4a6c9446d2a78276c7448f32ab5b9090511173639.
```

## 4. Frozen minimality and verdict order

Candidate rank is the pair

```text
(number of selected reversible generators,
 lexicographic tuple of selected generator identifiers).
```

Generator cardinality is the mathematical minimum.  Lexicographic order is
only the deterministic selector among co-minimal successes.  It cannot be
used to discard another co-minimal presentation from the reported frontier.

For every candidate presentation the campaign must record three independent
questions:

1. does every selected generator preserve exact semantic `Phi` in both
   directions;
2. does every selected generator carry a replayable certified-carrier lift;
3. does the selected undirected generator graph connect exact `K0` to exact
   `G(empty)`?

Works 100 and 101 may return a minimal success or an exact no-candidate
certificate.  Search exhaustion alone cannot stand in for the first two
proofs.

## 5. Stage manifest

The numbering continues the Audit-4 convention `experiment = Work + 15`.

| Work | gate | stage | exact responsibility |
|---:|---:|---|---|
| 99 | `exp114` | contract | baseline, version namespace, finite universe, minimality, obligations |
| 100 | `exp115` | atomic validation | independent `Phi` and certified-carrier verdicts for all 16 generators |
| 101 | `exp116` | minimal search | all 65,536 connectivity verdicts and the complete co-minimal frontier |
| 102 | `exp117` | versioned presentation | selected semantic family, lifts, `M_h`, `M_total`, and digest guard |
| 103 | `exp118` | normalization | versioned occurrence/normalization branch and the former K0 obligation |
| 104 | `exp119` | classification | versioned invariant, falsifier, and kernel-classification disposition |
| 105 | `exp120` | paths | exact path objects and applicable path bounds |
| 106 | `exp121` | coherence | double/globular coherence and FDT obligations for the new presentation |
| 107 | `exp122` | components | induced component map and status of the old noninjectivity witness |
| 108 | `exp123` | capstone | theory/ledger/coverage synthesis, reviews, and clean-cache replay |

No later Work may strengthen an earlier scope while merely copying its
digest.  Work 102 cannot select a presentation before Work 101 reports every
co-minimal success.  Work 107 cannot infer global injectivity merely because
the old two-point witness is reconnected.

## 6. Review and replay contract

Each Work must retain:

- an exact production object with a self-verifying canonical digest;
- a no-argument experiment with a fixed external check count;
- fully resealed adversarial mutations for its load-bearing fields;
- explicit scope and nonclaims in its Work log; and
- an independent review record before capstone completion.

Work 108 must replay `exp114` through `exp122` from distinct external cache
roots, compare deterministic summaries and certificate digests, verify the
frozen Audit-4 files again, then run `exp123`.  A passing predecessor replay
does not authorize editing an Audit-4 artifact.

## 7. Exact nonclaims

This campaign does not assume or claim:

- that any Work-84 semantic schema has acquired a geometric lift;
- that the 16 ground generators enumerate all possible finite local schemas;
- that a K0-to-`G(empty)` path proves `B ~ G(U(B))` for every macroball;
- that reconnecting one kernel pair makes the induced component map injective;
- that finite generation implies convergence, coherence, or FDT;
- that coherence or FDT implies component completeness;
- a result for arbitrary PL complexes, `CircuitMacroball`, or braided/ribbon
  syntax; or
- any change to an Audit-4 ledger status, review, theorem, or presentation.

## 8. Work-108 completion boundary

Work 108 closes this exact versioned campaign.  Its successor synthesis lives
in `theory-2.md` and `theorem-ledger-2.json`; neither file replaces the frozen
Audit-4 ancestry surfaces.  The capstone binds all Work-99--107 production,
experiment, and Work-log artifacts, re-verifies the fifteen-file Audit-4
baseline, reconstructs all nine canonical reports, and audits the fresh
two-lane records in `audit-5-reviews.json`.

The review records assert independent local computational evidence
projections.  They expressly do not assert an external human signature or
organizational independence.

`exp123` executes `exp114` through `exp122` sequentially, with one fresh
external cache root per gate and the deterministic environment fixed by the
capstone.  Completion requires all nine fixed summaries, all nine certificate
digests, the exact total of 679 predecessor checks, and the final capstone
gate.  This completion closes the campaign mechanics only; the three
higher-rewriting questions and the broader theory debts listed in
`theorem-ledger-2.json` remain open.
