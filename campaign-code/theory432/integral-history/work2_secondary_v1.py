"""Exact global secondary winner at the actual changed parameter3/5."""
from sage.all import *
from pathlib import Path
import json,os,numpy as np
from scipy.optimize import linprog
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows,metric=[ns[k]for k in['A','Ar','rows','metric']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);G=(B*B.T).inverse()
d=json.load(open(D/'work2-successor-output-v1.json'));assert d['status']=='PASS';P=PolynomialRing(QQ,'s');s=P.gen();point=QQ(3)/5;r=QQ(d['radius']);old=json.load(open(R/'campaign-code/theory431/integral-history/work2-extension-output-v1.json'));per=vector(QQ,[P(p)(point)for p in old['full85_periods']]);candidates=[];excluded=[]
for c in d['sector_certificates']:
 if P(c['gap'])(point)>0:excluded.append(c);continue
 n=vector(ZZ,c['integer_periods']);b=vector(QQ,[per[i]-n[i]for i in rows]);candidates.append((b*G*b,list(n)))
candidates.sort();best=None;solved=[];energy_excluded=[]
for lower,n in candidates:
 if best is not None and lower>QQ(best['energy']):energy_excluded.append(dict(integer_periods=n,unconstrained_lower_bound=str(lower)));continue
 rhs=per-vector(ZZ,n);b=vector(QQ,[rhs[i]for i in rows]);proposal=linprog(np.zeros(324),A_eq=np.array(B,dtype=float),b_eq=np.array(b,dtype=float),bounds=[(-float(r),float(r))]*324,method='highs');assert proposal.success
 z=metric(rhs,w,r,{i:QQ(float(v))*w[i]for i,v in enumerate(proposal.x)});z['integer_periods']=n;z['unconstrained_lower_bound']=str(lower);solved.append(z)
 if best is None or QQ(z['energy'])<QQ(best['energy']):best=z
 print('EXACT SECONDARY',len(solved),'sector',n[-4:],'energy',float(QQ(z['energy'])),flush=True)
assert best is not None
out=dict(schema='Theory432ActualWork2GlobalSecondaryPoint-v1',status='PASS',parameter=str(point),radius=str(r),winner=best,solved_candidate_sectors=solved,strict_primary_excluded_count=len(excluded),strict_energy_excluded=energy_excluded,complete_sector_count=len(d['sector_certificates']),global_lexicographic_winner=True,unique_secondary_within_sector=True,guard='Exact winner at3/5 only; affine secondary branch immediately after wall and further completefan remain.',automatic_promotions=0)
(D/'work2-secondary-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS SECONDARY complete',len(d['sector_certificates']),'QP',len(solved),flush=True)
