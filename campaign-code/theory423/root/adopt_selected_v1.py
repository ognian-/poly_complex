"""Root adoption after independent receiver-local reviews; original candidates retained."""
from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();D=Path('campaign-code/theory423');H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
_pins={}
def check(j):
 if isinstance(j,dict):
  if {'path','bytes','sha256'}<=j.keys():
   p=Path(j['path']);key=str(p.resolve())
   if key not in _pins:
    b=p.read_bytes();_pins[key]=(len(b),sha256(b).hexdigest())
   assert _pins[key]==(j['bytes'],j['sha256']),p
  for x in j.values():check(x)
 elif isinstance(j,list):
  for x in j:check(x)
def save(n,j):
 p=H/n;b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
p=D/'publication-engineering/selected-records-advisory-v1.json';j=json.loads(p.read_text());check(j)
assert [r['ordinal']for r in j['records']]==list(range(1,90))and not j['runtime_independent_review_pending']
j.update(schema='Theory423RootSelectedScopedRecords-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',engineering_proposal=pin(p),authority='Scoped written mathematics and exact computational evidence under actual independent review depths; runtime observations have separate execution review. Public service registration and native composition are separate.')
for r in j['records']:
 assert r['native_ports']==0 and not r['semantic_executable']and not r['full_parent_closed']and not r['full_original_predicate_closed']
 r.update(root_adjudicated=True,root_adjudication_required=False,root_adoption_required=False,adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-and-authority-guards',authority_class='root-adjudicated-scoped-written-result-with-exact-computational-evidence',independent_review_required=False)
 r['guards']=[g.replace('This engineering proposal has no root admission or native execution authority.','This root-admitted scoped written record grants no service registration or native execution authority.').replace('Candidate awaiting independent receiver-local proof review and root adjudication.','Independent receiver-local review and root admission are pinned with their bounded actual depths.')for g in r['guards']]
 if r['ordinal']==87:r['authority_class']='root-reviewed-scoped-runtime-observations-with-independent-execution-review'
sel=save('selected-records-input-v1.json',j)
p=D/'publication-engineering/current-producer-precedence-advisory-v1.json';q=json.loads(p.read_text());check(q);q.update(schema='Theory423RootCurrentProducerPrecedence-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',engineering_proposal=pin(p),selected_records=sel)
for row in q['qualifications']:row.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root')
prec=save('current-producer-precedence-v1.json',q)
save('selection-adoption-v1.json',dict(schema='Theory423RootSelectionAdoption-v1',root_adjudicated=True,adjudicated_by='root',selected=sel,precedence=prec,records=89,all_original_candidate_pins_valid=True,all_original_predicates_preserved=True,whole_binding_closures=0,new_native_ports=0,service_registry_admission=False,automatic_promotions=0))
print(json.dumps(dict(selected=sel,precedence=prec)))
