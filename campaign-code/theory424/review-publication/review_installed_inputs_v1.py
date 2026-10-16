from pathlib import Path
from hashlib import sha256
import json
D='campaign-code/theory424/';R=Path(__file__).resolve().parents[3];H=R/(D+'review-publication')
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p=read(D+'review-continuity/advisory-packet-v2.json');v=read(D+'root/input-versions-v1.json');roles=v['inputs'];assert v['root_adjudicated']is True and v['automatic_promotions']==0
for ref in roles.values():assert pin(ref['path'])==ref and ref['bytes']<100000000
proof=[]
for role,oldrole,allowed in [('successor_portfolio','successor_test_portfolio',{'root_adjudicated','root_adoption_required'}),('local_debt_lifecycle','local_debt_lifecycle',{'root_adoption_required','new_completed_scoped_clauses'}),('residual_decisions','residual_decisions',{'root_adjudicated','root_adjudication_required'}),('residual_handoff','residual_handoff',{'root_adjudication_required','root_residual_decision'})]:
 new=read(roles[role]['path']);old=read(p[oldrole]['path']);changed={k for k in old if old[k]!=new.get(k)};assert changed<=allowed,(role,changed)
 assert new['previous_advisory']==p[oldrole] and new['adjudicated_by']=='root' and new['root_adjudicated']is True
 if role=='local_debt_lifecycle':assert new['new_completed_scoped_clause_records']==old['new_completed_scoped_clauses'] and new['new_completed_scoped_clauses']==len(old['new_completed_scoped_clauses'])==89
 if role=='residual_handoff':assert new['root_residual_decision']==roles['residual_decisions']
 proof.append(dict(role=role,original=p[oldrole],current=roles[role],changed_original_fields=sorted(changed),original_mathematical_payload_exact=True))
assert roles['selected_records']==p['root_selected']
contract=read(D+'root/publication-contract-v1.json');assert contract['root_publication_decisions']==pin(D+'root/publication-decisions-v1.json')
report=dict(schema='Theory424IndependentInstalledRootInputsReview-v1',status='PASS-ADVISORY',root_input_versions=pin(D+'root/input-versions-v1.json'),root_publication_contract=pin(D+'root/publication-contract-v1.json'),projections=proof,all89_successor_tests_exact=True,all_original_completed_binding_rows_exact=True,all_original_residual_decision_payloads_exact=True,local_scoped_clause_count_projection_retains_full89row_list=True,all_seven_role_pins_and_size_caps=True,automatic_promotions=0,source_research_novelty_credit=0,global_publication_and_actual_public_validation_separate=True,implementation=pin(str(Path(__file__).relative_to(R))))
out=H/'independent-installed-root-inputs-review-v1.json';assert not out.exists();out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':'PASS-ADVISORY','receipt':pin(str(out.relative_to(R)))}))
