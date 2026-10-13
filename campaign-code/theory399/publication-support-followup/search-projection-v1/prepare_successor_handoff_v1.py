"""Prepare future adapter source and exact change tests; never opens a campaign."""
from pathlib import Path
from hashlib import sha256
import ast,importlib.util,json,sys
sys.dont_write_bytecode=True
from successor_search_adapter_v1 import adapt_generated_source,adapt_transition,adapt_opening_renderer
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent;OUT=D/'successor-previews';OUT.mkdir(exist_ok=True)
BASE='campaign-code/theory399-402/engineering/'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,s):
 p=OUT/name;raw=s.encode();assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw);return pin(p)
src=R/(BASE+'transition_v2.py');opening=R/(BASE+'prepare_opening_v2.py')
t=adapt_transition(src.read_text());o=adapt_opening_renderer(opening.read_text())
outputs=[write('transition_v3.py',t),write('prepare_opening_v3.py',o)]
spec=importlib.util.spec_from_file_location('pinned_transition_for_source_test',src);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
# engine() renders Python in memory. Neither capture(), preview(), stage() nor CLI is invoked.
sources=module.engine(400);checks=[]
for path,raw in sources.items():
 role=path.split('campaign-code/theory400/',1)[1];new=adapt_generated_source(raw.decode(),role,400);ast.parse(new)
 if role=='publication-prep/publish_scoped_math_v11.py':
  assert "lib=copy.deepcopy(read('atlas-deltas/theory399/reviewed-frontier-manifest-v1.json'))"not in new
  assert "previous_frontier=previous_search['reviewed_frontier']['manifest']"in new
  assert "type(r.get('native_ports'))is int and r['native_ports']==0"in new
 elif role=='publication-engineering/assemble_authorized_inputs_v1.py':
  assert "oldref=p.previous_contract['reviewed_record_qualifications']"not in new
  assert "oldref=previous_search['reviewed_frontier']['current_receiver_qualifications']"in new
  assert "type(r.get('native_ports'))is int and r['native_ports']==0"in new
 else:assert new==raw.decode()
 checks.append(dict(path=path,changed=new!=raw.decode(),python_syntax_valid=True))
fn=next(x for x in ast.parse(t).body if isinstance(x,ast.FunctionDef)and x.name=='predecessor_verifier')
assert 'version=8 if n==400 else 7'in ast.get_source_segment(t,fn)
assert "('current_scope_qualification','current_search_deployment_repair')if key in old"in t
for hostile in ["r.get('native_ports',0)==False","lib=copy.deepcopy(read('wrong.json'))"]:
 raw=next(b.decode()for p,b in sources.items()if p.endswith('publish_scoped_math_v11.py'))
 broken=raw.replace("r.get('native_ports',0)==0",hostile)if hostile.startswith('r.')else raw.replace("lib=copy.deepcopy(read('atlas-deltas/theory399/reviewed-frontier-manifest-v1.json'))",hostile)
 try:adapt_generated_source(broken,'publication-prep/publish_scoped_math_v11.py',400)
 except ValueError:pass
 else:raise AssertionError('Drifted future template accepted')
report=dict(schema='Theory399SuccessorSearchRepairHandoff-v1',status='SOURCE-ADAPTATION-PREPARED-NOT-INSTALLED',automatic_promotions=0,implementation=pin(Path(__file__)),adapter=pin(D/'successor_search_adapter_v1.py'),source_transition=pin(src),source_opening=pin(opening),prepared=outputs,generated_engine_python_checks=checks,changed_engine_roles=2,drifted_template_guards_rejected=2,predecessor399_verifier='Exact validated finish_campaign_v8.py pin; later400/401 still require their actual v7 unless separately reviewed.',capture_storage='Additive captures-v3 and staging-v3; no existing capture rewritten.',future_selection_requirement='Root authors native_ports as strict integer zero in400 onward. Empty list is rejected by both serializer and publisher; no automatic normalization of selected mathematics.',future_search_inheritance='Use exact captured current configuration reviewed_frontier.manifest and current_receiver_qualifications, preserving historical publication contract separately. Preserve current scope/repair pointer annotations.',actual_capture_performed=False,successor_opened=False,root_installation_required=True,remaining='Only after actual clean pushed399 may root install reviewed new adapter beside original engines, run capture400 and check actual predecessor pins. Prepared source tests are not future-state verification.')
ref=write('handoff-v1.json',json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(ref));print('PASS15 in-memory source syntax checks; two exact successor data-route adaptations; no capture/opening performed')
