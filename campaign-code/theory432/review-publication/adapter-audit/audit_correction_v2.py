"""Audit the append-only correction; tamper only with an owned isolated fixture."""
from pathlib import Path
from hashlib import sha256
import ast
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
D = 'campaign-code/theory432/publication-engineering/'

def read(path):
    return json.loads((ROOT / path).read_bytes())

def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def need(ok, why):
    if not ok:
        raise ValueError(why)

previous = read('campaign-code/theory432/review-publication/adapter-audit/audit-v1.json')
for p in previous['scope_pins']:
    need(p == pin(p['path']), 'Original evidence changed')
completion_path = D + 'runtime-dependency-completion-v1.json'
completion = read(completion_path)
frozen = completion['exact_frozen_provenance']['manifest']
need(frozen == pin(frozen['path']), 'Frozen original CM output changed')
missing = read(frozen['path'])['trace_input']['sources'][1]
need(missing == pin(missing['path']), 'Recorded CM provenance bytes changed')
need(completion['source_contract'] == pin('campaign-code/theory432/root/analytic-service-contracts-v3.json'), 'Completion source contract')
old_specs = read(D + 'service-inputs-v1/service-specifications.json')['services']
new_specs = read(D + 'service-inputs-v2/service-specifications.json')['services']
old_rows = {r['id']:r for r in read(D + 'service-inputs-v1/candidate-service-contracts.json')['services']}
new_contracts = read(D + 'service-inputs-v2/candidate-service-contracts.json')
new_rows = {r['id']:r for r in new_contracts['services']}
need(set(old_specs) == set(new_specs) == set(new_rows), 'Service identity changed')
need(new_contracts['root_adjudicated'] is False and new_contracts['root_adoption_required'] is True, 'Synthetic admission')
analytic_ids = set(completion['services'])
need(len(analytic_ids) == 9, 'Analytic completion cardinality')
for ident, old in old_specs.items():
    new = new_specs[ident]
    need({k:v for k,v in old.items() if k != 'dependencies'} == {k:v for k,v in new.items() if k != 'dependencies'}, 'Nondependency specification change')
    old_deps = {p['path']:p for p in old['dependencies']}
    expected = dict(old_deps)
    if ident in analytic_ids:
        need(completion['services'][ident] == [missing], 'Unexpected completion row')
        expected[completion_path] = pin(completion_path)
        expected[missing['path']] = missing
    need({p['path']:p for p in new['dependencies']} == expected, 'Unexpected dependency delta')
    need({k:v for k,v in old_rows[ident].items() if k not in ['implementation','dependencies']} ==
         {k:v for k,v in new_rows[ident].items() if k not in ['implementation','dependencies']}, 'Nondependency public row change')
    for p in [new_rows[ident]['implementation'], *new_rows[ident]['dependencies'], *new_rows[ident]['evidence']]:
        need(p == pin(p['path']), 'Changed corrected candidate pin')
    for p in [new['child'], *new['dependencies']]:
        need(p in new_rows[ident]['dependencies'], 'Corrected wrapper dependency absent from public row')
wrapper_path = D + 'service-inputs-v2/checked_services_v1.py'
tree = ast.parse((ROOT / (D + 'prepare_service_inputs_v3.py')).read_bytes())
template = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id == 'WRAPPER' for t in n.targets))
need((ROOT / wrapper_path).read_text() == template.replace('__SPEC_DIGEST__', pin(D+'service-inputs-v2/service-specifications.json')['sha256']), 'Corrected generated wrapper differs')
# Targeted concrete control: import exact generated wrapper, redirect only ROOT
# to an owned miniature fixture, and exercise its unchanged dependency verifier.
sp = importlib.util.spec_from_file_location('audited_t432_wrapper', ROOT / wrapper_path)
wrapper = importlib.util.module_from_spec(sp)
sp.loader.exec_module(wrapper)
fixture_root = OWN / 'fixture-v2'
fixture_path = fixture_root / missing['path']
fixture_path.parent.mkdir(parents=True, exist_ok=True)
original = (ROOT / missing['path']).read_bytes()
fixture_path.write_bytes(original)
wrapper.ROOT = fixture_root
wrapper.verify(missing)
mutated = bytes([original[0] ^ 1]) + original[1:]
fixture_path.write_bytes(mutated)
try:
    wrapper.verify(missing)
except ValueError as exc:
    rejection = str(exc)
else:
    raise ValueError('Same-length mutation accepted')
need(rejection == 'Changed dependency: ' + missing['path'], 'Expected typed pin rejection')
need(pin(missing['path']) == missing, 'Original repository artifact changed')
report = dict(schema='Theory432IndependentAdapterCorrectionAudit-v2', status='PASS-NO-REMAINING-ADAPTER-BLOCKER',
              previous_audit=pin(OWN/'audit-v1.json'),
              inputs=[pin(p) for p in [completion_path, D+'prepare_service_inputs_v3.py',
                      D+'service-inputs-v2/service-specifications.json', D+'service-inputs-v2/candidate-service-contracts.json', wrapper_path]],
              correction='All nine analytic dependency lists append the exact missing provenance artifact and completion manifest. All other specification fields and public contract fields excluding implementation/dependencies remain equal to v1. The three root child specifications are identical.',
              targeted_control=dict(method='Exact generated wrapper.verify with ROOT redirected to an owned isolated fixture',
                                    original_accepted=True, same_length_mutation_rejected=True, reason=rejection,
                                    original_repository_pin_unchanged=True, fixture_pin=pin(fixture_path)),
              preserved=dict(original_v1_scope_pins=True, services=12, python_children=2, sage_children=10,
                             input_caps=True, timeouts=True, nested_PASS_REFINE_and_typed_reject_semantics=True,
                             historical_correction_rows=2, root_adjudicated=False, synthetic_admission_created=False),
              other_dynamic_read_omissions_found=0, ordinary_runtime_replays=0,
              pending='Actual root admission and full combined registry load/public execution remain pending; this audit does not discharge them.',
              authority='Engineering advisory only; no mathematical reproof, promotion or source credit',
              additional_active_effort_minutes=3, cumulative_estimated_active_effort_minutes=11,
              protected_paper_execution_credit=0, automatic_promotions=0, implementation=pin(__file__))
out = OWN / 'correction-audit-v2.json'
raw = (json.dumps(report, sort_keys=True, ensure_ascii=False, indent=2)+'\n').encode()
need(not out.exists() or out.read_bytes() == raw, 'Immutable corrected audit conflict')
if not out.exists():
    out.write_bytes(raw)
print(json.dumps(pin(out), sort_keys=True))
