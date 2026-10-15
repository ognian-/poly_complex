"""Root's explicit scoped mathematical selection; service admission is separate."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory420';H=D/'root'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def verify(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=Path(x['path']);p=p if p.is_absolute()else R/p;b=p.read_bytes()
   assert len(b)==x['bytes'] and sha256(b).hexdigest()==x['sha256'],x['path']
  for v in x.values():verify(v)
 elif isinstance(x,list):
  for v in x:verify(v)
def save(n,x):
 p=H/n;b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 assert len(b)<100000000 and(not p.exists()or p.read_bytes()==b);p.write_bytes(b);return pin(p)

p=D/'publication-engineering/selected-records-advisory-v1.json'
j=json.loads(p.read_bytes());verify(j)
assert [r['ordinal']for r in j['records']]==list(range(1,90))
j.update(schema='Theory420RootSelectedScopedRecords-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',engineering_proposal=pin(p),authority='Root admits scoped written mathematics under the final adjudication and exact reviewed depths. Runtime observation record remains separate from service registry and native admission.')
for r in j['records']:
 assert not r['full_parent_closed']and not r['full_original_predicate_closed']and not r['native_composable']and r['native_ports']==0
 r.update(root_adjudicated=True,root_adjudication_required=False,root_adoption_required=False,adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-and-authority-guards',authority_class='root-adjudicated-scoped-written-result-with-exact-computational-evidence')
 r['guards']=[g.replace('This engineering proposal has no root admission or native execution authority.','This scoped written admission grants no service registry or native execution authority.')for g in r['guards']]
 if r['ordinal']==87:
  r['authority_class']='root-reviewed-scoped-runtime-observations-with-independent-registry-review-pending'
  r['guards'].append('Fresh independent runtime review and separate exact root service admission remain required; current written selection is not public activation.')
 if r['ordinal']in [17,68]:assert 'A genuine nonproduct attemptedcodim2carrier'not in r['statement']
selected=save('selected-records-input-v1.json',j)
p=D/'publication-engineering/current-producer-precedence-advisory-v1.json';q=json.loads(p.read_bytes());verify(q)
q.update(schema='Theory420RootCurrentProducerPrecedence-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',engineering_proposal=pin(p),selected_records=selected)
for row in q['qualifications']:row.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root')
precedence=save('current-producer-precedence-v1.json',q)
save('selection-adoption-v1.json',dict(schema='Theory420RootSelectionAdoption-v1',selected=selected,precedence=precedence,records=89,all_original_candidate_pins_valid=True,all_original_predicates_preserved=True,whole_binding_closures=0,new_native_ports=0,service_registry_admission=False,automatic_promotions=0))
print(json.dumps(dict(selected=selected,precedence=precedence)))
