from sage.all import *
from pathlib import Path
import json,gzip,time
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory429/geometry/probe_mixed_kernel_v4.py').read_text();exec(src[:src.index('rows=[]')]);D=Path('campaign-code/theory432/geometry');records=[]
# Exact sparse column elimination with full change-of-basis witnesses, bounded to component0.
inds=list(blocks.values())[0]; piv={};kernels=[];ranks=[]
for local,glob in enumerate(inds):
 v=dict(cols[glob]); w={local:K(1)}
 while v:
  p=min(v)
  if p not in piv:
   a=v[p];v={j:c/a for j,c in v.items()};w={j:c/a for j,c in w.items()};piv[p]=(v,w);break
  a=v[p];q,z=piv[p]
  for j,c in q.items():
   v[j]=v.get(j,K(0))-a*c
   if not v[j]:del v[j]
  for j,c in z.items():
   w[j]=w.get(j,K(0))-a*c
   if not w[j]:del w[j]
 else:
  check={}
  for j,a in w.items():
   for p,c in cols[inds[j]].items():check[p]=check.get(p,K(0))+a*c
  assert all(not x for x in check.values());kernels.append([[j,str(c)]for j,c in sorted(w.items())])
 if local%100==0:print('column',local,'rank',len(piv),'kernels',len(kernels),'seconds',time.time()-start,flush=True)
assert len(piv)+len(kernels)==len(inds)
print('COMPONENT0 COMPLETE',len(piv),len(kernels),time.time()-start,flush=True)
(D/'mixed-component0-checkpoint-v2.json').write_text(json.dumps(dict(columns=len(inds),rank=len(piv),kernel_dimension=len(kernels),column_labels=[labels[i]for i in inds],exact_kernel_basis=kernels))+'\n')
# Every other component receives an exact duplicate-column scan, a separate bounded language.
scans=[]
for bi,ii in enumerate(blocks.values()):
 seen={};duplicates=[]
 for j,glob in enumerate(ii):
  v=cols[glob];support=tuple(sorted(v));proportional=False
  for oldj,oldglob in seen.get(support,[]):
   w=cols[oldglob];p=support[0]
   if all(v[k]*w[p]==w[k]*v[p]for k in support):duplicates.append([oldj,j]);proportional=True;break
  if not proportional:seen.setdefault(support,[]).append((j,glob))
 scans.append(dict(component=bi,columns=len(ii),exact_proportional_column_pairs=len(duplicates)));print('SCAN',bi,'seconds',time.time()-start,flush=True)
out=dict(schema='Theory432MixedExactFirstComponentKernel-v1',status='PASS',component=0,field=str(K),columns=len(inds),rank=len(piv),kernel_dimension=len(kernels),column_labels=[labels[i]for i in inds],exact_kernel_basis=kernels,all128_proportional_column_scans=scans,remaining='Exact full kernels of remaining127components, all higher syzygies and full source-compatible compositions; short-vector absence is only bounded.',automatic_promotions=0,seconds=time.time()-start);(D/'mixed-exact-first-component-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',time.time()-start)
