from sage.all import *
from pathlib import Path
from itertools import product
import json,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R);O=R/'campaign-code/theory432/integral-history'
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);G=(B*B.T).inverse();P=PolynomialRing(QQ,'s');s=P.gen()
base=json.load(open(D/'work2-successor-output-v1.json'));reg=base;period=vector(P,json.load(open(O/'work2-wall-output-v2.json'))['full85_periods']);r=QQ(base['radius']);lo=QQ(reg['interval'][0]);hi=QQ(31)/50;E=P(reg['energy']);nn=vector(ZZ,base['integer_periods']);u=vector(P,reg['scaled324'])
assert A*vector(P,[w[i]*u[i]for i in range(324)])==period-nn
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[range(ceil(min((period[i]-norms[i]*r)(lo),(period[i]-norms[i]*r)(hi))),floor(max((period[i]+norms[i]*r)(lo),(period[i]+norms[i]*r)(hi)))+1)for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0]
old=json.load(open(O/'work2-successor-output-v1.json'));pool=list({tuple(z['dual']):vector(QQ,z['dual'])for z in old['sector_certificates']}.values());cert=[];bad=[]
for n in sectors:
 n=vector(ZZ,n)
 if n==nn:continue
 y=next((q for q in pool if min((q*(period-n)-r)(lo),(q*(period-n)-r)(hi))>=0),None)
 if y is None:bad.append(dict(integer_periods=list(n),reason='No inherited dual separates over entire extended interval'));continue
 gap=y*(period-n)-r
 if min(gap(lo),gap(hi))>0:cert.append(dict(integer_periods=list(n),kind='primary',dual=list(map(str,y)),gap=str(gap)));continue
 rr=vector(P,[period[i]-n[i]for i in rows]);eg=rr*G*rr-E;pts=[lo,hi]
 if eg.degree()==2 and eg[2]>0 and lo<-eg[1]/(2*eg[2])<hi:pts.append(-eg[1]/(2*eg[2]))
 em=min(eg(t)for t in pts)
 if em<=0:bad.append(dict(integer_periods=list(n),reason='Unconstrained energy bound insufficient',gap=str(eg),minimum=str(em)));continue
 cert.append(dict(integer_periods=list(n),kind='secondary',primary_dual=list(map(str,y)),primary_gap=str(gap),energy_gap=str(eg),minimum=str(em)))
active={i:sg for i,sg in reg['active_bounds']};at=[dict(coordinate=i,sign=sg)for i in range(324)if i not in active for sg in[-1,1]if u[i](hi)==sg*r]
out=dict(schema='Theory434Work2GlobalSuccessor-v1',status='PASS'if not bad else'PARTIAL',interval=list(map(str,[lo,hi])),upper_approx=float(hi),sector_count=len(sectors),complete_primary_and_secondary_certificates=cert,unresolved=bad,newly_saturated_coordinates=at,global_lexicographic_winner=not bad,upper_wall_is_active_set_boundary=False, chosen_validation_cap='31/50, strictly before own-sector next wall',guard='No global fan beyond this exact endpoint; incoming affine branch remains secondary optimal at the wall. New coordinate saturation and/or dual multiplier changes determine its next continuation.',automatic_promotions=0)
(D/'work2-global-successor-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS'if not bad else'PARTIAL','later',float(hi),'sectors',len(sectors),'bad',len(bad),'newbounds',at,flush=True)
