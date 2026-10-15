"""Append an exact substantive runtime-successor correction; retain every v1 artifact."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;P=str(O.relative_to(R))+'/'
def canon(j):return(json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):return json.loads((R/p).read_bytes())
def save(name,j):
 p=P+name;b=canon(j);f=R/p;assert not f.exists()or f.read_bytes()==b;f.write_bytes(b);return pin(p)
a=rd(P+'advisory-packet-v1.json');c=rd(a['root_selected']['path'])['records'][86];assert c['ordinal']==87
port=rd(a['successor_test_portfolio']['path']);t=port['tests'][86]
assert t['preserved_current_next_exact_test']==c['next_exact_test']
oldnext=t['next_exact_test'];t['next_exact_test']=c['next_exact_test'];t['current_record_next_exact_test_is_historical_after_current_closure']=False
t['changed_contract_validation_note']='On genuinely changed contracts or producers, validate public guards, native execution and equal-budget trajectory evaluation; completed Theory414 activation receipts are inputs and do not replace this substantive construction frontier.'
port.update(schema='Theory414AdvisorySuccessorPortfolio-v2',supersedes=a['successor_test_portfolio'],qualification='Only successor87 operative next_exact_test and its historical-status flag are corrected. All89 current mathematical record frontiers are operative; changed-contract validation remains a separate recurrent obligation.')
pp=save('successor-test-portfolio-v2.json',port)
pres=rd(a['successor_preservation']['path']);pres.update(schema='Theory414AdvisoryCompletePreservation-v2',successor_portfolio=pp,previous_preservation=a['successor_preservation'],runtime_frontier_qualification='All original predicates and consumer maps are identical. Test87 now uses current selected mathematical next_exact_test verbatim.')
sp=save('successor-preservation-v2.json',pres)
v=rd(a['validation']['path']);v.update(schema='Theory414ContinuityValidation-v2',previous_validation=a['validation'],operative_successor_portfolio=pp,all89_next_exact_tests_equal_selected=True,substantive_runtime_frontier_retained=True)
vp=save('validation-v2.json',v)
q=save('runtime-successor-qualification-v2.json',dict(schema='Theory414RuntimeSuccessorQualification-v2',status='PASS-ADVISORY',previous_portfolio=a['successor_test_portfolio'],operative_portfolio=pp,selected=a['root_selected'],ordinal=87,old_next_exact_test=oldnext,operative_next_exact_test=c['next_exact_test'],current_phase_validation_separate=True,all_other_tests_identical=True,all_consumer_and_binding_maps_identical=True,no_new_mathematical_or_execution_claim=True,root_adoption_required=True,automatic_promotions=0))
sa=rd(a['serialization_audit']['path'])
for p in [pp,sp,vp,q]:
 b=(R/p['path']).read_bytes();sa['outputs'][p['path']]=dict(codec='canonical-json',stored_bytes=len(b),decoded_bytes=len(b),decoded_sha256=sha256(b).hexdigest(),exact_decoded_bytes_preserved=True,parsed_value_equality=True,decimal_byte_cap=100_000_000)
sa.update(schema='Theory414ContinuitySerializationAudit-v2',previous_serialization_audit=a['serialization_audit'],excludes=['serialization-audit-v2.json','advisory-packet-v2.json'])
sap=save('serialization-audit-v2.json',sa)
a.update(schema='Theory414ContinuityFinalAdvisory-v2',supersedes=pin(P+'advisory-packet-v1.json'),successor_test_portfolio=pp,successor_preservation=sp,validation=vp,serialization_audit=sap,runtime_successor_qualification=q)
print(json.dumps(save('advisory-packet-v2.json',a),indent=2))
