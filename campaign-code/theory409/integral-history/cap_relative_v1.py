from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
p=Path('campaign-code/theory408/integral-history/cap_coherence_v1.py').read_text();ns={'__file__':__file__};exec(p[:p.index('out={')],ns)
S,bd,boundary,caps,old=[ns[k]for k in ['S','bd','boundary','caps','old']]
T=lambda k:[(a,i,b,j)for a in range(3)for b in range(3)if a+b==k for i in range(len(S[a]))for j in range(len(S[b]))]
B2=T(2);B3=T(3);ix={q:i for i,q in enumerate(B2)};res=ns['plus'](boundary(old),ns['neg'](boundary(caps)));capsets=[{0,1,2,12},{9,10,11,13}]
in_cap=lambda a,i:any(set(S[a][i])<=c for c in capsets)
rows=[]
for typ in ['either-factor-forbidden','same-cap-square-forbidden']:
 allowed=[q for q in B3 if (not in_cap(q[0],q[1]) and not in_cap(q[2],q[3])) if typ=='either-factor-forbidden'] if typ=='either-factor-forbidden' else [q for q in B3 if not any(set(S[q[0]][q[1]])<=c and set(S[q[2]][q[3]])<=c for c in capsets)]
 M=matrix(ZZ,len(B2),len(allowed),sparse=True)
 for j,q in enumerate(allowed):
  for rr,v in boundary({q:1}).items():M[ix[rr],j]=v
 r=vector(ZZ,[res.get(q,0)for q in B2]);unsupported=[i for i,v in enumerate(r)if v and not M.row(i)]
 if unsupported:
  i=unsupported[0];rows.append({'support_guard':typ,'columns':len(allowed),'status':'EXACT_OBSTRUCTION','separator_coordinate':B2[i],'residual_value':int(r[i]),'zero_on_all_allowed_boundaries':True});continue
 try:
  v=M.change_ring(QQ).solve_right(r);den=lcm(x.denominator()for x in v)
  rows.append({'support_guard':typ,'columns':len(allowed),'status':'RATIONAL_FILLER','denominator':int(den),'filler':[[*q,str(a)]for q,a in zip(allowed,v)if a]});assert M*v==r
 except ValueError:
  L=M.change_ring(QQ).left_kernel_matrix();j=next(j for j,a in enumerate(L*r)if a);rr=L.row(j);rows.append({'support_guard':typ,'columns':len(allowed),'status':'EXACT_OBSTRUCTION','separator':[[list(q),str(a)]for q,a in zip(B2,rr)if a],'residual_value':str(rr*r)});assert rr*M==0
print([(r['support_guard'],r['status'],r.get('denominator'))for r in rows],flush=True)
out={'schema':'Theory409RelativeCapSupportProbe-v1','rows':rows,'actual_cap_vertices':list(map(sorted,capsets)),'actual_residual':[[*q,int(v)]for q,v in sorted(res.items())],'original_three_cell_extension':'A permitted H3 must exist before a relative H4 or a prescribed original3cell extension can be constructed. The stronger literal no-cap-factor interpretation is tested exactly; no ambient filler may silently replace it.','automatic_promotions':0};(D/'cap-relative-v1.json').write_text(json.dumps(out,indent=2)+'\n')
positive=next(r for r in rows if r['status']=='RATIONAL_FILLER');W={tuple(q[:4]):ZZ(q[4])for q in positive['filler']};new=ns['plus'](caps,W);assert boundary(new)==boundary(old);diff=ns['plus'](new,ns['neg'](old));B4=T(4);idx3={q:i for i,q in enumerate(B3)};allowed4=[q for q in B4 if not any(set(S[q[0]][q[1]])<=c and set(S[q[2]][q[3]])<=c for c in capsets)];M4=matrix(ZZ,len(B3),len(allowed4),sparse=True)
for j,q in enumerate(allowed4):
 for rr,v in boundary({q:1}).items():M4[idx3[rr],j]=v
full4=ns['H'](diff); assert boundary(full4)==diff
sphere=json.load(open('campaign-code/theory407/integral-history/whisker-sphere-v1.json'))['fundamental_cycle']
forbidden=[q for q in B4 if q not in allowed4];ratios=[(q,QQ(-full4.get(q,0))/(sphere[q[1]]*sphere[q[3]]))for q in forbidden];vals=sorted(set(v for q,v in ratios));assert len(vals)>1
out['weaker_relative_H4']={'status':'EXACT_OBSTRUCTION_FOR_CHOSEN_WEAKER_H3','kernel':'H4(S2tensorS2)=Z generatedby sphere tensor sphere; d5 absent, hence everyH4filler differsbythisonecycle.','incompatible_kernel_coefficients':[{'coordinate':list(next(q for q,v in ratios if v==v0)),'required_coefficient':str(v0)}for v0 in vals],'full_H4_filler':[[*q,int(v)]for q,v in sorted(full4.items())],'guard':'This obstructs a cap-square-supported comparison of this explicit248termH3 witholdH3. DifferentweakH3 choices couldchange thisrelativecomparison; theearlier no-either-factorobstruction isindependent ofthatchoice.'}
(D/'cap-relative-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS relativeH4 incompatiblecoefficients',vals)
