"""Root-authored additive clarification; preserve all v1 evidence and IDs."""
import copy,json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[3];D='campaign-code/theory387/root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
decision=put(D+'scoped-qualification-admission-v1.json',dict(schema='RootScopedQualificationAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,initial_admission=pin(D+'scoped-math-admission-v1.json'),decision='Keep the same63 admitted clause IDs and narrow two current wordings. The final seven-role root map selects v2 as current authority; v1 statements and admission remain historical evidence.',qualifications=[dict(test=35,decision='Power examples are beyond L2, not beyond every Lp. Only the critical-log examples are outside every Lp,p>1. Infinite initial production is not failure of integrated production.'),dict(test=50,decision='The new actual curves now supply full rational functional rank25 and fixed rank5. The old15/3 calculation remains its exact restricted-family input; saturation, invariant degree-one production beyond the enlarged family, Chow descent, lifting and H1 marking remain separate.')]))
s=read(D+'selected-records-input-v1.json');s['previous_selection']=pin(D+'selected-records-input-v1.json');s['current_qualification_admission']=decision
for r in s['records']:
 if r.get('test_ordinal')==35:
  r['statement']='Finite-entropy power examples lie beyond L2, and critical-log examples lie outside every Lp,p>1. The critical-log family has infinite initial entropy production; integrated production and uniform integrability remain open.'
  r['guards'].append('The phrase beyond all finite Lp in the inherited literal test is a separate family obligation. Power examples alone do not establish it. Infinite initial production does not decide integrated production.')
 if r.get('test_ordinal')==50:
  r['remaining_operand']='Use the new actual-curve rank25 and fixed-rank5 result as an input. Determine saturation of the enlarged curve lattice and an invariant degree-one producer or a bounded obstruction beyond this family; retain Chow descent, characteristic-zero lifting and rational H1 marking as separate obligations.'
 if r.get('test_ordinal') in [35,50]:r['evidence'].append(decision)
selected=put(D+'selected-records-input-v2.json',s)
byid={r['id']:r for r in s['records']}
t=read(D+'root-residual-decisions-v1.json');t['previous_decisions']=pin(D+'root-residual-decisions-v1.json');t['selected']=selected;t['qualification_admission']=decision
for rid,x in t['residual_targets'].items():
 r=byid[rid];x.update(completed_subtests=[r['statement']],remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],qualifications=r['guards'])
res=put(D+'root-residual-decisions-v2.json',t)
h=read(D+'residual-handoff-v1.json');h['previous_handoff']=pin(D+'residual-handoff-v1.json');h['root_residual_decision']=res
for x in h['rows']:
 r=byid[x['record_id']];x.update(completed_subtests=[r['statement']],remaining_operand=r['remaining_operand'],literal_remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],qualifications=r['guards'])
put(D+'residual-handoff-v2.json',h)
l=read(D+'local-debt-lifecycle-v1.json');l['prior_current_lifecycle']=pin(D+'local-debt-lifecycle-v1.json');l['qualification_admission']=decision
for x in l['partial_completed_clauses']:
 if x.get('record_id') in byid:
  r=byid[x['record_id']];x.update(completed=r['statement'],remaining=r['remaining_operand'],evidence=r['evidence'])
put(D+'local-debt-lifecycle-v2.json',l)
m=read(D+'reviewed-mathematics-freeze-v1.json');m.update(previous_reviewed_mathematics=pin(D+'reviewed-mathematics-freeze-v1.json'),selected=selected,qualification_admission=decision)
put(D+'reviewed-mathematics-freeze-v2.json',m)
put(D+'coverage-field-precedence-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,coverage=pin(D+'complete-receiver-coverage-v1.json'),current_selected=selected,current_residual_decisions=res,rule='Literal historical assignments, review comparisons and initial coverage are preserved. Current precise scoped statements and residuals are the v2 root-selected records and decisions. Completed clauses are inputs; no original binding or broader completion test is dropped.',new_whole_binding_closures=0))
print('QUALIFIED-V2 63 same IDs; zero whole binding closures')
