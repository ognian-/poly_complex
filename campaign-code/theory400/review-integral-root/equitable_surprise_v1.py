from sage.all import *
from pathlib import Path
import json,os
os.chdir('/home/ogi-agent/github/poly_complex');D=Path('campaign-code/theory400/review-integral-root');load=lambda p:json.load(open(p));L=matrix(QQ,load('campaign-code/theory398/root/marked-flux-metric-v1.json')['boundary_capacitance']);cases=load('campaign-code/theory400/root/nested-partition-output-v2.json')['DPP'];out=[]
def project(gs):
 J=matrix(QQ,81,len(gs),lambda i,j:int(i in gs[j]));return J*(J.T*J).inverse()*J.T
for c in cases:
 gs=c['changed_partition'];E0=project(gs);trace=[]
 for _ in range(81):
  nxt=[];witness=[]
  for g in gs:
   fibres={}
   for i in g:
    key=tuple(sum(L[i,j]for j in h)for h in gs);fibres.setdefault(key,[]).append(i)
   nxt.extend(fibres.values())
   if len(fibres)>1:witness.append({'old_block':g,'new_blocks':list(fibres.values()),'row_block_sums':[[str(z)for z in k]for k in fibres]})
  E=project(nxt);assert E*E0==E0;trace.append(dict(old_rank=len(gs),new_rank=len(nxt),splits=witness))
  if len(nxt)==len(gs):break
  gs=nxt
 assert E*L==L*E
 out.append(dict(selected=c['selected'],positive_join_rank=c['join_rank'],final_rank=int(E.rank()),extra_rank=int(E.rank()-E0.rank()),identity_forced=E==identity_matrix(QQ,81),trace=trace))
ones=matrix(QQ,81,81,lambda i,j:QQ(1)/81);assert ones*L==L*ones and any(ones*project(c['changed_partition'])!=project(c['changed_partition'])for c in cases)
res=dict(schema='Theory400EquitableSurprise-v1',results=out,hostile_constant_projection_commutes_but_fails_range_inclusion=True,authority='independently reconstructed finite exact claim plus written minimality argument; root adjudication required',automatic_promotions=0,native_composable=False,whole_parent_closed=False)
(D/'equitable-surprise-results-v1.json').write_text(json.dumps(res,indent=2,sort_keys=True)+'\n');print([(r['positive_join_rank'],r['final_rank'],r['extra_rank'])for r in out])
