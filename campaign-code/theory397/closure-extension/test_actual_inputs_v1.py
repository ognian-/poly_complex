"""Read-only identity/serialization checks on actual pinned mathematical inputs.

Hypothetical closing views are explicitly labeled: this script neither admits
mathematics nor asserts that Theory397 has already reached actual clean closure.
"""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import gzip,importlib.util,json,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];sys.path.insert(0,str(HERE))
def load(name,file):
 s=importlib.util.spec_from_file_location(name,HERE/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
serializer=load('actual_input_serializer','assemble_authorized_inputs_v2.py');transition=load('actual_input_transition','transition_exact_closure_v1.py')
p=serializer.Plan(selection_path='campaign-code/theory397/root/selected-records-input-v2.json')
d=p.read(p.decisions_path);d['new_whole_binding_closures']=d['new_exact_local_discharges']=2;d['binding_completion_admission']=p.pin('campaign-code/theory397/root/exact-binding-completion-admission-v1.json')
opening=p.read('campaign-code/theory397/execution-scope-v1.json')
admission=serializer.validate_admission(d,p.pin(p.selected_path),opening['operative_binding_view'],p.read,p.check)
old=p.prior('local_debt_lifecycle');life=deepcopy(old);life['completed_bindings']+=deepcopy(admission['completed_bindings'])
serializer.validate_lifecycle(old['completed_bindings'],life['completed_bindings'],admission)
closed={(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}
view=p.read(opening['operative_binding_view']['path']);view['operative_pairs']=[r for r in view['operative_pairs']if tuple(r)not in closed];view['completed_local_pairs']=sorted(view['completed_local_pairs']+[list(r)for r in closed])
path='campaign-code/theory397/continuity-review/complete-binding-supplement-v1.json.gz'
coverage=p.read(path)
for row in coverage['rows']:
 if(row['commitment_id'],row['facet_id'])in closed:row['facet_closed']=True
active=sum(len(r['all_context_indices'])for r in coverage['rows']if(r['commitment_id'],r['facet_id'])not in closed)
scope=dict(opening,actual_theory397_successor_freeze=dict(new_whole_binding_closures=len(closed),operative_facets=len({f for c,f in view['operative_pairs']}),operative_bindings=len(view['operative_pairs']),completed_local_bindings=len(life['completed_bindings']),active_context_occurrences=active,full_context_occurrences=coverage['historical_contexts']))
projection=transition.operative_coverage(scope,view,coverage,life)
assert len(coverage['rows'])==2290 and len(projection['rows'])==2288 and projection['facets']==555 and len(life['completed_bindings'])==96
assert projection['historical_contexts']==5307 and projection['active_contexts']==5211 and projection['completed_input_contexts']==96
assert life['completed_bindings'][:94]==old['completed_bindings']
assert len({r['commitment_id']for r in projection['rows']})==63
assert all(r['literal_question_and_guard_input']==next(x for x in coverage['rows']if(x['commitment_id'],x['facet_id'])==(r['commitment_id'],r['facet_id']))['literal_question_and_guard_input']for r in projection['rows'])
encoded=(json.dumps(projection,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode();assert len(encoded)<100_000_000
# Exercise the actual preflight IO reader on the compressed literal and readonly mirror evidence.
sys.path.insert(0,str(ROOT/'campaign-code/theory397/publication-prep'))
preflight=load('actual_input_preflight','preflight_v5.py')
second=serializer.validate_admission(d,p.pin(p.selected_path),opening['operative_binding_view'],preflight.read_document,preflight.check_refs)
assert second==admission
# Do not alter old documentary notes. Explicit count/admission overlays only exercise the serializer.
p.outputs[p.decisions_path]=serializer.encode(d)
serializer.prepare_inputs(p)
contract=p.read('campaign-code/theory397/root/publication-contract-v1.json')
assert contract['record_count']==74 and contract['new_whole_binding_closures']==contract['new_exact_local_discharges']==2
current_map='campaign-code/theory397/continuity-review/current-role-map-v3.json'
roles=p.read(current_map)['current_roles']
for key in ('complete_binding_supplement','local_debt_lifecycle','residual_decisions'):p.check(roles[key])
actual_coverage=p.read(roles['complete_binding_supplement']['path']);actual_life=p.read(roles['local_debt_lifecycle']['path'])
serializer.validate_lifecycle(old['completed_bindings'],actual_life['completed_bindings'],admission)
serializer.validate_residuals(p.read(roles['residual_decisions']['path']),{tuple(x)for x in p.read(opening['operative_binding_view']['path'])['operative_pairs']},closed)
actual_projection=transition.operative_coverage(scope,view,actual_coverage,actual_life)
assert len(actual_projection['rows'])==2288 and actual_projection['active_contexts']==5211
actual_projection_bytes=len((json.dumps(actual_projection,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode())
assert actual_projection_bytes<100_000_000
receipt=dict(schema='Theory397ExactClosureActualInputControls-v1',status='PASS',automatic_promotions=0,authoritative_writes_performed=False,repository_inputs_changed=False,actual_closure_claimed=False,interpretation='Pinned actual mathematical admission validated; hypothetical closing projection built around original full coverage solely to test exact identities and serialization. Final continuity packet is separately required.',admission=p.pin('campaign-code/theory397/root/exact-binding-completion-admission-v1.json'),independent_review=admission['independent_review'],original_coverage=p.pin(path),selected_records=p.pin(p.selected_path),counts=dict(opening_investigations=2290,opening_facets=556,successor_bindings=2288,successor_facets=555,old_completed_inputs=94,completed_inputs=96,historical_contexts=5307,opening_active_contexts=5213,successor_active_contexts=5211,parents=63,current_scoped_records=74),projection_compact_bytes=len(encoded),actual_current_role_map=p.pin(current_map),actual_v3_coverage=roles['complete_binding_supplement'],actual_v3_projection_compact_bytes=actual_projection_bytes,actual_v3_lifecycle_and_residuals_checked=True,actual_source_and_proof_pins_checked=True,actual_gzip_preflight_reader_checked=True,output_plan_files=len(p.outputs)-1)
(HERE/'actual-input-controls-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(dict(status='PASS',counts=receipt['counts'],projection_compact_bytes=len(encoded))))
