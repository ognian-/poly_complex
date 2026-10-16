#!/usr/bin/env bash
# Root-only opt-in phase runner. Creating this file runs nothing.
# Each phase stops on failure. Inspect previews and exact pins before apply phases.
# Run from repository root. Never run official checks alongside changing evidence,
# hardlink views, or other mutations. This helper does not commit, push, or close a goal.
set -euo pipefail
phase="${1:?explicit phase required}"
engineering='campaign-code/theory421/publication-engineering'
preparation='campaign-code/theory421/publication-prep'
case "$phase" in
  selection-advisory)
    python3 -B "$engineering/prepare_selected_records_advisory_v1.py" --revision 2 --runtime-review campaign-code/theory421/review-runtime/advisory-review-v1.json
    ;;
  adoption-advisory)
    selected_path="${2:?exact final root selected path required}"
    continuity_path="${3:?exact sealed continuity advisory path required}"
    effort_path="${4:?exact independent effort audit path required}"
    continuity_validation_path="${5:?exact independent continuity validation path required}"
    ns_admission_path="${6:?exact root NS addendum admission required}"
    python3 -B "$engineering/prepare_adoption_advisories_v1.py" --revision 1 --selected "$selected_path" --capture "$engineering/opening-capture-advisory-v1.json" --continuity "$continuity_path" --effort "$effort_path" --runtime-registry campaign-code/theory421/runtime/proposed-service-registry-v2.json --continuity-validation "$continuity_validation_path" --ns-admission "$ns_admission_path" --source-identity campaign-code/theory421/review-continuity/source-identity-applications-v2.json --successor-frontier campaign-code/theory421/root/successor-primary-frontier-v2.txt --mathematical-adjudication campaign-code/theory421/root/mathematical-adjudication-v2.md
    ;;
  inputs-preview|inputs-apply)
    selected_path="${2:?exact final root selected path required}"
    continuity_path="${3:?exact sealed continuity advisory path required}"
    decisions_path="${4:?exact adopted root publication decisions path required}"
    flags=()
    if [[ "$phase" == inputs-apply ]]; then flags=(--apply --root-adjudicated); fi
    python3 -B "$engineering/assemble_authorized_inputs_v6.py" all --selection "$selected_path" --continuity-inputs "$continuity_path" --decisions "$decisions_path" "${flags[@]}"
    ;;
  blind-preview)
    python3 -B "$engineering/prepare_blind_namespace_v2.py"
    ;;
  blind-apply)
    python3 -B "$engineering/prepare_blind_namespace_v2.py" --apply
    ;;
  publication-preview)
    python3 -B "$preparation/run_publication_v7.py" all
    ;;
  publication-apply)
    python3 -B "$preparation/run_publication_v7.py" all --apply
    ;;
  activation-preview)
    python3 -B "$preparation/run_publication_v7.py" activate
    ;;
  activation-apply)
    python3 -B "$preparation/run_publication_v7.py" activate --apply
    ;;
  counts-preview|counts-apply|public-preview|public-apply|documents-preview|documents-apply)
    stage="${phase%-*}"
    flags=()
    if [[ "$phase" == *-apply ]]; then flags=(--apply --root-adjudicated); fi
    python3 -B "$engineering/prepare_closure_inputs_v6.py" "$stage" "${flags[@]}"
    ;;
  official-closure)
    python3 -B "$engineering/official_commitment_check_v1.py" closure --scope campaign-code/theory421/executed-scope-v1.json
    ;;
  official-successor)
    python3 -B "$engineering/official_commitment_check_v1.py" validate --scope planning/after-theory421/scope-v1.json
    ;;
  missing|validate-preview|validate-apply|prepare-closure-preview|prepare-closure-apply|observe-clean|verify-final)
    stage="$phase"
    flags=()
    case "$phase" in
      validate-preview) stage=validate ;;
      validate-apply) stage=validate; flags=(--apply) ;;
      prepare-closure-preview) stage=prepare-closure ;;
      prepare-closure-apply) stage=prepare-closure; flags=(--apply) ;;
      observe-clean) flags=(--apply) ;;
    esac
    python3 -B "$engineering/finish_campaign_v8.py" "$stage" "${flags[@]}"
    ;;
  *)
    printf 'Unknown phase: %s\n' "$phase" >&2
    exit 2
    ;;
esac
