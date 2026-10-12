"""Root adopts a read and qualified complete successor, without executing it."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory383/';O=D+'root/';P=D+'successor-prep/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
a=read(P+'next-tests-v1.json');q=read(P+'root-adoption-qualifications-v1.json')
assert pin(P+'next-tests-v1.json')==q['base_portfolio'];a.update(q['top_level_overrides'])
for t in a['tests']:
 if t['id'] in q['required_test_overrides']:t.update(q['required_test_overrides'][t['id']])
 t['root_adopted_experiment']=True
a.update(root_adjudicated=True,adjudicated_by='root',authority='Root-adopted sequencing within the complete conserved frontier; no successor execution or automatic mathematical admission.',
 advisory_input=pin(P+'next-tests-v1.json'),advisory_qualifications=pin(P+'root-adoption-qualifications-v1.json'),advisory_seal=pin(P+'seal-v1.json'),
 root_adjudication=pin(O+'mathematical-adjudication-v1.md'),current_admitted_records=pin(O+'selected-records-input-v2.json'),current_residual_decisions=pin(O+'root-residual-decisions-v2.json'),
 current_publication_qualification=pin(O+'publication-qualification-revision-v1.json'),all_advisory_reference_namespaces_preserved=True,
 current_authority_precedence='Use current_admitted_records/current_residual_decisions and publication qualification for current claims; original advisory v1 pointers retain preparation history.')
a['counts']['root_adjudicated']=True;a['counts']['successor_execution_claimed']=False
replacements={O+n+'-v1.json':pin(O+n+'-v2.json') for n in ['selected-records-input','root-residual-decisions','residual-handoff','local-debt-lifecycle','reviewed-mathematics-freeze','complete-receiver-coverage']}
def current_refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys() and x['path'] in replacements:return dict(x,**replacements[x['path']])
  return {k:current_refs(v) for k,v in x.items()}
 if isinstance(x,list):return [current_refs(v) for v in x]
 return x
a=current_refs(a)
wa=current_refs(read(P+'whole-view-assignment-v1.json'));wa.update(root_adjudicated=True,adjudicated_by='root',advisory_input=pin(P+'whole-view-assignment-v1.json'),current_qualification=pin(O+'publication-qualification-revision-v1.json'))
a['whole_view_assignments']=freeze(O+'successor-whole-view-assignment-v1.json',wa)
a['current_receiver_coverage']=pin(O+'complete-receiver-coverage-v2.json')
assert len(a['tests'])==33 and len({r for t in a['tests'] for r in t['consumes_record_ids']})==28
freeze(O+'successor-test-portfolio-v1.json',a)
roles=dict(selected_records='selected-records-input-v2.json',residual_decisions='root-residual-decisions-v2.json',residual_handoff='residual-handoff-v2.json',reviewed_mathematics='reviewed-mathematics-freeze-v2.json',local_debt_lifecycle='local-debt-lifecycle-v2.json',record_assembly='record-assembly-input-v2.json',successor_portfolio='successor-test-portfolio-v1.json')
freeze(O+'input-versions-v1.json',dict(schema='Theory383RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs={k:pin(O+v) for k,v in roles.items()}))
print(json.dumps(dict(status='ROOT-SUCCESSOR-AND-ROLE-MAP-FROZEN',tests=33,clauses=28)))
