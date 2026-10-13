#!/usr/bin/env python3
"""Validate current runtime revision and reject unqualified authority/schema drift."""
from pathlib import Path
import copy,importlib.util,json
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('current_serializer',HERE/'assemble_authorized_inputs_v2.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
p=m.Plan(selection_path=m.H+'selected-records-input-v3.json');runtime=p.read(m.D+'runtime-review/advisory-packet-v2.json');checks=[]
def run(name,value,reject=False):
 try:m.runtime_revision(p,value)
 except(ValueError,KeyError)as e:
  if not reject:raise
  checks.append(dict(name=name,status='PASS',result='REJECTED',detail=str(e)));return
 if reject:raise AssertionError('Unexpected acceptance '+name)
 checks.append(dict(name=name,status='PASS',result='ACCEPTED'))
run('actual-v2-frozen-alias-qualification',runtime)
for name,change in [
 ('unknown-schema',lambda j:j.update(schema='GenericRuntime')),
 ('arithmetic-changed',lambda j:j.update(arithmetic_and_runtime_outputs_unchanged=False)),
 ('wrong-predecessor',lambda j:j['previous_revision'].update(path=m.D+'runtime-review/advisory-packet-v2.json')),
 ('stale-predecessor-pin',lambda j:j['previous_revision'].update(sha256='0'*64)),
 ('authority-changed',lambda j:j.update(public_admission_performed=True)),
 ('guard-changed',lambda j:j['guards'].append('New authority')),
 ('case-count-changed',lambda j:j.update(prospective_case_count=50)),
 ('prefix-count-changed',lambda j:j.update(inherited_service_count=191)),
 ('omitted-alias',lambda j:j['immutable_alias_qualification'].pop()),
 ('wrong-snapshot',lambda j:j['immutable_alias_qualification'][0]['frozen_equivalent'].update(path='search-current.json')),
 ('wrong-executed-hash',lambda j:j['immutable_alias_qualification'][0].update(executed_sha256='0'*64)),
 ('unreviewed-revision-field',lambda j:j.update(unreviewed_new_authority=True)),
]:
 wrong=copy.deepcopy(runtime);change(wrong);run(name,wrong,True)
report=dict(schema='Theory396RuntimeRevisionSerializationControls-v1',status='PASS',automatic_promotions=0,controls=checks,control_count=len(checks),actual_input=p.pin(m.D+'runtime-review/advisory-packet-v2.json'),implementation=p.pin(m.E+'assemble_authorized_inputs_v2.py'),publication_mutations=0)
raw=m.encode(report);out=HERE/'runtime-revision-controls-v1.json'
if out.exists():assert out.read_bytes()==raw
else:out.write_bytes(raw)
print(json.dumps(dict(status='PASS',controls=len(checks),publication_mutations=0)))
