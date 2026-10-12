"""Root adopts the personally reviewed complete successor and exact source qualifications."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory384/';O=D+'root/';P=D+'successor-prep/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=x.encode() if isinstance(x,str)else(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def verify(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path']
  else:
   for v in x.values():verify(v)
 elif isinstance(x,list):
  for v in x:verify(v)
verify(read(P+'seal-v1.json'));a=read(P+'next-tests-v1.json');q=read(P+'root-adoption-qualifications-v1.json')
assert pin(P+'next-tests-v1.json')==q['base_portfolio'];a.update(q['top_level_overrides'])
for t in a['tests']:
 if t['id'] in q['required_test_overrides']:t.update(q['required_test_overrides'][t['id']])
 t['root_adopted_experiment']=True
wa=read(P+'whole-view-assignment-v1.json');wa.update(root_adjudicated=True,adjudicated_by='root',advisory_input=pin(P+'whole-view-assignment-v1.json'),source_precision_qualifications=pin(P+'root-adoption-qualifications-v1.json'))
a.update(root_adjudicated=True,adjudicated_by='root',authority='Root-adopted sequencing within complete conserved frontier; no successor execution or automatic mathematical admission.',advisory_input=pin(P+'next-tests-v1.json'),advisory_qualifications=pin(P+'root-adoption-qualifications-v1.json'),advisory_seal=pin(P+'seal-v1.json'),root_adjudication=pin(O+'mathematical-adjudication-v1.md'),current_admitted_records=pin(O+'selected-records-input-v1.json'),current_residual_decisions=pin(O+'root-residual-decisions-v1.json'),current_receiver_coverage=pin(O+'complete-receiver-coverage-v1.json'),all_advisory_reference_namespaces_preserved=True,current_authority_precedence='Use current admitted records/residual decisions and explicit source precision overrides. Advisory draft wording remains preparation history; no unconstructed K3 source object is imported.')
a['counts']['root_adjudicated']=True;a['counts']['successor_execution_claimed']=False
a['whole_view_assignments']=freeze(O+'successor-whole-view-assignment-v1.json',wa)
assert len(a['tests'])==38 and len({r for t in a['tests']for r in t['consumes_record_ids']})==32
freeze(O+'successor-test-portfolio-v1.json',a)
roles=dict(selected_records='selected-records-input-v1.json',residual_decisions='root-residual-decisions-v1.json',residual_handoff='residual-handoff-v1.json',reviewed_mathematics='reviewed-mathematics-freeze-v1.json',local_debt_lifecycle='local-debt-lifecycle-v1.json',record_assembly='record-assembly-input-v2.json',successor_portfolio='successor-test-portfolio-v1.json')
freeze(O+'input-versions-v1.json',dict(schema='Theory384RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs={k:pin(O+v)for k,v in roles.items()}))
freeze(O+'successor-primary-frontier-v1.txt','Theory385 carries finite constructed maps through their missing geometric, coefficient, stochastic-law and topological interfaces. Execute all38 reviewed successor tests across the complete63-parent frontier: adjacent Work2 chambers and entire wall fibres; full integral boundary image and next labelled kernel; local coefficients and bilinear X3 homotopy; initialized source376 laws, physical control prisms and projective jets; actual K3 marking plus the separately guarded Picard19/E512 perfect-complex, Clifford/Mukai and Ext2 source construction; CM15/CM19/cubic cycle producers; brane/Rees/Chow response; non-half-integer Gamma, above-one Thorin, CIR clocks, refining Dirac and exact weak-star/entropy source obligations; full G_Q3 descent, solid Roos comparison and CM11 higher tensors. Preserve every2298binding,557facet,46action,5307context and86completed input, with all165 analytic source qualifications additive. All current32clauses become inputs; every unfinished operand remains actionable in Theory386. Protect at least25percent actual source implementation, run fresh blind/corpus/skeptic/trajectory lanes, commit and push coherent phases. This is the fifth requested campaign; do not open a sixth.\n')
print(json.dumps(dict(status='ROOT-SUCCESSOR-AND-ROLE-MAP-FROZEN',tests=38,clauses=32)))
