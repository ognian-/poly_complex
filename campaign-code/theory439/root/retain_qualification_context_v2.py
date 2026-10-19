"""Retain inherited constructions in the current view without erasing new results."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
base=read('theory438-search-current-v2.json')
rf=base['reviewed_frontier'];old={q['record_id']:q for q in read(rf['current_receiver_qualifications']['path'])['qualifications']}
for ref in rf.get('qualification_overlays',[]):old.update((q['record_id'],q)for q in read(ref['path'])['qualifications'])
library=read(rf['manifest']['path'])
records={r['id']:r for l in library['libraries']for r in read(l['records']['path'])['records']}
new=read('campaign-code/theory439/root/receiver-qualifications-v1.json')
for q in new['qualifications']:
 id=q['record_id'];h=old.get(id,{})
 q['current_statement']='Historical construction, retained on its original receiver: '+h.get('current_statement',records[id]['statement'])+' Current Theory439 refinement: '+q['current_statement'].removeprefix('Inherited scoped result retained. Theory439 advances the receiver: ')
 q['current_actual_receiver']=h.get('current_actual_receiver',records[id]['actual_receiver'])
 q['inherited_guard_context']=h.get('current_guards',records[id]['guards'])
 q['current_guards']+=['Inherited coefficient, branch, orientation and smooth-domain restrictions remain in inherited_guard_context; the explicitly reviewed Theory439 refinement supplies only the newly named comparisons.']
 refs=h.get('evidence',[])+q['evidence'];q['evidence']=list({r['path']:r for r in refs}.values())
 q['context_retention']='Historical statements and their former residuals are dated context; current Theory439 records and complete19-facet handoff govern the successor.'
out=R/'campaign-code/theory439/root/receiver-qualifications-v2.json'
raw=(json.dumps(new,indent=2,ensure_ascii=False)+'\n').encode()
assert not out.exists() or out.read_bytes()==raw
out.write_bytes(raw)
print(json.dumps(dict(path=str(out.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest(),qualifications=len(new['qualifications']))))
