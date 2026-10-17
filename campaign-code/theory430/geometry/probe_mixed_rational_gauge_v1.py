from sage.all import *
from pathlib import Path
import ast,json,time,gzip
D=Path(__file__).parent;src=Path('campaign-code/theory429/geometry/probe_mixed_kernel_v4.py');nodes=[]
for n in ast.parse(src.read_text()).body:
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='rows'for t in n.targets):break
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='D'for t in n.targets):continue
 nodes.append(n)
ns={'__file__':str(src)};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'),ns)
K,cols,blocks,labels=map(ns.get,['K','cols','blocks','labels']);rows=[]
for bi,inds in enumerate(blocks.values()):
 if bi>=2:break
 keys=sorted(set(k for i in inds for k in cols[i]));ki={k:i for i,k in enumerate(keys)};inc={k:[]for k in keys}
 for j,i in enumerate(inds):
  for k,a in cols[i].items():inc[k].append((j,a))
 cg={0:K(1)};rg={};todo=[('c',0)];bad=[]
 while todo:
  typ,h=todo.pop()
  if typ=='c':
   for k,a in cols[inds[h]].items():
    if k not in rg:rg[k]=a/cg[h];todo.append(('r',k))
    elif a/(rg[k]*cg[h])not in QQ:bad.append((ki[k],h,str(a/(rg[k]*cg[h]))))
  else:
   for j,a in inc[h]:
    if j not in cg:cg[j]=a/rg[h];todo.append(('c',j))
    elif a/(rg[h]*cg[j])not in QQ:bad.append((ki[h],j,str(a/(rg[h]*cg[j]))))
 print('gauge',bi,'coverage',len(cg),len(rg),'bad',len(bad),flush=True)
 rec=dict(component=bi,columns=len(inds),rows=len(keys),column_gauge_count=len(cg),row_gauge_count=len(rg),nonrational_cycles=len(bad),first_failures=bad[:5])
 if not bad:
  A=matrix(QQ,len(keys),len(inds),{(ki[k],j):QQ(a/(rg[k]*cg[j]))for j,i in enumerate(inds)for k,a in cols[i].items()})
  H=A.right_kernel_matrix();assert A*H.T==0
  rec.update(rank=int(A.rank()),kernel_dimension=H.nrows(),kernel_basis=[[[j,str(c/cg[j])]for j,c in enumerate(row)if c]for row in H],column_labels=[labels[i]for i in inds],row_gauge=list(map(str,[rg[k]for k in keys])),column_gauge=list(map(str,[cg[j]for j in range(len(inds))])))
  print('kernel',bi,H.nrows(),flush=True)
 rows.append(rec)
 with gzip.open(D/'mixed-rational-gauge-output-v1.json.gz','wt')as f:json.dump(dict(schema='Theory430ActualMixedGaugeReconstruction-v1',rows=rows,automatic_promotions=0,root_adjudicated=False,guard='Only stated actualcomponents; diagonalfieldgauges retainexactcoefficientfield andactualcolumn labels. Noother126componentrank orfullBetti claim.'),f)
