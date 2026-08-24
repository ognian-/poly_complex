# Work 98 — Audit-4 capstone, theory integration, and independent replay

Status: exact pre-review boundary complete at the promoted Work-97 frontier.
Works 79--97 are final and carry fresh standardized reviews; all final payload,
coverage, detector, theory, artifact, and replay-suite commitments are frozen.
Only the Work-98 EOF review, independent attestation, marker-98 promotion, and
post-signoff `exp113` confirmation remain mutable.

Work 98 is an integration and attestation gate. It cannot improve a child
result's status, scope, or quantifiers. The capstone now verifies in its exact
marker-97/planned-row pre-review state with `implementation_ready = true` and
`campaign_complete = false`. Campaign completion remains fail closed until the
Work-98 review block and matching signed attestation exist and the live shared
surfaces move together to marker 98 and the final capstone row.

Artifacts:

- `apoly/audit4_capstone.py` — exact campaign manifests, repository and backend
  parity, section-aware theory extraction, strict review blocks, deterministic
  replay contracts, two-state completion, and adversarial forgeries;
- `experiments/exp113_audit4_capstone.py` — the 66-check final capstone gate,
  including fresh clean-cache replay and exact certificate comparison; and
- this Work log.

The shared campaign surfaces `audit-4.md`, `audit-4-coverage.md`,
`theorem-ledger.json`, and `theory-1.md` are explicit Work-98 targets. The live
ledger and coverage surfaces intentionally remain in the exact marker-97
planned-row state until signoff; the earned fourteen-section theory synthesis
is already integrated and frozen.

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
coverage-row digest. Works 79--98 carry exact final commitments. The live
Work-98 planned payload is separately frozen for the pre-review state, and the
normalizer accepts only the planned-to-final transition registered below.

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

The initial audit found zero complete review records in the required form.
Historical prose was not retroactively treated as a signed review. Fresh exact
blocks have now been appended to Works 79--97 and all nineteen parse against
their frozen prefixes, ordered target bundles, registered attacks, replay
summaries, accepted branches, statuses, and scopes. Work 98 deliberately keeps
the sole remaining review debt until its pre-review prefix and complete replay
certificate are fixed.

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

The final detector surface freezes every nonclaim, witness, and unit digest.
Its exact aggregate digest is

```text
3a58db19418e9eb08587be492eebe5704ad432eed0d61d13c272f9c23ae2b454
```

Final central accounting consumes only that exact verified
`FiberDetectorSieve`; it is not derived from source-code substrings or Work-log
prose. The result has empty theorem/ledger promotions and prior-verdict
updates, `earlier_verdict_reopened = false`, and `gk_discharged = false`.

The focused mathematical composition audit rebuilds the `matroid-2` unit and
checks the rank-`1/2` factorization through the Work-87 profile. It cannot
attest aggregate accounting. The complete sieve is separately bound by the
101-check `exp111` replay and its certificate entry.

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
All production modules, formal files, experiments, and reviewed Work logs
through Work 97 are frozen, as is the synthesized `theory-1.md` surface. The
nineteen child review blocks and post-review Work-log hashes are exact. The
Work-98 experiment and log use marked normalization which excludes their
single mutable final-state block. The capstone module's own digest is
deliberately and visibly omitted:
storing that digest inside the same normalized target would be a circular
fixed-point contract. Its Work-98 review-bundle row therefore carries a fixed
typed omission commitment rather than a disguised source hash; the module
remains in the required artifact inventory and independent structural review.
The non-circular experiment target has normalized digest
`198854d65d1718bf173f766da54b235290f24f4070636ce471aea8a6f6ff577d`.
The Work-98 log target remains the sole post-review artifact-hash debt because
its standardized EOF block has not yet been appended.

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
The source replay completed all 36 gates in 44,200.045 seconds. Its sole
runtime-dependent success diagnostic was the pair of measured peak-memory
byte counts printed by historical `exp77`. The replay layer now requires
exactly one correctly labelled passing telemetry line and projects only those
two positive decimal measurements to fixed placeholders before hashing;
every other stdout byte, and every other gate, remains byte-exact. Two fresh
`exp77` executions with different measured peaks produced the same projected
stdout digest, while malformed or relabelled telemetry failed closed.

The resulting exact certificate digest is

```text
b9fd3fb51ad21d4134e18e246099b95fe5ef81dd6e8703a62c6e8f76b065b208
```

The retained raw source-replay transcript has SHA-256
`d31c904f6d4ee27f701e75991e4d29760ba9e3ef70e76af57aa3b5f95963aa60`.
The recorded literal is reconstructed exclusively through
`ReplaySuiteCertificate.from_result(ReplaySuiteResult(...))`, so import
revalidates all 36 exact entries and their canonical order.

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

Both payloads are now frozen. The final payload digest is
`08fc460a7bd7ec3adad8c6f636a4404201b5fb394f1fbba430c7e667e5f12a49`
and its four-field coverage digest is
`bafca473b31f6a5431b064d383e739f7ef76a5c8d0ab1e4afb4934f16086843a`.
Changing only the live marker, selected Work-98 row, normalized mutable review
state, and signed attestation does not change the structural digest.
Marker-97/final-row, marker-98/planned-row, signed-at-97, and pending-at-98
crosses are rejected.

## 10. Verification result

The final-mode `exp113` gate has exactly 66 externally counted checks. It
rebuilds the capstone, confirms repository/backend parity, consumes the exact
Work-96 detector accounting, launches the complete 36-gate suite in fresh
external caches, constructs a certificate only through the checked factory,
and compares it byte-for-byte to the recorded certificate. It also exercises:

- all 22 payloads and full four-field coverage commitments;
- object, theory, prefix, log, review-target, artifact-hash, and two-state
  completion boundaries;
- exact, stale, duplicate, and missing replay summaries;
- canonical `audit4-review-v1` parsing plus EOF, duplicate, timestamp, type,
  registry-control, prefix/bundle, transcript, suite-digest, status, and
  reviewer-identity attacks; and
- the resealed structural, payload, coverage, detector, theory, prefix, hash,
  backend, log, nonclaim, certificate, completion, and review-audit forgery
  panel.

The accepted Work-98 disposition is `computed-audit4-capstone`; its sole stable
record `audit4.capstone` is `computed`. The exact accepted scope is: the
complete Audit-4 integration attests exact parity, retained child scopes,
fresh reviews, and deterministic clean-cache replay. This is an integration
result, not a stronger child theorem.

## 11. Exact nonclaims

The capstone attests child results and cannot strengthen an open, bounded, or
conditional child. No stronger scope may be inferred by the Audit-4
integration layer. In particular, Work 98 proves none of:

- unrestricted geometric-kernel generation or connectivity;
- geometric `UAPoly` injectivity beyond the exact Work-97 refutation;
- proof-level AC convergence, coherent completion, or finite derivation type;
- a nonzero higher/Koszul comparison, an honest `FI_*` module, or
  representation stability; or
- a theorem-level recovery of a Detour analogy.

## 12. Independent review boundary

The exact pre-review state is now prepared. The remaining transition is
deliberately narrow:

1. run final-mode `exp113` at marker 97 and retain its canonical 66-check
   summary;
2. independently rederive the branch/nonclaim table and attack caches, counts,
   IDs, and attestation, then append the one Work-98 `audit4-review-v1` block;
3. record the matching reviewer, structural digest, replay-suite digest, and
   mathematical/implementation attack statements in the signed attestation;
4. atomically promote the ledger marker and capstone payload/coverage row to
   Work 98, then rerun the same 66-check gate.

No other ledger row, coverage byte, theory claim, child status, or replay
certificate entry is mutable across this boundary.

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
The corrected marker-97 pre-review `exp113` run completed **66 PASS, 0 FAIL**
and matched the exact 36-gate replay certificate.  Its 95-line transcript has
SHA-256
`5f60c91bc4c0f110bbd3b1f6a2af1aaaf2d385423ea0f102160c1abf03941b96`.
Independent review rederived all twenty branch/status/nonclaim rows and
attacked cache externality, summary counts, stable IDs, certificate equality,
telemetry normalization, and reviewer binding.  It repaired the stale F14
synthetic transition fixture before signoff.  The first marker-98 confirmation
then reached E5 and correctly failed closed: six child manifests encoded the
cumulative ledger marker, yielding fresh suite digest
`bdf83aa0987ffd3d63057a4cf9bcbd63a96c7ce719ac35e19e8091b837748f13`
instead of the reviewed marker-97 certificate.  Exact paired derivations for
`exp101`--`exp105` and `exp107` proved that only their final manifest line
changed.  Replay now admits those six frozen marker-97/marker-98 hash pairs,
projects marker 98 to the reviewed transcript, and rejects every foreign hash.
The repaired EOF review block has SHA-256
`11637388cd7e5efbdf4f7444c555106d734ebccf74056798657206a936e2596b`;
the final normalized Work-log digest is
`c85bbe3643fe4621650ffc191c8dac8e539eeb461bdedc13420767a57160f675`.
The 70-line marker-98 full replay transcript, which executed all 36 gates and
failed only at the six named pre/post manifest hashes, has SHA-256
`93e2929530f4ad9224567ec66ed93a0606441df6ba1d1ff3a05cde1aa818f392`.
All six affected gates then passed from fresh caches and their complete
transcripts projected to the recorded certificate entries.  Finally, the
current-source 95-line `exp113` harness reused that completed replay evidence,
exercised E5 through G5, and completed **66 PASS, 0 FAIL**; its transcript has
SHA-256
`2b9dffa2347f5e8eaf90ded0c882175869ccaa19dc7126d48081c2ee58ace130`.
The reviewer-bound attestation, marker-98 ledger/coverage promotion, and
campaign-complete state are exact.
<!-- WORK98_MUTABLE_END -->

<!-- audit4-review-v1
{"accepted_disposition":"computed-audit4-capstone","accepted_scope":"the complete Audit-4 integration attests exact parity, retained child scopes, fresh reviews, and deterministic clean-cache replay","accepted_statuses":[{"id":"audit4.capstone","status":"computed"}],"artifacts":[{"path":"apoly/audit4_capstone.py","sha256":"d2f8e30bf9c9bd4f9e48cd136941b8c71e8b32df708a6bc1a666026bf5f69b65"},{"path":"experiments/exp113_audit4_capstone.py","sha256":"bcff17e92118971e3a11fb85b4e19df1776cd62a358a23522d7e637d9598dab7"},{"path":"work-98.md","sha256":"b6929ece91acc08445ab29f6c874e4d2dae18d6ca4e0653faa69f2bf2a6cda07"},{"path":"audit-4.md","sha256":"b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae"},{"path":"audit-4-coverage.md","sha256":"978cc87ee0e79d29228b0b35348c436164191cbc4f3a2796da6a43f702b64c3e"},{"path":"theorem-ledger.json","sha256":"68eb26570f1613ee975cf9e0e4bca83a054f683d3fa7d28fe795b0731195512f"},{"path":"theory-1.md","sha256":"87573fa697987250ffe7065641a933a3baaee4960264a1dd927f3c77539fc612"}],"attacks":[{"control":"independently rederive the branch/nonclaim table","description":"rederived all Work 79--98 branches, stable statuses, exact scopes, and nonclaims against the live ledger and theory surface","kind":"mathematical","passed":true},{"control":"attack caches, counts, IDs, and attestation","description":"replayed all 36 gates in unique external caches and exercised summary counts, gate IDs, certificate equality, exp77 telemetry, exact marker-97/98 manifest projection, and reviewer binding","kind":"implementation","passed":true}],"bundle_sha256":"d6abde2446bda6cf71a0e4a75231a691813e01df543e9ecfd69c0471dbdfa956","findings":["all twenty branch/status/nonclaim rows matched the frozen ledger and theory scopes without promotion","historical exp77 exposed allocator-dependent peak-memory bytes in an otherwise deterministic success transcript","the synthetic F14 control still treated the intentionally prepared Work-98 target as unprepared","the first marker-98 capstone replay exposed six child manifest hashes that encoded the cumulative ledger marker"],"independent":true,"prefix_sha256":"b6929ece91acc08445ab29f6c874e4d2dae18d6ca4e0653faa69f2bf2a6cda07","repairs":["restricted replay canonicalization to exactly one correctly labelled exp77 E2 telemetry line and only its two measured byte counts","retained byte-exact stdout hashing for every unregistered gate and admitted only six frozen marker-97/98 manifest pairs","replaced F14's live-manifest control with an explicit pending-target fixture, bound it to the live 66-check count, and added named failure diagnostics","derived both lifecycle hashes from each live manifest object, projected marker 98 to reviewed marker 97, and rejected foreign hashes"],"replay":[{"checks":66,"gate":"audit4.exp113","passed":true,"stdout":"SUMMARY: 66 PASS, 0 FAIL\n","stdout_sha256":"713bdce4bd554357a88e03dcfe67faceec277fc0d30176404fd4e3c15dc4ee33"}],"replay_suite_digest":"b9fd3fb51ad21d4134e18e246099b95fe5ef81dd6e8703a62c6e8f76b065b208","reviewed_at":"2026-08-24T00:06:55Z","reviewer":"/root","schema":"audit4-review-v1","work":98}
-->
