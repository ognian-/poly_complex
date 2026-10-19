"""Source10586 exact partial-presentation test on retained literal144 group."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];p=R/'campaign-code/theory433/root/branch_nielsen_v1.py';src=p.read_text();ns={'__file__':str(p)};exec(src[:src.index('assert len(G)')],ns)
G,mul,inv,one,order,generate=[ns[k]for k in['G','mul','inv','one','order','generate']];t=json.load(open(R/'campaign-code/theory433/root/branch-nielsen-output-v1.json'));aa=[tuple(a)for a in t['representative']]
rows=[]
for mode,X in [('cyclic-six',[one,aa[3],inv[aa[3]]]),('actual-generating-domain',sorted({one,*aa,*[inv[a]for a in aa]}))]:
 rel=[];tables=[];idx={a:i for i,a in enumerate(X)}
 v=vector(ZZ,len(X));v[idx[one]]=1;rel.append(v)
 for a in X:
  for b in X:
   c=mul(a,b)
   if c in idx:
    z=vector(ZZ,len(X));z[idx[a]]+=1;z[idx[b]]+=1;z[idx[c]]-=1;rel.append(z);tables.append([idx[a],idx[b],idx[c]])
 M=matrix(ZZ,rel);K=M.right_kernel().basis_matrix();witness=None
 for c in K.rows():
  for a in aa:
   if a in idx and c[idx[a]]:
    # a^order(a)=1 in actual group, but its image under local map toZ is nonzero.
    assert all(c[i]+c[j]==c[k]for i,j,k in tables);assert c[idx[one]]==0
    witness=dict(actual_generator=list(a),actual_order=order(a),local_image=int(c[idx[a]]),relation_image=int(order(a)*c[idx[a]]),local_map_to_Z=list(map(int,c)));break
  if witness:break
 S=M.smith_form(transformation=False);nonzero=[abs(int(S[i,i]))for i in range(min(S.dimensions()))if S[i,i]];sub=generate(X)
 rows.append(dict(domain_kind=mode,domain=[list(a)for a in X],domain_size=len(X),generated_group_order=len(sub),local_product_table=tables,abelianized_local_presentation_free_rank=len(X)-M.rank(),abelianized_local_presentation_torsion=[n for n in nonzero if n>1],explicit_invisible_global_relation=witness,surjective_local_presentation_isomorphism_obstructed=bool(witness)))
assert rows[0]['explicit_invisible_global_relation']and rows[1]['generated_group_order']==144
out=dict(schema='Theory434Actual144LocalGlobalPresentation-v1',status='PASS',rows=rows,source='2610.10586 universal local presentation and classification; receiver exact table independently checked',guard='A local-map witness detects a genuine missing global relation for this exact domain; it does not provide original arithmetic22generator31relator/fourcell presentation, original ribbon marking, a building/lattice or a global integration of curved local transports.',automatic_promotions=0)
(D/'local-globalization-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS local144',[(r['domain_size'],r['generated_group_order'],r['abelianized_local_presentation_free_rank'],bool(r['explicit_invisible_global_relation']))for r in rows],flush=True)
