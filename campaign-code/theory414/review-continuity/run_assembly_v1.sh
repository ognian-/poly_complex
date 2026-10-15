#!/bin/bash
set -euo pipefail
python -B campaign-code/theory414/review-continuity/assemble_v1.py \
 --selected campaign-code/theory414/root/selected-records-input-v2.json \
 --math campaign-code/theory414/root/mathematical-adjudication-v1.md \
 --review campaign-code/theory414/review-integral/advisory-packet-v1.json \
 --review campaign-code/theory414/review-analytic-history/advisory-packet-v1.json \
 --review campaign-code/theory414/review-geometry-marking/advisory-packet-v1.json \
 --review campaign-code/theory414/review-runtime/advisory-review-v1.json \
 --review campaign-code/theory414/review-publication/geometry-supplement-review-v1.json \
 --runtime-packet campaign-code/theory414/runtime/advisory-packet-v1.json \
 --precedence campaign-code/theory414/root/current-producer-precedence-v1.json \
 --historical campaign-code/theory413/root/reviewed-record-receiver-qualifications-v1.json \
 --notes campaign-code/theory414/root/successor-probe-notes-v1.md \
 --context-roles campaign-code/theory414/root/current-context-role-map-v1.json \
 --closure-review campaign-code/theory414/review-publication/local-binding-review-v1.json \
 --binding-admission campaign-code/theory414/root/binding-completion-admission-v1.json \
 --blind-handoff campaign-code/theory414/root/blind-question-handoff-v1.json \
 --blind-qualification campaign-code/theory414/root/blind-trigger-identity-qualification-v1.json \
 --geometry-supplement campaign-code/theory414/review-continuity/geometry-missing-literal-passes-v1.json \
 --extra-questions campaign-code/theory414/root/cross-lineage/new-discoveries-v1.json "$@"
