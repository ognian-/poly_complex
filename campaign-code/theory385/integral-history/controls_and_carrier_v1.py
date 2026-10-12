from pathlib import Path
from itertools import product,combinations
from fractions import Fraction as Q
from collections import Counter
import json,runpy,gzip,hashlib
from sage.all import matrix,ZZ
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('\nws=')],ns);schedule=ns['schedule']
seen={}
for w in product((3,-1),repeat=9):
 r=schedule(w)[-1];k=(r['I'],r['O']);status=tuple(r['accepted'])
 if k in seen and seen[k][1]!=status:pair=(seen[k][0],w);break
 seen[k]=(w,status)
score=[dict(word=w,trajectory=schedule(w),continued=schedule(w+(3,-1,-1,3,3)))for w in pair]
inside=[list(combinations(range(3*b,3*b+3),2))for b in(0,1)];cross=list(product(range(3),range(3,6)));law={}
for es0,es1 in product(*inside):
 for cs in combinations(cross,6):
  es=[es0,es1]+list(cs);deg=[[0,0]for _ in range(6)]
  for i,j in es:deg[i][j//3]+=1;deg[j][i//3]+=1
  nxt=tuple(0 if a>b else 1 if b>a else i//3 for i,(a,b)in enumerate(deg));law.setdefault(tuple(deg[0]),Counter())[nxt]+=1
profiles=[dict(profile=list(k),count=sum(v.values()),Pr_next0_block1=str(Q(sum(n for z,n in v.items()if z[0]==1),sum(v.values()))))for k,v in sorted(law.items())]
A=matrix(ZZ,[[4,2,0],[0,6,0],[0,0,0]]);S,U,V=A.smith_form();assert U*A*V==S
# Actual full group (Z17)^4 has83521elements; norm coefficients count pairs exactly.
fullnorm=17**4
# Mapping-torus nilmanifold with monodromy (z,y)->(z,z*y).
mon=matrix(ZZ,[[1,1],[0,1]]);assert mon.det()==1
b2=matrix(ZZ,[[0,0,0],[0,0,0],[0,-1,0]]);b1=matrix(ZZ,1,3);b3=matrix(ZZ,3,1);assert b1*b2==0 and b2*b3==0
out=dict(schema='Theory385SourceControlsAndCarrier-v1',score_collision=score,common_graph_event=dict(within_edges_each=1,cross_edges=6,profiles=profiles,total=sum(p['count']for p in profiles)),changed_incoming_d2=dict(matrix=[list(r)for r in A.rows()],smith=[int(S[i,i])for i in range(3)],left=[list(r)for r in U.rows()],right=[list(r)for r in V.rows()],kernel_rank=1,actual_SL2_filtration=False),C17_norm=dict(cyclic_subgroup_order=17,cyclic_identity='N_C^2=17*N_C',full_group='(Z/17)^4',full_order=fullnorm,full_identity='N_G^2=83521*N_G',full_projector_denominator=fullnorm,characteristic17_norm_square=0,coefficient17_not_full_group=True),changed_prior=dict(chart='x=u/(1-u-v),y=v/(1-u-v)',simplex='u>0,v>0,u+v<1/2',source_density=8,target='x>0,y>0,x+y<1',inverse='u=x/(1+x+y),v=y/(1+x+y)',target_density='8/(1+x+y)^3',normalization='Integral_0^1 8*s/(1+s)^3 ds=1',original_Fermat_map=False),carrier=dict(source='N_H mapping torus of orientation-preserving T2 shear(z,y)->(z,z*y)',relators=['[x,z]','[x,y]z^-1','[z,y]'],ordinary_boundary2=[list(r)for r in b2.rows()],ordinary_boundary3=[list(r)for r in b3.rows()],H1_rank=2,H2_rank=2,H3_rank=1,orientation_cell='Oriented T2 fundamental square times[0,1], top glued to bottom by det1 shear; four lateral strips attach along the three relators with inherited product boundary signs.',new_faithful_history_receiver='Y=N_H x Q x X3; Q is original3skeleton of B(F570)xT3; retain the projections and literal cell labels in all three factors.',history_embedding='q -> (identity,q,basepoint), induces injective original pi1 and preserves every reduced word; X3 enters by x -> (identity,basepoint,x), preserving all84H3 and80puncture labels.',top_class='N_H x {q0} x {x0} is an integral3cycle pairing1 with pullback of oriented N_H volume class.',correspondence='Q x X3 <- Y -> N_H, left projection an oriented compact3manifold bundle; fibre integration of right-pulled orientation class is1.',faithfulness='Projection Y->N_H forgets history; the combined map to N_H x Q x X3 is faithful. The original Q->N_H zeroH3 theorem remains unchanged.',original_scalar_or_geometric_native_map=False),automatic_promotions=0)
(D/'source-controls-v1.json').write_text(json.dumps(out,indent=2,default=int))
p=Path('../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex');b=p.read_bytes();(D/'source376-anchors-v1.json').write_text(json.dumps(dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),anchors=[[145,285],[654,760]],role='primary source; exact finite table and physical embedding read'),indent=2));print('source controls complete')
