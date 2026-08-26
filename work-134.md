# Work 134 — shielded degree-three v4 promotion

Status: complete.  First promoted successor from the typed virtual-complex
kickstart.

Date: 2026-08-26

Artifacts:

- `apoly/shielded_relabel_promotion.py` — four finite shield schemata,
  source-only occurrence matcher, literal inverse, ground coverage, fresh v4
  presentation, and historical dependency audit;
- `apoly/shielded_relabel_review.py` — standalone matcher, carrier replay,
  arbitrary-exterior fixture panel, and negative controls;
- `env-lean/EnvLean/ShieldedDegreeThreeRelabel.lean` —
  construction-generic carrier, collar, inverse, and semantic theorems;
- `experiments/exp149_shielded_relabel_promotion.py` — release, formal,
  independent-review, adversarial, presentation, and frozen-provenance gate;
- this log.

## 1. Promotion question

Work 133 found a minimum face-word survivor and two genuine collared carrier
instances, but deliberately stopped before changing a presentation.  Work 134
asks the remaining narrow question:

> Does the degree-three shield define one construction-generic, independently
> reviewed local family that is strong enough to enter a fresh presentation?

The promotion is fail-closed.  The generic theorem, the independent
implementation, the exact predecessor presentation, and the dependency audit
are separate sealed inputs.  A positive answer creates v4; it does not revise
any earlier artifact.

## 2. Exact promoted family

Select one center vertex whose complete star consists of exactly three
triangular faces.  Their opposite directed edges must form the complete
oriented link cycle

```text
a -> b -> d -> a.
```

The whole six-node interface

```text
(a, eab, b, ebd, d, eda)
```

is exposed as the collar.  The three link labels must be literal binary
labels with at most one `ONE`.  There are therefore exactly four forward
schemata:

```text
A/link-000
B/link-100
B/link-010
B/link-001
```

Each changes only the center decoration `ZERO -> ONE`; the separately typed
reverse changes `ONE -> ZERO`.  The carrier, attaching cycles, orientation,
boundary chain, full complement, and all other decorations remain literal.
The finite locality record is `(34, 6)`, and four forward plus four reverse
directions give eight directed schema cells.

The matcher reads only the source star, source labels, and source incidence.
It does not accept a requested target and does not evaluate `Phi`.  This
prevents target-shaped or semantic-oracle matching from masquerading as a
local geometric rule.

## 3. Construction-generic proof

The Lean model separates an arbitrary carrier skeleton from its decoration.
For arbitrary vertex and face types, arbitrary attaching data, arbitrary
selected center, and an arbitrary replacement value, relabelling preserves
the entire attaching map definitionally.  It also proves literal forward
inverse replay and preservation of the complete triangular collar.

For an arbitrary commutative semiring, write the incident contribution as

\[
L(x;a,b,c)=xab+xbc+xca.
\]

If

\[
ab=bc=ca=0,
\]

then

\[
L(0;a,b,c)=L(1;a,b,c).
\]

The theorem includes an arbitrary exterior summand, so every unchanged face
is transported without inspecting or constraining its value.  The four
literal link words are proved as corollaries.  The formal scope is broader
than integer coefficients but remains tied to an already certified
decorated-complex constructor; it is not a theorem about arbitrary malformed
cell data.

## 4. Independent executable review

The review module does not import the production Work-134 module.  It
independently reconstructs the directed link, complete star, full collar,
complement, relabelling, canonical carrier, and inverse.

Its 12 positive cases use bipyramid exteriors of sizes

```text
3, 4, 5, 6, 8, 11
```

for both link weights zero and one.  Ordinary and sparse identifier regimes
both occur, and every exterior retains at least one unrelated nonbinary
decoration.  Every case preserves `Phi`, carrier, oriented tetrahedra,
boundary chain, and complement; changes exactly one decoration; and inverts
literally.

Seven independent controls reject:

1. two link ones;
2. a nonbinary link label;
3. a wrong directional center label;
4. a degree-five impersonation;
5. an incomplete collar transcript;
6. an orientation-reversed collar transcript;
7. a truncated complement transcript.

The production gate adds resealed theorem, review, predecessor, promotion,
and dependency-transfer attacks.  All twelve promotion attacks must fire
before release.

## 5. Ground coverage and the Work-133 witness

All 16 frozen Work-99 binary tetrahedral `0->1` generators instantiate the
promoted matcher and reach their literal stored targets.  The four variants
occur exactly four times each.  Thus the Work-133 column types are not merely
abstract schema names:

\[
A=(-3,3,0),\qquad B=(-1,-1,2).
\]

The selected minimum ground path remains exactly

```text
0000 -> 0001 -> 0011,
```

so `K0` reaches exact `G(empty)` in two promoted cells.  This does not erase
the distinction between the old presentations: the path exists in v4, not
retroactively in v1, v2, v3, or v3.1.

## 6. Fresh versioned presentation

The live predecessor is the Work-110 wallet presentation

```text
M_total/post-audit5/defect-wallet-pilot/v3.1
```

rather than the earlier bare v3 presentation.  The promoted successor is

```text
M_total/post-audit8/shielded-degree3-relabel/v4
```

with presentation digest

```text
e381cbab18e81da818d02f8ef4b93009e76c7a80636f0306c53b92dfcf9bcb08
```

It retains the exact v3 presentation, the exact v3.1 predecessor digest, and
all six v3.1 wallet schema digests before adjoining the four shield schemata.
No prior presentation payload is mutated.

## 7. Frozen historical provenance boundary

The declared provenance surface contains 30 byte-pinned work documents:

```text
Works 84--89, 94, 97, and 102--123.
```

Each row keeps its original presentation scope: Work-85/v1,
post-Audit-4/v2, collared-zero v3, or defect-wallet v3.1.  Historical
experiment paths remain navigable provenance, but their frozen results are
trusted rather than recursively re-executed.  The changed-cone gate checks
the 30 document hashes and directly verifies the v3 and v3.1 predecessor
presentations.  It records no changed historical verdict and no automatic
theorem transport.

An initial gate draft treated all 30 experiments as live prerequisites.  The
resulting nested capstones repeatedly replayed unchanged work and added no
discovery-relevant evidence.  That policy was stopped and removed.  The final
rule is:

```text
frozen provenance + direct changed-cone evidence; no automatic transfer
```

This trusts our frozen lineage while keeping the one boundary that matters:
a theorem from an old presentation is not silently asserted for v4.

In particular, v4 still has three explicit obligations:

1. v4-wide normalization and geometric-kernel classification;
2. v4 coherence, localization, and relation-cell transport;
3. v4 finite derivation type or global confluence.

The new two-cell `K0` path is therefore positive evidence for the promoted
move family, not a proof of any of those presentation-sensitive statements.

## 8. Frozen consequence and nonclaims

The Work-133 algebra-to-carrier loop has now completed one full promotion
cycle:

\[
\text{face-word screen}
\longrightarrow
\text{collared instances}
\longrightarrow
\text{generic theorem}
\longrightarrow
\text{independent review}
\longrightarrow
\text{fresh presentation}.
\]

This is substantive support for the typed-complex methodology: predictive
algebra can guide a geometric discovery without being identified with the
carrier proof.  It does not supply geometric-kernel completeness, inherited
normalization or coherence, a finite complete EML rewrite theory, or a
primary-carrier-to-Work2 realization arrow.  Those remain discoveries to be
earned in their own typed scopes.

## 9. Release commitments

The frozen semantic commitments are

```text
independent review:
  5e3fb6c215e04a34e3af0852fa1d4e8e910c36e41097952d1e8cad9092a96700
v4 presentation:
  e381cbab18e81da818d02f8ef4b93009e76c7a80636f0306c53b92dfcf9bcb08
Work-134 report:
  703262f84d543dd6d549ec6a314ff43ed3169113f9fc17044c5746fcbf42404e
```

The source commitments are

```text
apoly/shielded_relabel_promotion.py
  a9df1b5c3288ea85efc2d86644dd7fbf6543710d83bc684e309709c9df1589d8
apoly/shielded_relabel_review.py
  864cacc8ea3079072b8a6aa05e09afc32865dc6330bdfdf0756ed6db57e5a453
env-lean/EnvLean/ShieldedDegreeThreeRelabel.lean
  8e4140ab40c63560642bad2de6f7ac057ed3aee41ca87f829dc4884e275172e4
experiments/exp149_shielded_relabel_promotion.py
  b182d489b6f546f8c0b52e6b02055db3124e8d7ea335d6813405e3fe9a48eae1
```

Experiment 149 reports `54 passed, 0 failed (12 attacks)`.  Its direct changed
cone includes the production promotion, the independent implementation, all
16 Work-99 ground instances, the exact two-cell `K0` path, the v4 successor,
and an isolated warning-as-error Lean rebuild.
