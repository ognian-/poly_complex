from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory422');H=D/'root'
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n;b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
p=H/'selected-records-input-v1.json';j=json.loads(p.read_text());changes=[]
subs=[('Rootindependentadjudication ofcompactdonorgeometry;','The compact donor geometry is independently reviewed and root-admitted;'),('Root and analytic candidates require independent admission.','The named current root and analytic donor results have independent review and root scoped admission; their receiver guards remain binding.'),('Root cellular candidates require independent review;','The named current root cellular donor results have independent review and root scoped admission;'),('Rootdonors remaincandidatesuntiladmission.','The named current root donor results are now admitted with the precise review depth and receiver guards.')]
for r in j['records']:
 for f in ['remaining_operand','next_exact_test','guards']:
  old=r[f];new=old if isinstance(old,str)else list(old)
  for a,b in subs:new=new.replace(a,b)if isinstance(new,str)else[s.replace(a,b)for s in new]
  if old!=new:changes.append(dict(ordinal=r['ordinal'],field=f,before=old,after=new));r[f]=new
assert sum(x['field']in ['remaining_operand','next_exact_test']for x in changes)==10
cor=save('completed-review-precedence-correction-v1.json',dict(schema='Theory422CompletedReviewPrecedenceCorrection-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,previous_selection=pin(p),changes=changes,reason='Fresh independent continuity reading found completed review/admission still phrased as pending in current projections. Only these exact phrases change; every actual period, integral, cup, full-group, Chow and receiver predicate remains.',original_sealed_evidence_unchanged=True,new_binding_closures=0))
j.update(previous_selected=pin(p),current_review_precedence_correction=cor)
sel=save('selected-records-input-v2.json',j)
p=H/'current-producer-precedence-v1.json';q=json.loads(p.read_text());q.update(previous_precedence=pin(p),selected_records=sel,current_review_precedence_correction=cor)
by={r['ordinal']:r for r in j['records']}
for row in q['qualifications']:
 ns=row['consumer_test_ordinals'];assert len(ns)==1;row['remaining_boundary']=by[ns[0]]['remaining_operand']
prec=save('current-producer-precedence-v2.json',q)
save('selection-adoption-v2.json',dict(schema='Theory422RootSelectionAdoption-v2',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,selected=sel,precedence=prec,correction=cor,previous_adoption=pin(H/'selection-adoption-v1.json'),records=89,original_predicates_preserved=True,whole_binding_closures=0,service_registry_admission=False))
print(json.dumps(dict(selected=sel,precedence=prec,changed_fields=len(changes))))
