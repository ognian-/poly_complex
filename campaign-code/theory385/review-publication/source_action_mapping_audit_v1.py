"""Independent publication mapping audit; does not mutate candidate or root input."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
D=ROOT/'campaign-code/theory385'
def read(p):return json.loads((D/p).read_text())
def pin(p):
 q=D/p;b=q.read_bytes();return {'path':str(q.relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
a=read('geometry/candidate-records-v2.json')['rows']
s=read('review-geometry/source-review-v1.json')['actions']
b=read('root/selected-records-input-v1.json')['records']
# Explicit semantics, not enumeration alignment. None means no matching selected proposition.
target={0:3,1:3,2:None,3:2,4:9,5:12,6:None,7:6,8:7,9:None,10:5,11:4}
topics={0:'cubic proper effective incidence and in-span polar quadric',1:'cubic independent target membership',2:'ordered A1 blowup normalization and exceptional branch multiplicity',3:'nilpotent marked complex over F3[epsilon]/epsilon^2',4:'source M512 Clifford component and induced H1',5:'signed brane trace and source injection dichotomy',6:'signed torsion boundary, Z/2 cokernel lost over Q',7:'multigraded nonflat central P2 and supported central identity',8:'rigidified separating genus2 stable gluing, corrected same chamber',9:'actual Hermitian cubic F4: 27 lines, unimodular rank7 Picard lattice',10:'genus2 character Laurent pairing and normalized cover metric',11:'actual CM19 nonproduct q10 surface with mixed parity zero'}
rows=[]
for q in s:
 n=q['ordinal'];i=target[n]
 r={'local_ordinal':n,'source_topic':topics[n],'commitment_id':q['commitment_id'],'original_action_ref':q['original_action_ref'],'selected_record_index':i,'selected_record_id':None if i is None else b[i]['id'],'action_completed':False,'parent_closed':False,'automatic_promotions':0}
 if i is not None:
  assert q['commitment_id'] in b[i]['parents'];r['attachment_role']='direct selected proposition source adjunct' if n!=3 else 'same-parent distinct-receiver hostile adjunct, not proof of X3 subdivision'
 else:
  r['attachment_role']='standalone reviewed source-action result; no exact matching selected proposition'
  if n in [2,6]:r['optional_same_parent_context']={'selected_record_index':15,'selected_record_id':b[15]['id'],'role':'distinct receiver source adjunct only; not support for its Fox/power claim'}
  else:r['optional_cross_receiver_context']={'selected_record_indices':[0,1],'selected_record_ids':[b[0]['id'],b[1]['id']],'role':'distinct Hermitian source receiver; preserve hermitian-integral-saturation commitment separately; not proof of CM11 claim'}
 rows.append(r)
checks=[]
for i,q in enumerate(a):
 r=b[i];assert q['id']==r['id']
 z={'index':i,'id':q['id'],'fields':{k:q[k]==r[k] for k in ['parents','watched_facets','receiver_targets','residual']}}
 assert all(z['fields'].values());checks.append(z)
v={'schema':'Theory385PublicationSourceActionMappingAudit-v1','status':'CORRECTION-REQUIRED-BEFORE-PUBLICATION','inputs':[pin(p) for p in ['geometry/candidate-records-v2.json','review-geometry/source-review-v1.json','root/selected-records-input-v1.json','root/prepare_root_decisions_v1.py']],'finding':'Root prepare_root_decisions_v1.py guessed geometry local source ordinals using an unrelated row alignment. Candidate-v2 parents, watched facets, receiver targets and residuals are independently preserved in all13 selected geometry records; the corruption is in supplemental source_action_results only.','rows':rows,'candidate_parent_facet_preservation':checks,'parent_mapping_audit_status':'PASS','no_new_math_replayed':True,'automatic_promotions':0}
p=OUT/'source-action-mapping-audit-v1.json';assert not p.exists();p.write_text(json.dumps(v,indent=2)+'\n')
print(json.dumps({'status':v['status'],'actions':len(rows),'geometry_parent_facet_rows_preserved':len(checks),'standalone_actions':[2,6,9]}))
