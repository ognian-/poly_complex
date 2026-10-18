from sage.all import *
from pathlib import Path
from collections import deque,Counter
import json,gzip,time,hashlib
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory429/geometry/probe_mixed_kernel_v4.py').read_text();exec(src[:src.index('rows=[]')]);D=Path('campaign-code/theory433/geometry');records=[];summary=[]
# Exact bipartite diagonal normalization. All original rows/columns and their scalars retained.
for bi,inds in enumerate(blocks.values()):
 if bi==0:continue
 begin=time.time();keys=sorted(set(k for g in inds for k in cols[g]));ki={k:i for i,k in enumerate(keys)};cc=[{ki[k]:v for k,v in cols[g].items()}for g in inds];adj={i:[]for i in range(len(keys))}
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
 assert len(rs)==len(keys)and len(cs)==len(inds)
 try:norm=[{i:QQ(a*cs[j]/rs[i])for i,a in v.items()}for j,v in enumerate(cc)];rational=True
 except (TypeError,ValueError):norm=[{i:a*cs[j]/rs[i]for i,a in v.items()}for j,v in enumerate(cc)];rational=False
 piv={};kernels=[]
 for j,v0 in enumerate(norm):
  v=dict(v0);w={j:QQ(1)if rational else K(1)}
  while v:
   p=min(v)
   if p not in piv:
    a=v[p];v={i:c/a for i,c in v.items()};w={i:c/a for i,c in w.items()};piv[p]=(v,w);break
   a=v[p];q,z=piv[p]
   for i,c in q.items():
    v[i]=v.get(i,0)-a*c
    if not v[i]:del v[i]
   for i,c in z.items():
    w[i]=w.get(i,0)-a*c
    if not w[i]:del w[i]
  else:
   check={}
   for l,a in w.items():
    for i,c in norm[l].items():check[i]=check.get(i,0)+a*c
   assert all(not z for z in check.values());assert w[j]==1
   kernels.append([[l,str(c)]for l,c in sorted(w.items())])
 assert len(piv)+len(kernels)==len(inds)
 rec=dict(component=bi,columns=len(inds),rows=len(keys),rank=len(piv),kernel_dimension=len(kernels),rational_diagonal_normalization=rational,row_labels=[[int(k[0]),list(map(int,k[1]))]for k in keys],column_labels=[labels[i]for i in inds],row_scalars=[str(rs[i])for i in range(len(keys))],column_scalars=[str(cs[i])for i in range(len(inds))],normalized_columns=[[[i,str(a)]for i,a in sorted(v.items())]for v in norm],normalized_kernel_basis=kernels,original_kernel_formula='For normalized witness w, original witness v_j=column_scalars[j]*w_j. Exact original coefficients M_ij satisfy M_ij*c_j/r_i=N_ij.',direct_normalized_multiplication_zero=True,independence='Each normalized vector has its distinct latest column coefficient1.',seconds=time.time()-begin)
 with gzip.open(D/'mixed-remaining127-exact-kernels-v1.jsonl.gz','at')as out:out.write(json.dumps(rec,separators=(',',':'))+'\n')
 summary.append({k:rec[k]for k in ['component','columns','rows','rank','kernel_dimension','rational_diagonal_normalization','seconds']});(D/'mixed-progress-v1.json').write_text(json.dumps(summary,indent=2)+'\n');print('component',bi,'rank',len(piv),'kernel',len(kernels),'rational',rational,'sec',time.time()-begin,flush=True)
out=dict(schema='Theory433MixedRemainingExactKernels-v1',status='PASS-EXACT-REMAINING127',components=len(summary),component_rows=summary,rank=sum(r['rank']for r in summary),kernel_dimension=sum(r['kernel_dimension']for r in summary),columns=sum(r['columns']for r in summary),all_rationally_diagonal_normalized=all(r['rational_diagonal_normalization']for r in summary),inherited_component0_rank=952,inherited_component0_kernel=216,guard='Exact field coefficient gauge identities and normalized direct multiplication. No modular-nullity promotion. Degree6 kernel only, no higher syzygy or original geometric map.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'mixed-remaining127-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
