from sage.all import *
from pathlib import Path
from itertools import product
import json,time
D=Path(__file__).resolve().parent;R=D.parents[2];H=D.parent/'integral-history';start=time.time()
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,ids=[ns[k]for k in ('A','Ar','rows')];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);GG=(B*B.transpose()).inverse();P=PolynomialRing(QQ,'s');s=P.gen()
z=json.loads((H/'work2-next-v1.json').read_text());lo,hi=map(QQ,z['globally_certified_interval']);u=vector(P,list(map(P,z['scaled324'])));period=vector(P,list(map(P,z['full85_periods'])));nn=vector(ZZ,z['integer_periods']);rad=P(z['radius']);lam=vector(P,list(map(P,z['multipliers'])));act=dict(z['active_bounds']);grad=2*u+B.transpose()*lam
assert A*diagonal_matrix(w)*u==period-nn
for k in range(324):
 assert all(abs(u[k](q))<=rad(q)for q in (lo,hi))
 if k in act:assert all(act[k]*grad[k](q)<=0 for q in (lo,hi))
 else:assert grad[k]==0
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*rad)(lo),(period[i]-norms[i]*rad)(hi))),floor(max((period[i]+norms[i]*rad)(lo),(period[i]+norms[i]*rad)(hi)))+1)for i in range(85)]
sectors={tuple(n)for n in product(*boxes)if sum(n[:81])==0};assert sectors=={tuple(c['integer_periods'])for c in z['all_sector_duals']}
mins=[]
for cert in z['all_sector_duals']:
 n=vector(ZZ,cert['integer_periods']);y=vector(QQ,list(map(QQ,cert['dual'])));assert sum(abs(v)*w[i]for i,v in enumerate(A.transpose()*y))<=1
 gap=y*(period-n)-rad;assert min(gap(lo),gap(hi))>=0
 if n==nn:continue
 rr=vector(P,[period[i]-n[i]for i in ids]);g=rr*GG*rr-u*u;candidates=[lo,hi]
 if g.degree()==2 and g[2]>0 and lo<-g[1]/(2*g[2])<hi:candidates.append(-g[1]/(2*g[2]))
 m=min(g(q)for q in candidates);assert m>0;mins.append(m)
z2=json.loads((H/'work2-transverse-output-v1.json').read_text());u2=vector(QQ,list(map(QQ,z2['scaled324'])));p2=vector(QQ,list(map(QQ,z2['full85_periods'])));n2=vector(ZZ,z2['integer_periods']);r2=QQ(z2['radius']);l2=vector(QQ,list(map(QQ,z2['multipliers'])));g2=2*u2+B.transpose()*l2;a2=dict(z2['active_bounds'])
assert A*diagonal_matrix(w)*u2==p2-n2 and max(map(abs,u2))==r2
assert all(g2[i]==0 if i not in a2 else a2[i]*g2[i]<=0 for i in range(324))
for c in z2['sector_certificates']:
 n=vector(ZZ,c['integer_periods']);y=vector(QQ,list(map(QQ,c['primary_dual'])));assert sum(abs(v)*w[i]for i,v in enumerate(A.transpose()*y))<=1 and y*(p2-n)>=r2
 if n!=n2:
  rr=vector(QQ,[p2[i]-n[i]for i in ids]);assert rr*GG*rr-u2*u2>0
out=dict(status='PASS',ray_full85_equations=True,ray_full324_KKT=True,complete_ray_sector_enumeration=len(sectors),independent_positive_secondary_gaps=len(mins),minimum_gap=str(min(mins)),transverse_full85_and_KKT=True,transverse_sector_checks=len(z2['sector_certificates']),seconds=time.time()-start,automatic_promotions=0)
(D/'independent-work2-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent Work2',time.time()-start)
