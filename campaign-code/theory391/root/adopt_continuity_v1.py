from pathlib import Path
import json,gzip,hashlib,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory391/';RD=D+'root/';C=D+'continuity-review/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert len(b)<100000000
 (R/p).write_bytes(b)
sel=read(RD+'selected-records-input-v3.json');byid={r['id']:r for r in sel['records']}
validation=read(C+'validation-v1.json');assert validation['status']=='PASS-ADVISORY' and validation['whole_binding_closures']==0
cov=read(C+'complete-binding-supplement-v1.json.gz');assert len(cov['rows'])==2290
assert cov['current_selected']==pin(RD+'selected-records-input-v3.json')
def qualify(x):
 if isinstance(x,str):return x.replace('Local Haar lattices and the degree2 quotient half-projector remain nonprimitive.', 'Local Haar lattices remain nonprimitive; the degree2 quotient transported integral correspondence is primitive and its half-normalization is nonintegral.')
 if isinstance(x,list):return [qualify(v)for v in x]
 if isinstance(x,dict):return {k:qualify(v)for k,v in x.items()}
 return x
cov=qualify(cov)
cov.update(root_adjudicated=True,adjudicated_by='root',previous_advisory=pin(C+'complete-binding-supplement-v1.json.gz'),root_authority=pin(RD+'continuity-authority-v1.md'),authority='Bounded receiver-local producer investigations; exact local constructions remain separately scoped. No whole-binding closure, ranking-based promotion or independent execution count.')
for r in cov['rows']:
 r.update(adjudicated_by='root',root_substantive_attempt_adjudication_required=False,prospective_attempt_accepted=True,root_attempt_authority='Accept bounded investigation and precise missing interface; original literal predicate remains unexecuted unless separately evidenced.',root_mathematical_qualification=pin(RD+'continuity-authority-v1.md'))
 assert not r['broader_parent_closed'] and not r['facet_closed'] and r['automatic_promotions']==0
write(RD+'complete-receiver-coverage-v1.json',cov)
res=read(C+'residual-decisions-advisory-v1.json');assert set(res['residual_targets'])==set(byid)
res=qualify(res)
res.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,selected=pin(RD+'selected-records-input-v3.json'),previous_advisory=pin(C+'residual-decisions-advisory-v1.json'),root_authority=pin(RD+'continuity-authority-v1.md'))
for rid,t in res['residual_targets'].items():
 assert not t['full_parent_closed'] and not t.get('new_pending_records')
 t['remaining_operand']=byid[rid]['remaining_operand'];t['next_action']=byid[rid].get('next_exact_test',byid[rid]['remaining_operand'])
write(RD+'root-residual-decisions-v1.json',res)
handoff=read(C+'residual-handoff-advisory-v1.json');handoff=qualify(handoff);handoff.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,root_residual_decision=pin(RD+'root-residual-decisions-v1.json'),previous_advisory=pin(C+'residual-handoff-advisory-v1.json'));write(RD+'residual-handoff-v1.json',handoff)
life=read(C+'local-debt-lifecycle-advisory-v1.json');life['new_completed_scoped_clause_records']=life['new_completed_scoped_clauses'];life['new_completed_scoped_clauses']=70
life.update(adjudicated_by='root',root_adjudicated=True,root_adoption_required=False,root_mathematical_adjudication=pin(RD+'mathematical-adjudication-v1.md'),previous_advisory=pin(C+'local-debt-lifecycle-advisory-v1.json'))
old=read('campaign-code/theory390/root/local-debt-lifecycle-v1.json');assert life['completed_bindings']==old['completed_bindings'];assert len(life['completed_bindings'])==94
write(RD+'local-debt-lifecycle-v1.json',life)
portfolio=read(C+'successor-test-portfolio-v1.json');assert len(portfolio['tests'])==70
portfolio.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,previous_advisory=pin(C+'successor-test-portfolio-v1.json'),current_root_qualified_records=pin(RD+'selected-records-input-v3.json'),root_continuity_decision=pin(RD+'continuity-authority-v1.md'))
write(RD+'successor-test-portfolio-v1.json',portfolio)
roles={'selected_records':'selected-records-input-v3.json','residual_decisions':'root-residual-decisions-v1.json','residual_handoff':'residual-handoff-v1.json','reviewed_mathematics':'reviewed-mathematics-freeze-v2.json','local_debt_lifecycle':'local-debt-lifecycle-v1.json','record_assembly':'record-assembly-input-v1.json','successor_portfolio':'successor-test-portfolio-v1.json'}
write(RD+'input-versions-v1.json',dict(schema='Theory391RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs={k:pin(RD+v)for k,v in roles.items()}))
print('Root adopted exact2290coverage,94completed,70records/successor tests; no whole closures.')
