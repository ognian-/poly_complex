# Work 126 — proof-relevant selected-panel derivation compiler

Work 126 turns the exact Work-125 implication panel into replayable
equational paths.  Its strongest result is a bounded syntactic/semantic
classification: for the eight selected laws, a contextual,
substitution-aware path using only the source law exists exactly for the 19
entries of the Work-125 general implication matrix.  This is an exact theorem
about the frozen panel, not a claim of global equational completeness.

The immutable campaign root remains the full Work-123 commit

```text
94f3f619047176746d0155f31ec6dce429e13dbd
```

Work 125 is the direct predecessor commit
`39780f95877c8fc0d53c07d99a10d3cd1e46834e`.  Historical Audit 4,
Work 85/97, and Audit 8 bytes and statuses remain unchanged.

## 1. Replayed contextual calculus

The executable and formal surfaces retain free one-operation terms,
simultaneous substitutions, left/right occurrence addresses, the one-hole
context determined by an address, directed source-law instances, and
endpoint-indexed paths.  A primitive step is accepted only when replay
reconstructs its instantiated redex, contextual source, contextual target,
and direction.  A path is accepted only when all adjacent endpoints agree.

This is an adapter to the proof-relevant ideas of Works 92 and 120.  It is
not Work 92's two-operation `E^top` presentation, Work 120's quotient, a
semantic operation in a magma, or Work 123's chain-linearized boundary.
Rewrite paths carry `rewrite:1`; declared comparison cells carry
`rewrite:2`.

## 2. Eleven nonreflexive derivations

Every nonreflexive true entry of the Work-125 matrix has a literal path using
only the premise law in either direction:

| implication | primitive path |
|---|---|
| `E3 -> E3722` | apply E3 at the root with `x := x*y` |
| `E4 -> E3` | apply E4 at the root with `y := x` |
| `E4 -> E3722` | apply E4 at the root with `x,y := x*y` |
| `E4 -> E4512` | erase `y*z` at address right, then adjoin `z` at the root |
| `E5 -> E3` | apply E5 at the root with `y := x` |
| `E5 -> E3722` | apply E5 at the root with `x,y := x*y` |
| `E5 -> E4512` | erase `x`, erase `y`, then adjoin `x*y` on the left |
| `E46 -> E40` | root instance `x*x -> y*y` |
| `E46 -> E43` | root instance `x*y -> y*x` |
| `E46 -> E3722` | root instance `x*y -> (x*y)*(x*y)` |
| `E46 -> E4512` | root instance `x*(y*z) -> (x*y)*z` |

The eight diagonal entries use one forward root instance of their own law.
Together these 19 positive certificates cover the exact selected general
matrix.  The canonical paths contain 22 primitive source-law occurrences.
Adding the E4 long path and the two four-step E46 Peiffer siblings gives 22
ordinary named paths and 33 retained primitive occurrences in total.

## 3. Parallel paths remain proof-relevant

For `E4 -> E4512`, let

```text
L = x*(y*z),  M = x*y,  R = (x*y)*z.
```

The short path is `L -> M -> R`.  A distinct long path is
`L -> x -> M -> R`.  Their step sequences and intermediate terms differ;
endpoint equality does not identify them.

For `E46 -> E4512`, retain two Peiffer siblings.  Both first go

```text
L -> H = (x*y)*(y*z),
```

then commute the sibling rewrites `x*y -> y*x` and `y*z -> z*y` in opposite
orders, reaching `K = (y*x)*(z*y)`, and finally use `K -> R`.  No interchange
or comparison filler is inferred.

## 4. Exactly one declared comparison cell

The frequently used short E4 associativity derivation is also registered as
one named macro.  Exactly one declared definition-expansion cell compares
the macro invocation with its literal two-step expansion.  The cell verifier
binds its declaration identifier and both path boundaries.  No cell is
created for the E4 short/long pair, either E46 Peiffer order, or any two paths
that merely share endpoints.

## 5. Exact selected-panel classification

Path evaluation is sound in every magma satisfying the source law.  Hence a
source-law-only path implies the corresponding unrestricted semantic edge.
For each of the 45 false ordered pairs, the Work-125 separating finite model
satisfies the source and refutes the target at a retained valuation.  Such a
path would contradict soundness.  Therefore, on the literal eight-law panel,

```text
source-law-only derivability
iff Work-125 general implication
iff Work-125 all-finite implication.
```

The first equivalence is proof-relevant and panel-specific.  It does not
assert Birkhoff completeness for arbitrary signatures or laws, and it does
not turn finite-only semantic evidence into a rewrite generator.

## 6. Bounded tower effects are obstructions, not rules

The three selection-induced Work-125 edge types have ordinary two-element
countermodels:

| candidate | source model | target failure |
|---|---|---|
| `E43 -> E3722` | XOR table `(0,1,1,0)` | `(x,y)=(0,1)` gives `1 != 0` |
| `E43 -> E4512` | NOR table `(1,0,0,0)` | `(x,y,z)=(0,0,1)` gives `1 != 0` |
| `E4512 -> E3722` | XOR table `(0,1,1,0)` | `(x,y)=(0,1)` gives `1 != 0` |

Thus none can compile from its premise law alone.  Their exact scope remains
`bounded-nondegenerate-tower-1-2-3` with verdict `bounded-tower-only`.
Distinct surjective boundaries select a smaller model class; they do not
supply an unrecorded equational premise.

## 7. Release and review freeze

The executable release has three independently sealed children:

```text
derivation catalogue
  373050f79b8c6ffd92efba15bdc03952e2d17e69bfa1bf114ee6d76bb4f15293
coherence inventory
  243f38c6bad1cc392c31c534442b49a4306b22f103fac0c527da79b5d651cb7a
bounded obstruction certificate
  1ce990e309b5b1a0721d63e6052694e800758f99c9dee21654a318879af57c83
aggregate report
  43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d
```

The exact source commitments are:

```text
apoly/proof_relevant_derivations.py
  9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75
env-lean/EnvLean/ProofRelevantDerivations.lean
  c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4
experiments/exp141_proof_relevant_derivations.py
  601b145e6e2c77c77d27be859a201b08d125f1ba0386a440815d8ba45502235b
```

The Lean module rebuilds after initially absent Work-124, Work-125, and
Work-126 targets.  Its 15 audited declarations use `propext` on the twelve
structural/path/cell results and exactly
`{propext, Classical.choice, Quot.sound}` on the selected classification and
two finite-profile obstruction results.  It proves path soundness, the exact
64-way classification, E4 short/long inequality, distinct E46 address traces,
and the one-constructor declared-cell inventory without a proof escape.

Independent review first strengthened the scope from eleven serialized paths
to the exact selected-panel derivability theorem.  It also required literal
path inequality witnesses rather than prose and required the bounded tower
effects to remain countermodel-backed nonderivability results.  Release-gate
mutation findings and replay totals are frozen after final review below.

Experiment 141 passes both ordinary and fresh-environment replay with
`139 PASS, 0 FAIL`, including 69 adversarial checks.  Its attacks cover
substitution ordering and simultaneity, focus/context/address reconstruction,
path seams and trace collapse, classification transpose and type aliases,
countermodel witnesses, parallel-family exhaustivity, macro/cell promotion,
bounded-scope controls, nested digest resealing, source pins, cache poisoning,
I/O, and initially absent warnings-as-errors formal builds.  Independent
semantic, formal, and release review found no remaining production blocker.

## 8. Gate A verdict and retained nonclaims

Gate A retains the contextual compiler, the exact selected-panel
derivability classification, and the declared-cell discipline as reusable
mechanisms.  It also retains the bounded tower observations as a sharp
model-selection obstruction.  No nonlinear boundary is identified with a
cellular boundary, and no filler is manufactured from a cycle or shared
endpoints.

Work 126 claims no global ETP proof graph, general equational-completeness
implementation, uniqueness of derivations, equality of parallel paths,
interchange cell, finite-semantic rewrite rule, tower-only derivation,
geometric realization, chain reconstruction, EML compiler, rank-skip repair,
`Phi` theorem, Work-97 reconnection, or historical audit status change.
