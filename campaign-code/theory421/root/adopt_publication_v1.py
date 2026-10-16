"""Root's exact current publication decision; no activation performed here."""
from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory421');H=D/'root';E=D/'publication-engineering'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n;b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
 assert len(b)<100000000 and(not p.exists()or p.read_bytes()==b)
 p.write_bytes(b);return pin(p)
p=E/'publication-decisions-advisory-v1.json';j=json.loads(p.read_bytes())
for field,name in [('historical_qualification_admission','historical-qualification-admission-v1.json'),('publication_evidence_adoption','publication-evidence-adoption-v1.json')]:j[field]=pin(H/name)
review=D/'review-publication/local-binding-review-v1.json';r=json.loads(review.read_bytes())
assert r['status']=='PASS-ADVISORY'and r['independent_of_primary']and r['new_whole_binding_closures']==0 and r['accepted_bindings']==[]
assert r['selected_records']==pin(H/'selected-records-input-v1.json')
j['local_binding_independent_review']=pin(review)
j.update(root_adjudicated=True,root_adjudication_required=False,root_adoption_required=False,adjudicated_by='root',draft_status='ADMITTED-EXACT-CURRENT-PUBLICATION-DECISIONS',engineering_proposal=pin(p))
assert j['mathematical_adjudication']==pin(H/'mathematical-adjudication-v2.md')
assert j['successor_primary_frontier']==pin(H/'successor-primary-frontier-v2.txt')
assert j['record_count']==89 and j['new_checked_services']==5 and j['new_native_rules']==j['new_native_interfaces']==j['new_whole_binding_closures']==0
assert 'native_composition_admission'not in j
assert sum(x['total']for x in j['effort_rows'])==197.5 and sum(x['protected']for x in j['effort_rows'])==53
j['source_context']['orthogonal_surprise']+=' The actual order-three NS symmetry yields normalized quotient genera4,7,13, seven explicit invariant forms and a six-dimensional top odd invariant target; direct/inverse character labels remain explicit.'
j['halo']['current_NS_addendum']=pin(H/'ns-order-three-admission-v1.json')
j['halo']['current_NS_receiver_boundary']='Actual quotient equations and Hodge projectors provide a curve-period target. Missing original Work2/K3/octic comparisons and all broad gates remain pending.'
print(save('publication-decisions-v1.json',j))
print(save('closure-helper-adoption-v1.json',dict(schema='Theory421RootClosureHelperAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,implementations=[pin(E/n)for n in ['assemble_authorized_inputs_v6.py','prepare_closure_inputs_v6.py','finish_campaign_v8.py']],qualifies_prior_helper_admission=pin(H/'publication-helper-adoption-v1.json'),successor_helper_admission=pin(H/'successor-helper-adoption-v1.json'),projection_admission=pin(H/'current-projection-helper-adoption-v1.json'),reason='Exact selected descendant receiver projections and explicit current mathematical/successor/schema-review paths. Historical helpers, evidence and independent review bytes remain unchanged. Actual public and official checks remain required.',new_mathematical_authority=False)))
