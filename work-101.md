# Work 101 — exhaustive candidate classification and minimal-success proof

Status: complete.  Every one of the 65,536 Work-99 candidate presentations is
classified.  The exact minimum is two generators, the complete co-minimal
frontier has two presentations, and mask `0x0011` is selected for Work 102.

Artifacts:

- `apoly/minimal_generator_search.py` — dual exhaustive connectivity engines,
  reachable-component table, verdict bitset, path/cut certificates, complete
  cardinality histogram, lower bound, co-minimal frontier, and selection;
- `experiments/exp116_minimal_generator_search.py` — third independent graph
  enumerator, representative certificate replay, resealed attacks, and fresh
  nested predecessor replay; and
- this Work log.

## 1. All three candidate gates

Work 100 accepted all 16 atomic generators for exact semantic `Phi`
preservation and certified-carrier soundness.  Since every candidate
presentation is a subset of those atoms, all 65,536 presentations pass both
of those gates.  This subset argument is exact because Work 99 fixed the
complete generator registry and Work 100's accepted identifiers equal it
literally.

Connectivity is classified independently for every mask.  Production uses:

- breadth-first closure from exact state `T0/v1/0000`; and
- disjoint-set union over precisely the selected reversible edges.

The experiment adds a third implementation: repeated fixed-point propagation
on edges independently reconstructed from the eleven bit words.  All three
methods agree on every reachable-state bitset.

The total partition is

```text
candidate presentations       65,536
semantic Phi preserving       65,536
certified-carrier sound        65,536
K0/G(empty) connected          35,082
K0/G(empty) disconnected       30,454
```

The exact number of connected candidates by generator count `0` through `16`
is

```text
(0, 0, 2, 28, 185, 760, 2160, 4464, 6851,
 7810, 6508, 3912, 1720, 546, 119, 16, 1).
```

## 2. Complete certificate surface

The census retains one 11-bit reachable component for every integer mask and
one connectivity bit for every presentation.  For a connected mask, the
deterministic classifier reconstructs a canonical BFS path using generator
order.  For a disconnected mask, it reconstructs the exact source component,
proves that no selected edge crosses its cut, and lists all unselected crossing
edges.

The complete 65,536-row path-or-cut primitive stream is digest-bound.  The
main commitments are

```text
reachable table      80aa7f9398e751e7e5207f6a5040564a40a83a1bc9d0678b09bec43e744702ba
connected bitset     91bef992a6d7eded048ed026a333fb5613405072b0470bb2d5703e15c0d7a02c
classification rows  7ce403dd10d99ef1ff2aeb0e704ffafaafe45e1eff6a2bc8b6172a5b956ba2ee
census               c4eb163889f41f76ad7cab836dba305148d767001ab199e6a806055245246b7e
```

Thus the aggregate counts are not the only retained evidence: any mask can be
projected back to a replayable typed path or cut certificate.

## 3. Mathematical minimum and exhaustive frontier

The endpoint words `0000` and `0011` have Hamming distance two.  Every
admitted generator changes exactly one bit.  Therefore no zero- or
one-generator presentation can connect them.  The exhaustive census retains
all 17 such lower-rank masks as disconnected, independently confirming the
derived lower bound.

Exactly two size-two presentations succeed:

| mask | path | generators |
|---:|---|---|
| `0x0011` | `0000 -> 0001 -> 0011` | `0000--0001`, `0001--0011` |
| `0x0082` | `0000 -> 0010 -> 0011` | `0000--0010`, `0010--0011` |

There is no omitted co-minimal success.  The frozen cardinality-then-
lexicographic order selects `0x0011` only after both rows are retained.  The
frontier digest is

```text
711d71c1a7f2a127057cb62d77da714cc8081c88588f07c946fff924606d624f.
```

The selected presentation identifier is

```text
M_total/post-audit4/tetra-zero/v2/candidate-0011.
```

Work 101 selects this finite subset as data for Work 102.  It does not yet
admit the subset into a versioned computad.

## 4. Verification and attacks

`exp116` completed **56 PASS, 0 FAIL**.  It rebuilt all 65,536 reachable
components with a third algorithm, reproduced the verdict bitset and every
histogram bin, replayed exact path/cut certificates for masks `0`, `1`,
`0x0011`, `0x0082`, and `0xffff`, and reconstructed the complete minimum.

The adversarial panel resealed forged reachable rows, flipped verdict bits,
changed census totals and histograms, broke algorithm agreement, substituted
the full classification-stream digest, lowered the Hamming bound, omitted a
co-minimal success, selected the wrong lexicographic row, omitted a lower-rank
failure, and reversed the selected path.  Every mutation failed closed.

To stay within the runner's resident-memory limit, the independently
recomputed 65,536-row reference is cached once per gate process; every attack
still compares against that full immutable table.  The gate replayed `exp115`
in a fresh external cache before allocating the census; `exp115` in turn
replayed `exp114`.

The exact report digest and source commitments are

```text
report      10cb5387f80680224cf6df2e7b081dd2d9acce03c934b259d6a0d08ee8671425
production  742b010a2728f1911ec03b720a0a976db4d6536241c65d0ac0f6e1b55803f4f0
exp116      28a2200580fae4c613a9148982ef4a60f18254b3425ee9412e1e280f6a34071e
```

## 5. Exact nonclaims

Work 101 does not claim:

- minimality among all possible finite local presentations;
- that either co-minimal ground presentation extends to a variable-context
  schema;
- universal `B ~ G(U(B))` normalization;
- geometric component-map injectivity from one repaired pair;
- convergence, coherence, FDT, or uniqueness of the displayed paths;
- construction of the versioned semantic presentation, computad, or
  `M_total`; or
- any change to the frozen Audit-4 presentation or its negative verdict.

## 6. Next scope

Proceed to Work 102.  Build a new presentation object for exactly mask
`0x0011`, retain both selected Work-100 semantic and carrier certificates,
include both orientations of each reversible ground generator, combine them
with the frozen four vertical schemas under a new digest guard, and expose the
exact two-step K0-to-`G(empty)` path.  The old Work-85 objects and digests must
remain inputs, never mutable aliases.

