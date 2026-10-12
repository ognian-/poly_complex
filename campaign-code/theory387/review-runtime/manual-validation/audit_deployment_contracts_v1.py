"""Audit all public contract predicates, isolating the known admission schema defect."""
from pathlib import Path
from hashlib import sha256
import json,sys
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
cfg=json.load(open(R/'theory387-search-current-v1.json'));spec=cfg['checked_source_services'];manifest=json.loads(core.read_pin(spec['manifest']));admission=json.loads(core.read_pin(spec['admission']));checks=[];known=[]
def check(name,ok):assert ok,name;checks.append(dict(name=name,status='PASS'))
if admission['schema']!='CheckedSourceServiceAdmission-v1':known.append(dict(field='admission.schema',actual=admission['schema'],expected='CheckedSourceServiceAdmission-v1'))
check('exact registry schema',manifest['schema']=='CheckedSourceServiceRegistry-v2')
check('exact authority and status',admission['adjudicated_by']=='root'and admission['status']=='ADMITTED-CHECKED-INSTANCES')
check('automatic promotions exact integers',all(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0 for x in(spec,manifest,admission)))
rows=manifest['services'];decisions={r['id']:r for r in admission['decisions']}
check('unique matching service identity set',len(decisions)==len(admission['decisions'])and len(set(r['id']for r in rows))==len(rows)and set(decisions)==set(r['id']for r in rows))
pins=0
for row in rows:
 check('exact row admission '+row['id'],sha256(core.canonical(row)).hexdigest()==decisions[row['id']]['record_sha256']and row['capability']=='checked-instance'and row['native_source_port']is False and type(row['automatic_promotions'])is int and row['automatic_promotions']==0)
 check('exact budget/arguments '+row['id'],type(row['max_input_bytes'])is int and 1<=row['max_input_bytes']<=10000000 and type(row['timeout_seconds'])is int and 1<=row['timeout_seconds']<=300 and type(row['arguments'])is list and all(type(x)is str for x in row['arguments'])and row['arguments'].count('{input}')==1 and row['environment']in('sage','python'))
 for ref in[row['implementation'],*row['evidence'],*row['dependencies']]:core.read_pin(ref);pins+=1
qdoc=json.loads(core.read_pin(manifest['receiver_qualifications']));quals={q['service_id']:q for q in qdoc['qualifications']};required=manifest['required_qualification_service_ids']
check('qualification document authority',qdoc['schema']=='CheckedSourceReceiverQualifications-v1'and qdoc['adjudicated_by']=='root'and qdoc['root_adjudicated']is True and type(qdoc['automatic_promotions'])is int and qdoc['automatic_promotions']==0)
check('mandatory qualifier identities',len(quals)==len(qdoc['qualifications'])and type(required)is list and len(required)==len(set(required))and set(required)==set(quals)and set(quals)<=set(decisions))
for sid,q in quals.items():
 check('exact qualifier '+sid,q['service_record_sha256']==decisions[sid]['record_sha256']and type(q['current_receiver_scope'])is str and bool(q['current_receiver_scope'].strip())and type(q['affected_output_fields'])is list and bool(q['affected_output_fields'])and all(type(k)is str for k in q['affected_output_fields'])and q['historical_output_requires_qualification']is True and q['original_cyclic_same_reference_claim_valid']is False)
 for ref in q['evidence']:core.read_pin(ref);pins+=1
check('dispatcher implementation pin',spec['dispatcher']==pin('apoly/checked_source_service_qualified.py'))
check('actual aliases matched rejected frozen snapshot',(R/'search-current.json').read_bytes()==(R/'theory387-search-current-v1.json').read_bytes()and(R/'search-manual.md').read_bytes()==(R/'theory387-search-manual-v1.md').read_bytes())
out=dict(schema='Theory387PublicContractStructuralAudit-v1',status='PASS-EXCEPT-KNOWN-ADMISSION-SCHEMA',known_defects=known,all_other_dispatcher_load_predicates_checked=True,service_rows=len(rows),evidence_pin_checks=pins,checks=checks,configuration=pin('theory387-search-current-v1.json'),admission=spec['admission'],automatic_promotions=0,root_admission_forged=False,child_execution=False)
(D/'deployment-contract-audit-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=out['status'],known_defects=known,checks=len(checks),pin_checks=pins)))
