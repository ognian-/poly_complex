from pathlib import Path
from hashlib import sha256
import json,gzip,sys,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical

def pin(p):
 p=R/p if isinstance(p,str)else p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x,compress=False):
 p=D/n;raw=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode();raw=gzip.compress(raw,mtime=0)if compress else raw;assert len(raw)<100_000_000;assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw);return pin(p)
qf=R/'campaign-code/theory401/root/search-relevance-question-freeze-v1.json';freeze=json.loads(qf.read_bytes());cp=freeze['configuration'];assert pin(cp['path'])==cp
owner=QualifiedReviewedFrontier(json.loads((R/cp['path']).read_bytes()))
outputs=[]
for i,q in enumerate(freeze['proposed_evaluation'],1):
 print('Old exact owner query',i,flush=True);result=owner.query(q['query'],4);ref=save(f'baseline/query-{i:02}-v1.json',result);outputs.append(dict(index=i,query=q['query'],split=q['split'],output=ref))
rows=[owner.current_view(row)for row in owner._records];owner.verify()
ref=save('qualified-rows-v1.json.gz',dict(schema='Theory401FrozenQualifiedRows-v1',configuration=cp,records=rows,automatic_promotions=0),True);owner.close()
save('baseline-capture-v1.json',dict(schema='Theory401SearchRelevanceBaseline-v1',before_ranking_implementation=True,configuration=cp,question_freeze=pin(qf),implementation=pin(__file__),backend=pin('apoly/reviewed_frontier_qualified.py'),outputs=outputs,qualified_rows=ref,records=len(rows),automatic_promotions=0,native_checker_calls=0))
print('BASELINE SEALED',len(rows),flush=True)
