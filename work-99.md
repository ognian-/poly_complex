# Work 99 — post-Audit-4 version contract and finite candidate universe

Status: complete at the contract boundary.  No candidate has yet been
accepted as semantically or geometrically sound.

Work 99 opens the versioned successor to the completed Audit-4 campaign.  It
freezes the exact old presentation and obstruction endpoints, defines an
independently enumerable finite universe of new ground horizontal generators,
fixes the presentation-minimality order, and assigns every proof debt through
the Work-108 capstone.

Artifacts:

- `apoly/post_audit4_contracts.py` — frozen Audit-4 baseline, binary tetra
  states, reversible generators, candidate presentations, dual enumerators,
  stage manifest, digests, and nonclaims;
- `audit-5.md` — complete successor campaign contract;
- `audit-5-coverage.md` — live versioned coverage surface;
- `experiments/exp114_post_audit4_contracts.py` — 70-check fail-closed gate;
  and
- this Work log.

## 1. Frozen predecessor and distinct successor

The exact predecessor is commit `e573d89` and presentation
`M_total/Work85/v1`.  Work 99 byte-checks the Work-84--88 and Work-98 logs,
the Audit-4 plan and coverage, and all five production modules defining the
old semantic/lift/normalization/falsifier/classification chain.  It also
checks the frozen prefixes of `theory-1.md` and `theorem-ledger.json`.

The successor namespace is

```text
M_total/post-audit4/tetra-zero/v2/candidate-<mask>.
```

It cannot be mistaken for the accepted Audit-4 presentation.  Later theory
and ledger integration is assigned to new `theory-2.md` and
`theorem-ledger-2.json` surfaces, so the signed Audit-4 capstone remains
replayable.

## 2. Exact endpoint reconstruction

The Work-86 endpoint pair is reconstructed rather than copied from prose.
`K0` has label word `0000`; `G(empty)` has label word `0011`.  Their
macroball digests are distinct, their old incidence profiles remain
`(12,0,0)` and `(6,6,0)`, and both certified canonical carriers verify.

Crucially, the two carrier snapshots are literally equal, with digest

```text
f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70.
```

This makes label-only horizontal bridges plausible.  Work 99 does not turn
that observation into an accepted lift; Work 100 owns the certificate.

## 3. Finite universe

The fixed oriented tetrahedron has 11 admitted binary states: every word of
Hamming weight at most two.  A candidate ground generator is one reversible
Hamming edge between admitted states.  It changes one semantic vertex,
changes three face incidences, and inspects the entire fixed four-vertex,
four-face sphere.

Two independent constructions agree exactly:

- enumerate unordered pairs of the 11 states and retain Hamming distance one;
- at every weight-zero or weight-one state, toggle each zero bit upward.

Both give 16 reversible generators.  Every subset is a candidate
presentation, producing exactly 65,536 masks.  Integer-mask sorting and
lexicographic combinations generate the same complete stream, whose digest
is

```text
d197e8539cd3502071785db4a6c9446d2a78276c7448f32ab5b9090511173639.
```

## 4. Minimality and proof obligations

Presentation rank is generator cardinality followed by the lexicographic
tuple of generator identifiers.  Cardinality determines mathematical
minimality.  Lexicographic order selects a deterministic representative only
after every co-minimal success is retained.

Work 99 freezes four unresolved obligations:

1. Work 100 independently decides exact `Phi` preservation for all 16
   generators.
2. Work 100 independently decides certified-carrier soundness for all 16.
3. Work 101 decides K0-to-`G(empty)` connectivity for all 65,536 candidate
   presentations.
4. Work 101 proves the complete minimum rank and all co-minimal successes
   before choosing one canonical candidate.

The remaining Works build versioned analogues of the presentation/lift,
normalization, invariant/falsifier/classification, paths, coherence/FDT, and
component-map layers, followed by a clean-cache capstone.

## 5. Verification

`exp114` completed **70 PASS, 0 FAIL**.  Besides direct constructor and digest
checks, it streamed both full 65,536-row enumerators, checked the exact
binomial size histogram, and attacked the baseline, states, generators,
power-set cardinality, endpoints, order, obligations, dependency graph,
version namespace, and lineage surfaces with fully resealed mutations.

Exact commitments are:

```text
baseline       9734fa88100570df645cac14b1fe33969a5599178d8cfcc2a25c02617ef26317
universe       3af1dd8f79ee4b1e94cf65d958f4947cb81858414ced4c7d7b779d1e876f19ca
contract       a8c6eccdb7b48d21bacd48568c4c89941b84687b048f7a8760c34909448c40a3
production     4782cd92a45b97b81b57412a8e0d217f717546397d00762f54c9f2906e4478f4
exp114         1d5ef05b07cf75b6e68155143c5c03332579d18c0e63d547c2ce44edf2883ba6
```

The two file hashes above name the pre-documentation production and final
70-check gate; the mathematical object digests are independent of source
layout.

## 6. Exact nonclaims

Work 99 does not claim:

- that any of the 16 generators preserves `Phi` or has a certified lift;
- that any candidate presentation reconnects the endpoints;
- that these ground generators enumerate all finite local schemas or Work-85
  locality relaxations;
- that a successful candidate would prove universal normalization or kernel
  completeness;
- injectivity of the geometric component map;
- double or globular coherence, FDT, convergence, or path uniqueness; or
- any mutation or promotion of an Audit-4 artifact, theorem, or status.

## 7. Next scope

Proceed to Work 100.  Construct independent per-generator semantic-defect
certificates and certified-carrier identity-lift certificates for all 16
rows.  The validator must recompute endpoints from bit words, must not infer
soundness merely from the Work-99 state restriction, and must report a total
accepted/rejected partition before Work 101 uses any edge.

