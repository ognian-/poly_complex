"""Read-only bounded adapter audit; all writes remain in this review directory."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import ast
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
D = 'campaign-code/theory432/'
S = D + 'publication-engineering/service-inputs-v1/'

def read(path):
    return json.loads((ROOT / path).read_bytes())

def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def normalize(p):
    path = Path(p['path'])
    return dict(path=str(path.relative_to(ROOT)) if path.is_absolute() else str(path),
                bytes=p['bytes'], sha256=p['sha256'])

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

root = read(D + 'root/candidate-contracts-v1.json')
analytic = read(D + 'root/analytic-service-contracts-v3.json')
contracts = read(S + 'candidate-service-contracts.json')
specs = read(S + 'service-specifications.json')['services']
rows = {r['id']: r for r in contracts['services']}
runtime = read(D + 'review-publication/candidate-v1-review.json')
require(len(rows) == len(specs) == 12, 'Twelve distinct services required')
require(set(rows) == set(specs) == {r['id'] for r in root['contracts'] + analytic['contracts']}, 'Identity mismatch')
require(Counter(r['environment'] for r in specs.values()) == {'python': 2, 'sage': 10}, 'Child environments')
for source in root['contracts']:
    spec = specs[source['id']]
    for source_key, spec_key in [('implementation','child'), ('environment','environment'),
                                 ('max_input_bytes','max_input_bytes'), ('output_schema','child_output_schema'),
                                 ('allowed_success_statuses','allowed_success_statuses'), ('arguments','arguments')]:
        require(source[source_key] == spec[spec_key], source['id'] + ': ' + source_key)
    require(spec['request_guards'] == {'receiver': source['receiver']}, 'Root receiver guard')
for source in analytic['contracts']:
    spec = specs[source['id']]
    require(spec['child'] == normalize(source['code']), 'Analytic code identity')
    require(spec['child_output_schema'] == read(source['positive_output']['path'])['schema'], 'Analytic output schema')
    require(spec['max_input_bytes'] == 32768 and spec['environment'] == 'sage', 'Analytic caps/environment')
for ident, spec in specs.items():
    row = rows[ident]
    require(1 <= spec['timeout_seconds'] <= 280 and row['timeout_seconds'] == spec['timeout_seconds'] + 20 <= 300, 'Timeout allowance')
    require(row['max_input_bytes'] == spec['max_input_bytes'], 'Cap mismatch')
    require(row['root_adjudicated'] is False and row['automatic_promotions'] == 0 and row['native_composable'] is False, 'Candidate authority')
    require(row['environment'] == 'python', 'Public wrapper environment')
    for p in [row['implementation'], row['positive'], row['changed'], *row['dependencies'], *row['evidence']]:
        require(normalize(p) == pin(p['path']), 'Changed candidate pin: ' + p['path'])
    require({p['path'] for p in [spec['child'], *spec['dependencies']]} <= {p['path'] for p in row['dependencies']}, 'Wrapper dependencies missing from public row')
tree = ast.parse((ROOT / (D + 'publication-engineering/prepare_service_inputs_v2.py')).read_text())
template = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t,ast.Name) and t.id == 'WRAPPER' for t in n.targets))
require((ROOT / (S + 'checked_services_v1.py')).read_text() == template.replace('__SPEC_DIGEST__', pin(S + 'service-specifications.json')['sha256']), 'Generated wrapper differs')
require('<=10000000' in template and "allowed_success_statuses" in template and "child_output=value" in template, 'Wrapper boundary')
require(runtime['candidate_contracts'] == pin(S + 'candidate-service-contracts.json'), 'Runtime review exact candidate identity')
require(runtime['status'] == 'PASS' and runtime['case_count'] == 31 and runtime['strict_json_case_count'] == 3, 'Prior runtime receipt')
require(runtime['synthetic_admission_created'] is False and runtime['full_registry_loaded'] is False, 'Actual admission boundary')
previous = read('campaign-code/theory431/root/checked-service-receiver-qualifications-v2.json')
historical = read(D + 'publication-engineering/historical-service-qualification-template-v1.json')
require(historical['qualifications'] == previous['qualifications'] and len(historical['qualifications']) == 2, 'Historical corrections changed')
missing = 'campaign-code/theory431/root/dgr-flex-universal-output-v1.json'
cm = specs['t432-cm-checked-v1']
require(missing not in {p['path'] for p in cm['dependencies']}, 'V1 finding no longer reproducible')
old = ROOT / 'campaign-code/theory431/analytic/cm_trace_v1.py'
require("pin('" + missing + "')" in old.read_text(), 'Missing pin consumer not found')
report = dict(
    schema='Theory432IndependentStaticAdapterAudit-v1',
    status='BLOCKER-DEPENDENCY-CLOSURE',
    authority='Independent bounded engineering advisory; no mathematical promotion or source credit',
    scope_pins=[pin(p) for p in [D+'root/candidate-contracts-v1.json', D+'root/analytic-service-contracts-v3.json',
                D+'publication-engineering/prepare_service_inputs_v2.py', S+'candidate-service-contracts.json',
                S+'service-specifications.json', S+'checked_services_v1.py', D+'review-publication/candidate-v1-review.json',
                'campaign-code/theory431/analytic/cm_trace_v1.py', D+'analytic/cm_divisor_v1.py',
                D+'analytic/runtime-inputs-v1.json', D+'analytic/service_common_v1.py',
                D+'publication-engineering/historical-service-qualification-template-v1.json']],
    checked=dict(services=12, child_environments=dict(Counter(r['environment'] for r in specs.values())),
                 pham_cap=1048576, pipeline_cap=1100000, wrapper_cap=10000000,
                 maximum_child_seconds=max(r['timeout_seconds'] for r in specs.values()),
                 maximum_outer_seconds=max(r['timeout_seconds'] for r in rows.values()),
                 exact_historical_correction_rows=2, all_declared_candidate_pins_match=True,
                 generated_wrapper_matches_template=True, previous_cases=31, previous_strict_json_cases=3),
    blocker=dict(service='t432-cm-checked-v1', missing_dependency=pin(missing),
                 producer='campaign-code/theory431/analytic/cm_trace_v1.py:40',
                 consumer='campaign-code/theory432/analytic/cm_divisor_v1.py:12',
                 affected_field='child_output.trace_input.sources[1]',
                 explanation='The dynamically imported old.evaluate emits the current bytes/hash of this repository artifact. It is absent from the runtime manifest and generated CM wrapper dependencies. A persistent change to this artifact can therefore change the nested provenance output while every declared before/after check still passes. This is a provenance closure defect, not a demonstrated numerical or mathematical error.',
                 repair='Append an exact additional repository dependency in the normalized CM service; retain the frozen original manifest and v1 evidence.'),
    other_dependency_findings='No other undeclared repository path found in manually traced active children, imported CM trace, extracted quantum head/curl, Pham pipeline children, and emitted source pins. Three external mirror files are intentionally omitted from wrapper dependencies and validated by the pinned analytic service_common runtime manifest before/after.',
    nested_status_review='PASS and REFINE remain under child_output; pipeline REFINE is accepted by its exact status list. Typed child refusals become guard-rejected with return code2. Existing31+3 runtime cases were read, not replayed.',
    limitations=['Static bounded path audit is not a general proof of arbitrary dynamic dependency closure.',
                 'Sage/Python system libraries and interpreters are environment dependencies, not repository pins.',
                 'Before/after hashing is not an atomic snapshot or A-B-A mutation guarantee.',
                 'Actual root admission and full combined registry load remain pending.'],
    targeted_runtime_controls=0, ordinary_runtime_replays=0, synthetic_admission_created=False,
    estimated_active_effort_minutes=8, protected_paper_execution_credit=0,
    automatic_promotions=0, implementation=pin(__file__))
output = OWN / 'audit-v1.json'
raw = (json.dumps(report, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
require(not output.exists() or output.read_bytes() == raw, 'Immutable audit output conflict')
if not output.exists():
    output.write_bytes(raw)
print(json.dumps(pin(output), sort_keys=True))
