# Work 98 — Audit-4 capstone, theory integration, and independent replay

Status: hardened structural draft complete at the promoted Work-95 frontier;
Works 96--97 promotion, fresh standardized reviews, remaining final hashes,
the full replay certificate, and Work-98 signoff remain pending.  The current
fourteen-section theory synthesis is frozen exactly.

Work 98 is an integration and attestation gate. It cannot improve a child
result's status, scope, or quantifiers. The current capstone verifies as an
exact structural draft, with `implementation_ready = false` and
`campaign_complete = false`. Every unavailable final value is represented by
a typed phase debt rather than by prose, an inferred success, or a provisional
digest.

Artifacts:

- `apoly/audit4_capstone.py` — exact campaign manifests, repository and backend
  parity, section-aware theory extraction, strict review blocks, deterministic
  replay contracts, two-state completion, and adversarial forgeries;
- `experiments/exp113_audit4_capstone.py` — the lightweight structural draft
  gate and the final clean-cache entry point after all debts are frozen; and
- this Work log.

The shared campaign surfaces `audit-4.md`, `audit-4-coverage.md`,
`theorem-ledger.json`, and `theory-1.md` are named explicitly. This draft does
not edit them.

## 1. Exact campaign inventory

The capstone imports the reviewed Work-79 contract at the exact digest

```text
cd9035c9ecf69e76ae0217d12692201d9b8b4008991ea548e1dbf1c6f36dbc4f
```

and separately binds the Work-79 owner and 100-unit research manifests. The
structural cardinalities are:

```text
Works and stage rows                         20  (79--98)
stage artifacts                             81
shared plan/coverage/ledger/theory files      4
total unique artifact paths                 85
new stable identifiers                      22
guarded inherited updates                    5
total stable-ID action rows                 27
source adapters                              6
evidence / verdict / nonclaim / review rows 20 each
creative register rows / owner unit IDs     10 / 15
detector outcome rows                       15
theory integration rows                     14
historical prefixes                          2
historical replay gates                     17
Audit-4 child replay gates                  19  (exp94--exp112)
backend/version contracts                    6
completion-state contracts                   2
```

Every stage satisfies `Work w -> exp(w+15)`. The 100-unit allocation remains
exactly `65/20/15`. Every Work-96 owner occurs once in the ten-row creative
register and once in the fifteen-row outcome manifest.

## 2. Exact payloads, coverage, logs, and review targets

The 22 Audit-4 ledger additions are no longer represented only by stable ID,
status, and evidence paths. Each row has a canonical JSON payload commitment,
an ordered artifact list, all four human-coverage fields, and an independent
coverage-row digest. Works 79--95 currently carry final payloads. Works
96--98 carry explicit final-payload debts; the live Work-98 planned payload is
separately frozen for the pre-review state.

Every Work has a tuple of evidence, verdict, nonclaim, and review fragments.
Nonclaims themselves are exact tuples with canonical digests. A one-sentence
summary can no longer stand in for a child's full retained boundary.

Review targets preserve each stage's declared artifact order. Shared surfaces
are then appended in the order of the global artifact manifest. In particular,
the Work-79 target ends with

```text
audit-4.md, audit-4-coverage.md, theorem-ledger.json.
```

Selection uses literal membership in `ArtifactRecord.required_by_works`; there
is no nonexistent per-artifact `work` field and no incidental global-order
filter.

The ledger and Audit-4 coverage surface have one typed two-state
normalization.  It first proves that the live files contain either the exact
marker-97/planned Work-98 payload, artifact row, and coverage row or the exact
marker-98/final versions.  It then projects only `updated_after_work`, that one
ledger payload/artifact row, and that one coverage row to fixed sentinels.
Every other byte remains in the hash.  Crossed states, a third payload, a
second capstone row, and unrelated edits are rejected or change the digest.
This is what lets the Work-79 and Work-98 shared targets survive the signed
completion transition without exempting the rest of either surface.

## 3. Fresh `audit4-review-v1` blocks are mandatory

An audit of the existing Work logs found zero complete review records in the
required form. Historical prose is not retroactively treated as a signed
review, and no reviewer identity is invented. Every Work 79--98 therefore has
an explicit fresh-review debt.

The accepted format is exactly one delimited `audit4-review-v1` JSON block in
each finalized Work log. It binds:

- one exact UTC review instant, a nonanonymous reviewer, and an explicit
  independence assertion;
- the SHA-256 of all bytes before the block heading (with the one declared
  mutable Work-98 state block normalized only for Work 98);
- the ordered artifact paths and raw, explicitly normalized, or typed-omission
  commitments, according to the artifact contract, plus their canonical bundle
  digest;
- the exact registered attack class and control, a nonempty description, and
  a pass result for every mandatory control in registry order;
- nonempty findings and repairs;
- the exact replay gate and external check count, the canonical one-line
  stdout summary projection, and its recomputed SHA-256 digest;
- for Work 98 only, the exact recorded full-suite digest; and
- the accepted verdict branch, ordered stable-ID statuses, and exact scope.

The registry states independently whether each control is mathematical or
implementation-facing; no arbitrary label can substitute for a registered
class/control pair. The parser rejects malformed rows rather than filtering
them away, requires literal integer Work and check values, validates that the
UTC instant is real, and binds the review block to end of file. Missing,
duplicate, trailing, malformed, anonymous, wrong-Work, bad-prefix, bad-bundle,
empty, missing-control, failed/stale replay, wrong output digest, and
branch/status/scope-mismatched blocks all fail closed.

Review attestations are deliberately outside the structural digest. Their
requirements and target commitments are inside it. Thus a legitimate review
can be appended without changing the object being reviewed, while readiness
still requires the exact repository blocks.

## 4. Exact object and theorem boundaries

The capstone retains at least one typed object for every Work. Its more easily
collapsed boundaries are expanded explicitly.

- Work 91 keeps the six distinct premises of the flat-versus-succinct PIT
  implication: succinct encoding, evaluator commutation, sound circuit moves,
  sound geometric lifts, target-kernel completeness, and polynomially
  verifiable path certificates.
- Work 94 keeps three `OPEN` properties for each presentation: double
  coherence, globular coherence, and finite derivation type. Failure of a
  sufficient criterion proves neither noncoherence nor non-FDT.
- Work 95 keeps `P_AC` counts `248/248/72/1`, `G_total` counts `6/6/3/0`,
  identity `F0/F1`, selector `F2`, candidate rank/nullity pairs `60/12` and
  `2/1`, attached pairs `1/0` and `0/0`, split cokernels `ZZ^71` and `ZZ^3`,
  and the eight zero columns as exact degenerate diagonal self-branchings:
  each has equal nonempty left/right raw words, while the eight typed shell
  IDs and relation digests remain distinct. Its generic
  `FI_*^str` laws do not upgrade Work 73 or prove stability.
- Work 97 retains the exact set-level branch: the induced map
  `pi0(M_total) -> im(Phi)` is well defined and surjective onto its image but
  noninjective on `K0/G(empty)`. It is not an all-locality or coherence result.

The inherited `rewrite.unrestricted-evaluation-connectivity` record remains
`open`. Work 88 remains `negative_for_M_total`, explicitly not
`negative_for_all_finite_locality`.

## 5. Complete Work-96 detector accounting

All fifteen detector outcomes freeze their exact disposition and the separate
first-map, success, and early-kill results. Their disposition histogram is

```text
proved map / computed map / finite evidence / conditional bridge /
exact obstruction / rejected type mismatch
       2  /      5       /       1         /          1         /
       3          /             3.
```

Exactly seven units construct typed diagnostic maps:

```text
assoc-1, assoc-2, share-1, fi-1, mono-1, kz-1, matroid-2.
```

The sole successful central detector is `matroid-2`. The final aggregate must
state literal empty theorem/ledger promotions and prior-verdict updates,
`earlier_verdict_reopened = false`, and no discharge of `(GK)`.

The draft freezes attack commitments but deliberately leaves every final
nonclaim, witness, and unit digest pending. Final central accounting may consume
only an exact verified `FiberDetectorSieve` and its aggregate digest. It is not
derived from source-code substrings or Work-log prose.

The optional focused mathematical composition audit rebuilds only the
`matroid-2` unit and checks the rank-`1/2` factorization through the Work-87
profile. It cannot attest aggregate accounting. The full sieve belongs to the
final `exp111` replay, and final-mode Work 98 refuses before a heavy build while
the digest debts remain.

## 6. Theory is checked section by section

The fourteen theory contracts name exact numbered Markdown headings for
Sections 5.3, 9, 11--14, 15.4.1, 19--20, and 22--26. Extraction begins at one
exact heading and ends at the next heading of equal or higher level. Required
and forbidden fragments are tested only inside that section.

Global prohibitions are separate whole-document contracts. A coincidental
substring in another section cannot satisfy a local claim, and a legitimate
use elsewhere cannot accidentally trigger a section-local ban.

The fourteen exact section-local fragment families now bind the earned theory
synthesis, and the complete file has its own raw SHA-256 commitment.  Pending
child promotion cannot strengthen those sentences; a later change would need
a new file hash and a new section-local audit.

## 7. Historical, artifact, and backend trust

The Audit-3 70-row and Detour-1 81-row prefixes retain three canonical JSON
digests—record payload, artifact mapping, and ordered artifact items—and a
fourth digest over the full human row `(id,status,disposition,summary)` read
from each prefix's own `coverage_path`.

The artifact-hash manifest covers all 85 stage and shared artifacts.
Production modules, formal files, and experiments through Work 95 are frozen,
as is the synthesized `theory-1.md` surface.
Work-log hashes remain debts because the fresh review blocks must still be
appended. Works 96--97 and all
remaining Work-98 final targets remain debts. The Work-98 experiment and log
use marked normalization which excludes their single mutable final-state
block. The capstone module's own digest is deliberately and visibly omitted:
storing that digest inside the same normalized target would be a circular
fixed-point contract. Its Work-98 review-bundle row therefore carries a fixed
typed omission commitment rather than a disguised source hash; the module
remains in the required artifact inventory and independent structural review.
The non-circular experiment/log targets retain normalized hashes.

The repository audit also checks exact versions of:

```text
Python 3.11.15
SymPy 1.14.0
SageMath 10.7 (2025-08-09)
Singular 4.4.1
Lean 4.33.0, commit d8b18978322de05a8f3dba51ef03cf5461676c17
Regina 7.4.
```

A missing tool or version drift fails closed.

## 8. Deterministic replay and canonical certificate

The historical minimum is

```text
exp54, exp62, exp76, exp77, exp78, exp82, exp83--exp93.
```

The Audit-4 child surface is exactly `exp94`--`exp112`. Every finalized gate
has one anchored, gate-specific summary regular expression with one named
external count capture. A gate records `observed_checks`, requires exactly one
matching line, and rejects missing, duplicate, or stale summaries even when the
process exits zero.

Each child receives a unique external cache root and the deterministic
environment

```text
PYTHONPYCACHEPREFIX=<external>
TMPDIR=<external>
XDG_CACHE_HOME=<external>
PYTHONHASHSEED=0
PYTHONDONTWRITEBYTECODE=1.
```

The interpreter directory remains first on `PATH`. The suite performs an
all-finalized preflight before the first child runs.

Successful gate results are hashed individually and then committed as exact
certificate entries containing gate ID, path, expected and observed count,
stdout digest, stderr digest, and result digest. A complete
`ReplaySuiteCertificate` has no public literal constructor: it is produced by
`from_result` only after a fully passed `ReplaySuiteResult` is compared with
the exact canonical gate order, paths, and counts. Draft debt has the separate
`PendingReplaySuiteCertificate` type and contains no result entries. The
repository-recorded final literal uses the complete factory, so importing it
revalidates the whole result.
Implementation readiness requires the certificate. Campaign completion also
requires the independent attestation and Work-98 review block to name the same
suite digest. Nonempty reviewer text cannot substitute for it.
The random temporary-cache pathname is excluded from a gate-result digest;
externality and pairwise uniqueness are checked separately, so identical
replays can produce the same certificate.

Readiness is deliberately split across the review boundary. Pre-review
implementation readiness requires exact Work-79--97 review attestations and
also freezes the normalized Work-98 pre-review prefix and the exact
`ReviewRequirement.target_digest`. It permits precisely the absent Work-98 EOF
block, its block digest, and its post-review log hash; a target debt is not a
prepared review state. `WorkLogContract` distinguishes that prepared state
from both the earlier unfrozen state and the completed state, rejecting a
premature block digest and crossed block/debt combinations.

Appending the block may add only reviewer/date/attack text, the standardized
block digest, and the normalized post-review log hash. Those mutable Work-98
fields are projected to fixed sentinels in the canonical structural digest,
while the frozen prefix and review target remain structural. Consequently the
pre-review and post-review structural digests are identical. Readiness remains
true after the append; campaign completion additionally requires all twenty
committed review blocks, the final Work-98 log hash, and the signed independent
attestation. The signed attestation's reviewer identity must equal the reviewer
stored in the parsed Work-98 EOF block; matching structural and replay digests
cannot authorize a different recorded reviewer.

## 9. Exact pre-review and signed states

The capstone freezes two mutually exclusive repository states in the same
structural digest.

```text
pending review:
  updated_after_work = 97
  audit4.capstone = literal planned Work-98 payload/artifacts/coverage
  independent review = PENDING

signed final:
  updated_after_work = 98
  audit4.capstone = literal final Work-98 payload/artifacts/coverage
  independent review = SIGNED_OFF
```

The final payload is currently a typed debt. Before independent review it must
be frozen alongside the already frozen planned payload. Once both commitments
are structural, changing only the live marker, selected Work-98 row, replay
certificate, and signed review state does not change the structural digest.
Marker-97/final-row, marker-98/planned-row, signed-at-97, and pending-at-98
crosses are rejected.

## 10. Focused draft verification

The current draft-mode `exp113` run is phase-light. It performs no child replay
and no Work-96 detector build. Its frozen final-mode branch instead runs the
complete suite and compares a freshly constructed certificate to the recorded
literal. That final branch accepts the exact implementation-ready state needed
to produce the Work-98 review transcript and, on rerun, the exact signed state;
all other mixtures fail. Draft mode checks:

- all canonical manifests and current repository/backend parity;
- all 22 payloads and full four-field coverage commitments;
- object, theory, prefix, log, review-target, artifact-hash, and completion
  boundaries;
- the fifteen-row outcome histogram and central-accounting debt;
- exact, stale, duplicate, and missing replay summaries;
- a valid canonical-transcript `audit4-review-v1` fixture plus EOF, duplicate,
  impossible-time, float/Boolean-Work, malformed-row, registry-control,
  prefix/bundle, gate/count/transcript/digest, suite-digest, and status attacks;
  recorded-versus-EOF reviewer-identity mismatch;
  and
- 22 resealed structural, payload, coverage, detector, theory, prefix, hash,
  backend, log, nonclaim, review-target, certificate, completion, and review-
  audit forgeries.

The focused result is:

```text
66 PASS, 0 FAIL.
```

This is a structural draft result, not the final Audit-4 replay certificate.

## 11. Remaining finalization sequence

Finish Work 98 in this order.

1. Complete and independently review Works 96--97; freeze their payloads,
   coverage rows, artifacts, check counts, source dispositions, detector
   digests, and exact verdicts.
2. Conduct fresh reviews of every Work 79--97 and append exactly one valid
   `audit4-review-v1` block to each log. Recompute the affected Work-log and
   review-target hashes; do not reuse an old narrative as an attestation.
3. Revalidate the already frozen fourteen-section theory synthesis against the
   promoted child rows; any changed earned branch requires a new file hash and
   section-local commitment rather than an untracked prose edit.
4. Freeze the literal final Work-98 payload, artifact list, human coverage row,
   normalized experiment/log targets, the explicit source self-hash omission,
   and final external check count.
5. Enter the exact marker-97/planned-row state and confirm the structural digest.
6. Replay the complete historical and `exp94`--`exp112` suite in fresh external
   caches. Record the canonical `ReplaySuiteResult` through the certificate
   factory; never hand-assemble a complete certificate.
7. Obtain the independent Work-98 mathematical and implementation attacks;
   append the exact Work-98 review block and record an attestation naming both
   the structural and replay-suite digests.
8. Atomically enter marker 98 with the literal final Work-98 row and artifacts,
   then rerun `exp113`. Promote only `audit4.capstone`.

No current Work-96--98 final payload, standardized Work-79--97 review surface,
Work-98 hash, replay certificate, or signature is claimed by this draft.

## Recommended next scope

After the independently attested Audit-4 capstone, return to the negative-
branch continuation by first **versioning the move presentation**. Reopen and
freshly review Works 84--88 for that new version before propagating anything
to later stages. Inside a declared finite candidate universe, classify the
smallest additional horizontal generator—or weakest explicit relaxation of
the Work-79 locality convention—which reconnects `K0` and `G(empty)` while
preserving semantic `Phi` and certified-carrier soundness. Prove minimality,
then recompute Work 89's path compiler, Work 94's coherence obligations, and
Work 97's component map. The `matroid-2` shadow may reject candidates, but it
must not replace the full Work-87 profile or seed another broad detour.

<!-- WORK98_MUTABLE_BEGIN -->
The canonical replay-suite certificate, final Work-98 review block digest,
reviewer identity, structural digest, mathematical attack, implementation
attack, and signed attestation are pending.
<!-- WORK98_MUTABLE_END -->
