"""Serialize root's mathematically adjudicated exact two-binding admission."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory397/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p=D+'literal-discharge-review/advisory-v2.json'
v=json.loads((R/p).read_bytes())
assert v['recommendation']=='ACCEPT-EXACT-LITERAL-BINDINGS'
assert v['selected_records']==pin(D+'root/selected-records-input-v2.json')
assert {r['binding_index']for r in v['accepted_bindings']}=={195,1209}
a=dict(schema='Theory397ExactBindingCompletionAdmission-v1',root_adjudicated=True,
 adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,
 all_broad_original_parents_pending=True,selected_records=v['selected_records'],
 opening_operative_view=v['opening_operative_view'],literal_questions=v['literal_questions'],
 independent_review=pin(p),completed_bindings=v['accepted_bindings'],
 mathematical_adjudication=pin(D+'root/cm11-literal-adjudication-v1.md'),
 reason='The actual ordinary reductions p23/67, zero integral even relation kernel, rational theta stabilizer and faithful common prime3 meet every clause of the original narrow predicate. Both broader parents and the separate crystalline/CM15/KS interfaces remain pending.')
out=D+'root/exact-binding-completion-admission-v1.json'
b=(json.dumps(a,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/out
if f.exists():assert f.read_bytes()==b
else:f.write_bytes(b)
print(json.dumps(pin(out)))
