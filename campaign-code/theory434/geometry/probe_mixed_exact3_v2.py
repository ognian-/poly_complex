from sage.all import *
from pathlib import Path
from collections import deque
import json,time,gzip
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory429/geometry/probe_mixed_kernel_v4.py').read_text();exec(src[:src.index('rows=[]')]);D=Path('campaign-code/theory434/geometry');summary=[]
for bi,inds in enumerate(blocks.values()):
 if bi<3:continue
 keys=sorted(set(k for g in inds for k in cols[g]));ki={k:i for i,k in enumerate(keys)};cc=[{ki[k]:v for k,v in cols[g].items()}for g in inds];adj={i:[]for i in range(len(keys))}
 for j,v in enumerate(cc):
  for i,a in v.items():adj[i].append((j,a))
 rs={};cs={0:K(1)};todo=deque([('c',0)])
 while todo:
  typ,j=todo.popleft()
  if typ=='c':
   for i,a in cc[j].items():
    if i not in rs:rs[i]=a*cs[j];todo.append(('r',i))
  else:
   for l,a in adj[j]:
    if l not in cs:cs[l]=rs[j]/a;todo.append(('c',l))
 def descend(a):
  ll=K(a).list();assert all(not q for q in ll[1:]);return F(ll[0])
 try:
  norm=[{i:descend(a*cs[j]/rs[i])for i,a in v.items()}for j,v in enumerate(cc)];descended=True
 except AssertionError:
  norm=[{i:a*cs[j]/rs[i]for i,a in v.items()}for j,v in enumerate(cc)];descended=False
 record={'component':bi,'rows':len(keys),'columns':len(inds),'quadratic_descent':descended,'nonrational_entries':sum(a not in QQ for v in norm for a in v.values())}
 if bi==3:
  begin=time.time();piv={};kernels=[]
  for j,v0 in enumerate(norm):
   v=dict(v0);w={j:K(1)}
   while v:
    p=min(v)
    if p not in piv:
     a=v[p];v={i:c/a for i,c in v.items()};w={i:c/a for i,c in w.items()};piv[p]=(v,w);break
    a=v[p];q,zz=piv[p]
    for i,c in q.items():
     v[i]=v.get(i,0)-a*c
     if not v[i]:del v[i]
    for i,c in zz.items():
     w[i]=w.get(i,0)-a*c
     if not w[i]:del w[i]
   else:
    check={}
    for l,a in w.items():
     for i,c in norm[l].items():check[i]=check.get(i,0)+a*c
    assert all(not x for x in check.values());assert w[j]==1;kernels.append([[l,str(c)]for l,c in sorted(w.items())])
  record.update(rank=len(piv),kernel_dimension=len(kernels),elimination_seconds=time.time()-begin)
  witness=dict(record,row_labels=[[int(k[0]),list(map(int,k[1]))]for k in keys],column_labels=[labels[i]for i in inds],row_scalars=list(map(str,[rs[i]for i in range(len(keys))])),column_scalars=list(map(str,[cs[i]for i in range(len(inds))])),normalized_columns=[[[i,str(a)]for i,a in sorted(v.items())]for v in norm],normalized_kernel_basis=kernels,original_witness_formula='v_j=column_scalars[j]*normalized_witness_j; no modular lifting')
  with gzip.open(D/'mixed-component3-exact-v1.json.gz','wt')as f:f.write(json.dumps(witness))
 summary.append(record);print(record,flush=True)
 if bi==3:break
(D/'mixed-quadratic-descent-output-v1.json').write_text(json.dumps(dict(schema='Theory434MixedQuadraticDescent-v1',rows=summary,components=len(summary),exact_quadratic_field='Q(zeta3)',dropped_extension='attempted quadratic descent fails on actual normalized cycle gains; exactcomponent3 retained over fullK6',seconds=time.time()-start,automatic_promotions=0),indent=2)+'\n')
