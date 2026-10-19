# Theory436 publication staging

This is a narrow append-only adaptation of the reviewed Theory435 publisher.
It requires the exact `theory435-search-current-v2.json` baseline, preserves
all 4,333 inherited written records and all 429 service contracts, and explicitly
checks that the repaired421 wrapper survives. The existing435 retrieval
frontends remain unchanged and receive the new configuration. The 66 MB
qualification document is read for validation and is never copied into a new
qualification file; the new root-admitted overlay is appended after435's overlay.
Inherited overlay IDs count when checking explicit replacements.

The builder supports one to ten written records and zero to three new checked
services. It emits reviewed library, atlas, written grammar, mechanism, coordinate,
work/evidence, source-context, configuration and manual deltas. No native rules or
interfaces are added: the inherited totals remain 436 and 443. All outputs remain
under `outputs-vN/` until root installation. No current alias, git operation or
ledger update is performed by this code.

## Root integration

1. Copy `admission-template-v1.json` into the root directory and fill the exact
   evidence pins, selected records/services, coordinates and independent reviews.
   The template has no authority and is rejected while `root_adjudicated` is false.
2. Select at least one record from each `t436-k3-`, `t436-octic-`, and
   `t436-curved-` group. Each record retains `parents` naming existing atlas
   commitment-question nodes, exact receiver, statement, authority, guards,
   remaining operand, next test, canonical family and real evidence pins.
   Set `semantic_executable: false`, `native_ports: 0`, `full_parent_closed: false`,
   and `automatic_promotions: 0`. Separately identify the active paper commitment;
   local mathematical progress does not close broad atlas parents.
3. Copy or select the advisory `candidate-services-v1.json` rows. They become
   root-selected contracts only after review. Set the selection document and its
   admitted rows to `root_adjudicated: true`, and add the actual runtime-review
   evidence. Preserve the wrapper/specification/child dependency pins. Written
   `callable_services` must name actual inherited or newly selected services.
4. Supply a compact `ReviewedRecordQualificationOverlay-v1`: root admission,
   current statement/guards/remaining operand/next test, evidence, and canonical
   historical-record SHA256 for each record. Its explicit `replaces_record_ids`
   must equal the intersection with all inherited qualifications, including435's
   compact overlay. New views need not duplicate historical records. Keep the
   original/actual receiver distinction and retained residuals.
5. Supply `runtime_review`, `independent_reviews`, `mathematical_adjudication`,
   `source_context`, `campaign_lanes`, and substantive `effort` pins. Coordinates
   are triples `[label, admitted_record_id, exact_named_values]`. Do not present a
   finite algebra result as the proof of its separate geometric hypotheses.

```sh
python3 -B campaign-code/theory436/publication/publish_admitted_v1.py \
  --admission campaign-code/theory436/root/publication-admission-v1.json --version 1
```

Review `publication-stage-v1.json` and each destination/expected pin. Root may
install the immutable outputs, test the actual frozen configuration through the
public frontends and repaired421 service, and only then update current aliases.
The manual template inserts actual selected-record IDs and service input paths;
test those generated commands. Publication is separate from continuity closure
and never claims user acceptance of the paper.

## Supplied-instance wrappers

`service-bindings-v1.json` names the three source-owned checker contracts.
`bind_services_v1.py` freezes their specifications and emits advisory contracts;
it does not admit them. The wrapper has a literal specification digest, verifies
every child dependency before and after a call, freezes strict JSON requests,
enforces exact required/optional fields, and runs the existing Sage launcher.
Each child must return its declared schema, integer-zero automatic promotions,
`PASS` with `accepted: true` and exit0, or `REJECT` with `accepted: false` and exit2.
The public response remains a separately callable finite check, with no native
Source port and no atlas mutation.

The frozen wrapper validation ran six accepted inputs (original and genuinely
changed for each checker) and fourteen rejected inputs, including wrong receivers,
mathematical guard failures, duplicate JSON and oversized input. See
`service-validation-v1.json`. This is implementation-author validation, not an
independent review or mathematical promotion. The next review must exercise the
actual final configuration as well as the wrapper and keep all429 inherited
contracts, including the repaired421 dependency, intact.

If independent review changes a child or contract, preserve the old validation
evidence and version the affected specification/wrapper/contract before admission.
Do not silently repair an already frozen pin or rerun into a conflicting old
validation output.
