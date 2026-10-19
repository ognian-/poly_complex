"""Retain valid historical constructions in current additive qualifications."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,v):
 b=(json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==b
 f.write_bytes(b)
old={r['id']:r for v in ['435/root/selected-records-v2.json','436/root/selected-records-v1.json','437/root/selected-records-v1.json'] for r in read('campaign-code/theory'+v)['records']}
o=read(P+'root/receiver-overlay-v1.json')
for q in o['qualifications']:
 if q['record_id'] in old:
  r=old[q['record_id']]
  q['current_statement']='Retained historical result on its stated receiver: '+r['statement']+' Current Theory438 refinement: '+q['current_statement'].split('historical evidence retained: ',1)[1]
  q['current_actual_receiver']=r['actual_receiver']+' The new refinement additionally concerns: '+q['current_actual_receiver']
  q['current_guards'].append('Historical result remains valid on its original receiver; its formerly missing operands are updated by the explicitly separated current refinement.')
  if q['record_id']=='t437-curved-marked-plane-equation-inverse':
   q['current_statement']+=' The existing rational moving formula and bound16384 remain valid; the new optimum8 is central only.'
save(P+'root/receiver-overlay-v2.json',o)
a=read(P+'root/publication-admission-v1.json');a['receiver_overlay']=pin(P+'root/receiver-overlay-v2.json')
save(P+'root/publication-admission-v2.json',a)
save(P+'root/qualification-retention-decision-v2.json',dict(schema='Theory438QualificationRetention-v2',adjudicated_by='root',root_adjudicated=True,prior=pin(P+'root/receiver-overlay-v1.json'),current=pin(P+'root/receiver-overlay-v2.json'),reason='Current search preserves the full valid historical construction before appending a stronger or different-receiver refinement. In particular central optimum8 does not replace the known generic moving rational recipe16384.',automatic_promotions=0))
