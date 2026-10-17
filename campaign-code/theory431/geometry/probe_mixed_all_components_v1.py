from sage.all import *
from pathlib import Path
from functools import lru_cache
from collections import Counter
import ast,json,gzip,time
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory429/geometry/probe_mixed_kernel_v4.py');nodes=[]
for n in ast.parse(src.read_text()).body:
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='rows'for t in n.targets):break
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='D'for t in n.targets):continue
 nodes.append(n)
ns={'__file__':str(src)};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'),ns);K,F,cols,blocks,labels=[ns[k]for k in ['K','F','cols','blocks','labels']];print('assembled',len(cols),len(blocks),time.time()-start,flush=True)
kk=GF(103);zz=kk(46);cc=next(t for t in kk if t**3==3);assert zz*zz+zz+1==0
@lru_cache(None)
def ev(a):return sum(kk(QQ(d))*zz**j*cc**i for i,b in enumerate(K(a).list())for j,d in enumerate(F(b).list()))
rows=[]
for bi,inds in enumerate(blocks.values()):
 keys=sorted(set(k for i in inds for k in cols[i]));ki={k:i for i,k in enumerate(keys)};M=matrix(kk,len(keys),len(inds),{(ki[k],j):ev(a)for j,i in enumerate(inds)for k,a in cols[i].items()},sparse=False);rr=M.rank();rec=dict(component=bi,columns=len(inds),rows=len(keys),rank_lower_bound=int(rr),kernel_upper_bound=len(inds)-int(rr),prime=103,column_labels=[labels[i]for i in inds]);rows.append(rec);print('component',bi,rr,time.time()-start,flush=True)
 with gzip.open(D/'mixed-all-component-bounds-v1.jsonl.gz','at')as f:f.write(json.dumps(rec)+'\n')
out=dict(schema='Theory431ActualAll128MixedComponents-v1',status='PASS-ALL128-CHARACTERISTICZERO-RANK-LOWER-BOUNDS',components=len(rows),columns=sum(r['columns']for r in rows),rank_lower_bound=sum(r['rank_lower_bound']for r in rows),kernel_upper_bound=sum(r['kernel_upper_bound']for r in rows),component_shape_counts={str(k):v for k,v in Counter((r['columns'],r['rows'],r['rank_lower_bound'],r['kernel_upper_bound'])for r in rows).items()},exact_kernel_basis_supplied=False,guard='Integral good reduction at103 proves only characteristic-zero rank lower bounds. No placeholder kernel0, exact kernel vector, higher syzygy or full Betti claim.',remaining='Exact characteristic-zero kernels for all128 and higher composition maps.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
assert len(rows)==128 and out['columns']==151552
(D/'mixed-all-components-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
