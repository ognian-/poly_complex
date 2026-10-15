"""Remove completed current requests while retaining every original predicate."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];H=R/'campaign-code/theory420/root'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n;b=(json.dumps(j,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
p=R/'campaign-code/theory420/review-continuity/current-residual-qualification-proposal-v1.json'
q=json.loads(p.read_bytes());j=json.loads((H/'selected-records-input-v1.json').read_bytes())
assert pin(H/'selected-records-input-v1.json')==q['selected']
changes=[]
for row in q['rows']:
 r=j['records'][row['ordinal']-1];assert r['ordinal']==row['ordinal']
 assert r[row['field']].count(row['old_clause'])==1
 r[row['field']]=r[row['field']].replace(row['old_clause'],row['new_clause'])
 if pin(p)not in r['evidence']:r['evidence'].append(pin(p))
 changes.append(dict(ordinal=row['ordinal'],field=row['field'],old_clause=row['old_clause'],new_clause=row['new_clause'],original_ref=row['exact_current_ref']))
j.update(previous_selection=pin(H/'selected-records-input-v1.json'),current_residual_qualification=pin(p),completed_local_operands_do_not_close_conjunctions=True)
selected=save('selected-records-input-v2.json',j)
c=json.loads((H/'current-producer-precedence-v1.json').read_bytes());c.update(previous_precedence=pin(H/'current-producer-precedence-v1.json'),selected_records=selected)
for row in c['qualifications']:
 n=row['consumer_test_ordinals'][0]
 if n in [19,23,76,78]:row['remaining_boundary']=j['records'][n-1]['remaining_operand'];row['evidence'].append(pin(p))
precedence=save('current-producer-precedence-v2.json',c)
save('current-residual-qualification-v1.json',dict(schema='Theory420RootCurrentResidualQualification-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,proposal=pin(p),selected=selected,precedence=precedence,changes=changes,whole_binding_closures=0,original_evidence_preserved=True))
print(json.dumps(dict(selected=selected,precedence=precedence)))
