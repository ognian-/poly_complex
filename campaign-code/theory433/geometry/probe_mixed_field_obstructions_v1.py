from sage.all import *
from pathlib import Path
from collections import deque
import json,gzip,time
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory429/geometry/probe_mixed_kernel_v4.py').read_text();exec(src[:src.index('rows=[]')]);D=Path('campaign-code/theory433/geometry');records=[]
for bi,inds in enumerate(blocks.values()):
 if bi==0:continue
 keys=sorted(set(k for g in inds for k in cols[g]));ki={k:i for i,k in enumerate(keys)};cc=[{ki[k]:v for k,v in cols[g].items()}for g in inds];adj={i:[]for i in range(len(keys))}
 for j,v in enumerate(cc):
  for i,a in v.items():adj[i].append((j,a))
 rs={};cs={0:K(1)};todo=deque([('c',0)]);first=None
 while todo and first is None:
  typ,j=todo.popleft()
  if typ=='c':
   for i,a in cc[j].items():
    if i not in rs:rs[i]=a*cs[j];todo.append(('r',i))
    else:
     val=a*cs[j]/rs[i]
     try:QQ(val)
     except(TypeError,ValueError):first=dict(row=i,column=j,coefficient=str(a),row_scale=str(rs[i]),column_scale=str(cs[j]),cycle_gain=str(val));break
  else:
   for ll,a in adj[j]:
    if ll not in cs:cs[ll]=rs[j]/a;todo.append(('c',ll))
    else:
     val=a*cs[ll]/rs[j]
     try:QQ(val)
     except(TypeError,ValueError):first=dict(row=j,column=ll,coefficient=str(a),row_scale=str(rs[j]),column_scale=str(cs[ll]),cycle_gain=str(val));break
 records.append(dict(component=bi,columns=len(inds),cycle_witness=first,has_nonrational_cycle=first is not None,bound='Actual BFS tree gauge, stopped at first nonrational cycle gain; a nonrational gauge-invariant cycle rules out diagonal normalization overQ. This does not bound the kernel or exclude non-diagonal simplification.'))
 print('guard component',bi,'nonrationalcycle',first is not None,'seconds',time.time()-start,flush=True)
partial=[]
with gzip.open(D/'mixed-remaining127-exact-kernels-v1.jsonl.gz','rt')as f:
 for line in f:
  x=json.loads(line);partial.append({k:x[k]for k in ['component','columns','rows','rank','kernel_dimension','seconds']})
out=dict(schema='Theory433MixedKernelAndFieldLanguage-v1',status='PARTIAL-EXACT-KERNELS-AND-ALL127-DIAGONAL-FIELD-PROBES',new_full_components=partial,all127_field_probes=records,complete_component_count_including_inherited=1+len(partial),remaining_full_components=127-len(partial),proof='Each actual nonrational cycle gain is invariant under diagonal row/column rescaling; an all-rational scaled matrix would have rational cycle products, contradiction. This is a bounded acceleration-language obstruction, not a theorem about all exact algorithms. New full kernel witnesses have independent latest columns and direct exact multiplication.',backend_probe='field-backend-output-v1.json gives no speedup on changed relative versus absolute field arithmetic microbench; not a proof of performance on all matrices.',all128_full_kernels_completed=False,higher_syzygies_completed=False,remaining='Full exact kernels on the named uncompleted components, all higher compositions, original134/Work2/Pic0/Brauer maps.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'mixed-partial-and-field-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS partialfull',len(partial),'fieldprobes',len(records),flush=True)
