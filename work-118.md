# Work 118 — proof-relevant choice coherence

Status: complete; authoritative and isolated-cache gates pass, the formal
module builds against a freshly rebuilt Work-117 predecessor, and independent
semantic, formal, and red-team reviews approve the repaired result.

Work 118 completes Audit 7.  It compares the Work-117 functors obtained from
different fixed tree--cotree selections without discarding their arrows at
`pi0`.

## 1. Exact theorem

Fix one literal arrow presentation, one choice family `Choice`, one witness
that every fibre is nonempty, and therefore one generated Morse target free
groupoid.  For selections `q` and `r`, define at every literal object `B`

```text
eta(q,r)_B = contract(q(B)); expand(r(B)).
```

This is generally a nontrivial two-letter free-groupoid word.  It is not
declared the identity when `q` and `r` differ.

For a literal generator `g : B -> B'`, conjugation gives

```text
eta(q,r)_B^(-1); F_q(g); eta(q,r)_B' = F_r(g).
```

Both sides reduce by adjacent formal-inverse cancellation to the roof chosen
by `r`.  The Lean proof packages the conjugated assignment as a functor and
uses `Quiver.FreeGroupoid.lift_unique` to identify it with `F_r`.  It follows
that

```text
F_q(path); eta(q,r)_target = eta(q,r)_source; F_r(path)
```

for every free-groupoid path.  `NatIso.ofComponents` therefore constructs an
actual natural isomorphism `eta(q,r) : F_q ≅ F_r`.

Extensionality and the target groupoid laws prove propositional equalities of
bundled natural isomorphisms:

```text
eta(q,q) = Iso.refl(F_q),
eta(q,r).symm = eta(r,q),
eta(q,r) ≪≫ eta(r,s) = eta(q,s).
```

These equalities are strict at the categorical 1-level, but are not
definitional `rfl`.  Since Work 117 proved the actual categorical component
map of every selected functor equal to `c`, Work 118 also proves selection
independence of that map.

## 2. Executable witness

`apoly/proof_relevant_choice_coherence.py` exposes three deterministic global
sections:

- `A` is the Work-117 minimum-root selection;
- `B` uses the maximum vertex and face roots on the canonical zero
  tetrahedron and agrees with `A` elsewhere; and
- `C` uses the minimum vertex and maximum face roots on the canonical zero
  tetrahedron and agrees with `A` elsewhere.

Thus all three sections are genuine and pairwise distinct on one explicit
object, without manufacturing irrelevant alternate matrices throughout the
finite panel.  Lean's theorem is independent of this economical witness and
quantifies over arbitrary selections.

The executable report stores:

- the ordered comparison word at each endpoint;
- section-indexed generator roofs;
- all `3 × 21 = 63` naturality squares for `(A,B)`, `(B,C)`, and `(A,C)` in
  exact inventory order;
- both raw four-edge composites and their common reduced word; and
- the zero-object identity, reversal, and nontrivial cocycle certificate.

The finite 63-row panel proves nonvacuity and exact replay only.  It is never
used as the universal naturality proof.

## 3. Review-discovered blockers and repairs

The review cycle found three release-boundary defects.

1. Exact digest guards initially occurred after memoized verification.  A
   `str` subclass carrying the same characters could therefore be rejected
   warm but accepted cold.  Every Work-118 digest and inventory commitment
   now requires the exact lowercase SHA-256 runtime type before cache access.
   Warm/cold string-subclass and unhashable-digest attacks are frozen in
   `exp133`.

2. Work 87's `object_digest` identifies the semantic endpoint but does not
   distinguish all certified vertical fibre histories.  Forward/reverse
   representatives exhibited unequal literal objects with the same semantic
   digest.  Work 118 now commits each cell to a recursive, type-tagged digest
   of the full literal object.  The regression requires the two histories to
   produce distinct tokens and cell digests.

3. The first Work-118 report pins its direct Work-117 inputs but did not
   replay Work 117's transitive source pins, and a warm report-verification
   cache could bypass live pin checks.  Report replay now checks both direct
   and transitive pins on every call, including cache hits.  A warmed-cache
   monkeypatch regression enforces that boundary.

The first isolated Lean gate also exposed a test-harness namespace-shadowing
mistake.  The repaired gate copies the established `EnvLean` dependency
overlay, removes both target artifacts, rebuilds Work 117 into the absent
predecessor slot, and then builds Work 118 against it.

## 4. Release evidence

Artifacts and commitments:

| artifact | SHA-256 |
|---|---|
| `apoly/proof_relevant_choice_coherence.py` | `6f5ef8354c79450f14c39323aaf715bb4bd798972561b9008f85c116ef768790` |
| `env-lean/EnvLean/ProofRelevantChoiceCoherence.lean` | `ec8f31a3334c8d748470f63421a5a80282add1bd65773b8811535c3f5c969758` |
| `experiments/exp133_proof_relevant_choice_coherence.py` | `df685a9c0c05b0985056040cc7d94e419f12efb329be5eed6ad27f6275429525` |

Certificate digests:

```text
identity cell  abad93af71e823ebb6bc98f9af60c6ab96754d9a09ae72b7d9397acd69286a5c
naturality    08011a4c46bcfbdeb1058435d8775dcdd4013a0134e273383d0530dc65604116
coherence     b472dee3787b9743d3d98d0485bfc8bd035c856f114673d8bce04b23b88953b6
report        7f1e343c86acf00038845b45775b3de66bacc08dc64f705377967f628b992388
```

Both authoritative and fresh Python bytecode/XDG/temporary-root executions of
`exp133` complete with `112 PASS, 0 FAIL` and reproduce the report digest.
Each execution performs the fresh two-stage Lean build.  The formal review
also compiles the focused module independently.  Printed theorem dependencies
are limited to `propext`, `Classical.choice`, and `Quot.sound`; there is no
`sorry`, custom axiom, or unsafe declaration.

## 5. Retained boundary

Work 118 does not prove equality of `F_q` and `F_r`, identity of a
distinct-choice comparison, uniqueness of natural isomorphisms, target-hom
discreteness or contractibility, or an automorphism-natural selector.  It
does not compare different choice types, nonemptiness witnesses,
presentations, or targets.

The strict pair-groupoid 1-cocycle is not a higher modification or a global
double/globular coherence theorem.  Occurrence-complete literal fillers, the
Work-115 primitive-shell three-cell, convergence, and finite derivation type
remain outside Audit 7.
