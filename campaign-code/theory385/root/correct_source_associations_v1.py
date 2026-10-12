"""Append corrected local source-action associations without changing37 admitted clauses."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory385/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
x=read(O+'selected-records-input-v1.json');rs=x['records'];old=copy.deepcopy(rs)
geom=[r for r0 in rs for r in r0['source_action_results']if r['lane']=='geometry'];assert len(geom)==12
for r in rs:r['source_action_results']=[q for q in r['source_action_results']if q['lane']!='geometry']
assignment={0:3,1:3,2:15,3:2,4:9,5:12,6:15,7:6,8:7,9:0,10:5,11:4}
adjuncts={2,3,6,9}
for r in geom:
 n=r['row']['ordinal'];r['association_kind']=('independently-scoped-source-action-adjunct'if n in adjuncts else'receiver-specific-source-application')
 r['association_guard']='The source action retains its own named receiver, parent, proof and residual. It is not evidence of a construction on a different receiver merely because both results are retrieved in this record.'
 r['original_literal_source_action_preserved']=True
 rs[assignment[n]]['source_action_results'].append(r)
for a,b in zip(old,rs):assert {k:v for k,v in a.items()if k!='source_action_results'}=={k:v for k,v in b.items()if k!='source_action_results'}
correction=freeze(O+'source-association-correction-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
 prior_selected=pin(O+'selected-records-input-v1.json'),reason='Root serialization incorrectly guessed geometry local action ordinals. Correct the source-action links before publication; all mathematical statements, guards, evidence, targets,37recordIDs and18service contracts are unchanged.',
 actual_local_ordinal_map={str(k):rs[v]['id']for k,v in assignment.items()},separate_receiver_adjunct_ordinals=sorted(adjuncts),independent_source_review=pin(D+'review-geometry/source-review-v1.json'),no_parent_completion=True))
x['source_association_correction']=correction
selected=freeze(O+'selected-records-input-v2.json',x)
y=read(O+'reviewed-mathematics-freeze-v1.json');y['selected']=selected;y['previous_mathematical_freeze']=pin(O+'reviewed-mathematics-freeze-v1.json');y['source_association_correction']=correction
freeze(O+'reviewed-mathematics-freeze-v2.json',y)
print(json.dumps(dict(status='CORRECTED-BEFORE-PUBLICATION',records=37,mathematical_statements_changed=0,source_actions_reassociated=12)))
