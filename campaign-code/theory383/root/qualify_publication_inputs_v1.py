"""Append-only correction of a stale review-pending sentence before publication."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory383/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
s=read(O+'selected-records-input-v1.json');r=s['records'][26]
assert r['id']=='t383-integral-CM-Ainf-window-and-twisted-Nygaard-divisors'
old='The proposed identification with the actual elliptic odd Nygaard source is source-dependent and must pass independent review.'
new='The actual elliptic odd finite Nygaard source and its divided transition maps are identified by the independently reconstructed finite perfect-cone, filtered crystalline base-change and Nakayama argument. This is source-dependent written geometric authority, separate from the finite symbolic checker; it computes neither an infinite derived/solid limit nor arithmetic descent.'
assert old in r['statement'];before=r['statement'];r['statement']=before.replace(old,new)
rev=freeze(O+'publication-qualification-revision-v1.json',dict(schema='Theory383PublicationQualificationRevision-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,record_id=r['id'],old_statement=before,new_statement=r['statement'],reason='Independent mathematical review already passed and root accepted the finite adapter. Remove stale review-pending narration while retaining its precise written authority and unresolved infinite/descent questions.',accepted_proof=pin(D+'review-prismatic/review.md'),root_adjudication=pin(O+'mathematical-adjudication-v1.md'),previous_selected=pin(O+'selected-records-input-v1.json'),runtime_qualification='Statement narration only; all implementation, contract, receiver and mathematical guard bytes used in160 public runtime calls remain unchanged. No replay justified.'))
r['evidence'].append(rev);sp=freeze(O+'selected-records-input-v2.json',s)
res=read(O+'root-residual-decisions-v1.json');res['selected']=sp
res['residual_targets'][r['id']]['completed_subtests']=[r['statement']];res['qualification_revision']=rev
rp=freeze(O+'root-residual-decisions-v2.json',res)
h=read(O+'residual-handoff-v1.json')
for row in h['rows']:
 row['root_residual_decision']=rp
 if row['scoped_record']==r['id']:row['completed_subtests']=[r['statement']]
h['qualification_revision']=rev;freeze(O+'residual-handoff-v2.json',h)
l=read(O+'local-debt-lifecycle-v1.json')
for row in l['partial_completed_clauses']:
 if row.get('record_id')==r['id']:row['completed']=[r['statement']]
l['partial_transitions'][-1]=rp
l['qualification_transitions']=[dict(previous_current_lifecycle=pin(O+'local-debt-lifecycle-v1.json'),revision=rev)]
freeze(O+'local-debt-lifecycle-v2.json',l)
m=read(O+'reviewed-mathematics-freeze-v1.json');m['selected']=sp;m['qualification_revision']=rev
freeze(O+'reviewed-mathematics-freeze-v2.json',m)
cv=read(O+'complete-receiver-coverage-v1.json');changed=[]
for i,row in enumerate(cv['rows']):
 if row['lane']=='integral-history' and row['shared_mathematical_family']=='new-unspecialized-CM-source-limit-guard':
  row['superseded_current_residual']=row['current_residual']
  row['current_residual']='The retained actual CM eigenbasis, semilinear companion and finite odd Nygaard adapter are completed source-dependent written inputs. Compute R1lim, the derived/solid completed specialization and its comparison cone with explicit topology; construct arithmetic descent and actual original X3/poly/CM11 coefficient and geometric maps. The full X3 DGA does not replace Ainf coefficients or such a specialization map.'
  row['supplemental_receiver_evidence'].append(rev);changed.append(i)
assert len(changed)==21
cv['publication_qualification']=dict(revision=rev,previous_coverage=pin(O+'complete-receiver-coverage-v1.json'),changed_rows=changed,reason='Consume the already reviewed finite CM adapter; preserve all broader infinite-limit and original-carrier obligations.')
freeze(O+'complete-receiver-coverage-v2.json',cv)
print(json.dumps(dict(status='APPEND-ONLY-QUALIFICATION-FROZEN',record=r['id'],selected=sp)))
