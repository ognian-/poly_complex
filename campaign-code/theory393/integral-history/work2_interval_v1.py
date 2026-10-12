from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
import json,gzip
from sage.all import matrix,vector,QQ,PolynomialRing
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,cochain,cycles=ns['A'],ns['cochain'],ns['cycles'];w=[QQ(1)+QQ(i%3)/5 for i in range(324)]
r355=json.load(gzip.open(D/'work2-primary-wall-355-v1.json.gz','rt'));rw=json.load(gzip.open(D/'work2-primary-wall-3200_9-v1.json.gz','rt'));r356=json.load(gzip.open(D/'work2-primary-wall-356-v1.json.gz','rt'));r1157=json.load(gzip.open(D/'work2-primary-t1157-v1.json.gz','rt'));wall=QQ(3200)/9
P=PolynomialRing(QQ,'t');t=P.gen();pa=vector(QQ,r355['periods']);pb=vector(QQ,r356['periods']);period=vector(P,pa)+(t-355)*vector(P,pb-pa);Rold=P(QQ(363)/6550)+t/2620000;Rnew=(54800-t)/980000
norms=[sum(abs(v)*w[i]for i,v in c.items())for c in cycles];pends=[[p(q)for p in period]for q in[355,1157]];boxes=[list(range(ceil(min(pends[0][i],pends[1][i])-norms[i]/18),floor(max(pends[0][i],pends[1][i])+norms[i]/18)+1))for i in range(85)];variable=[i for i,b in enumerate(boxes)if len(b)>1];candidates=[]
for vals in product(*[boxes[i]for i in variable]):
 n=[b[0]for b in boxes]
 for i,a in zip(variable,vals):n[i]=a
 if sum(n[:81])==0:candidates.append(n)
duals={tuple(z['dual']) for r in[r355,rw,r356,r1157]for z in r['solved_sectors']};ys=[vector(QQ,y)for y in sorted(duals)]
for y in ys:assert sum(abs(v)*w[i]for i,v in enumerate(A.transpose()*y))<=1
proof=[];bad=[]
def covered(n,l,h,R):
 spans=[]
 for ix,y in enumerate(ys):
  p=sum((period[i]-n[i])*y[i]for i in range(85))-R;a=p[0];b=p[1]
  if not b:
   if a>=0:spans.append((l,h,ix,str(p)))
  elif b>0:
   lo=max(l,-a/b)
   if lo<=h:spans.append((lo,h,ix,str(p)))
  else:
   hi=min(h,-a/b)
   if hi>=l:spans.append((l,hi,ix,str(p)))
 spans.sort();end=l;used=[]
 for lo,hi,ix,p in spans:
  if lo>end:break
  if hi>end or not used:used.append([str(lo),str(hi),ix,p]);end=max(end,hi)
  if end>=h:return used
 return None
for n in candidates:
 a=covered(n,QQ(355),wall,Rold);b=covered(n,wall,QQ(1157),Rnew)
 if a is None or b is None:bad.append(n)
 else:proof.append(dict(integer_periods=n,old_segment_duals=a,new_segment_duals=b))
assert not bad, f'uncovered sectors {len(bad)}'
# Feasible interpolation for all old and new minimizers, preserving each literal integer period.
def minset(r):return {tuple(z['integer_periods']):z for z in r['solved_sectors']if QQ(z['radius'])==QQ(r['feasible_radius'])}
left,at,right,last=[minset(r)for r in[r355,rw,r356,r1157]];assert set(left)|set(right)==set(at)and not set(left)&set(right)and set(right)==set(last)
for family,a,b,l,h,R in[(left,r355,rw,355,wall,Rold),(right,rw,r1157,wall,1157,Rnew)]:
 aa={tuple(z['integer_periods']):z for z in a['solved_sectors']};bb={tuple(z['integer_periods']):z for z in b['solved_sectors']}
 for n in family:
  av=vector(QQ,324,dict((i,QQ(v))for i,v in aa[n]['primal']));bv=vector(QQ,324,dict((i,QQ(v))for i,v in bb[n]['primal']));assert A*av==vector(QQ,[p(l)-n[i]for i,p in enumerate(period)]) and A*bv==vector(QQ,[p(h)-n[i]for i,p in enumerate(period)]);assert all(abs(v)<=w[i]*R(l)for i,v in enumerate(av))and all(abs(v)<=w[i]*R(h)for i,v in enumerate(bv))
# New ordered complete-coordinate Gram at both actual upper-face neighbourhood samples.
m=json.load(gzip.open(D/'work2-pivot-samples-v1.json.gz','rt'));old=json.load(open('campaign-code/theory392/integral-history/work2-after163-v1.json'));uold=vector(P,[P(v)for v in old['new_u']]);grams=[]
for r in m['points']:
 q=r['t'];u=vector(QQ,r['sector_metrics'][r['best_indices'][0]]['scaled_minimizer']);v=vector(QQ,[p(q)for p in uold]);G=matrix(QQ,[[u*u,u*v],[v*u,v*v]]);assert G.det()>0;grams.append(dict(t=q,ordered_vectors=['actual_global_secondary_winner','inherited_fixedface_continuation'],full_Gram=list(map(lambda r:list(map(str,r)),G.rows())),Cayley_Menger=str(-4*G.det()),old_fixedface_feasible=q<QQ(old['new_fixedface_right']),old_fixedface_global=False))
o=dict(schema='Theory393Work2GlobalInterval-v1',tests=[1,55],interval=['355','1157'],wall=str(wall),wall_radius='1/18',radii={'left':str(Rold),'right':str(Rnew)},old_sector_count=len(left),wall_sector_count=len(at),new_sector_count=len(right),union_box_candidates=len(candidates),integer_boxes=boxes,dual_vectors=[list(map(str,y))for y in ys],all_sector_lower_bound_cover=proof,feasible_all_sector_interpolation=True,global_proof='Every competitor with radius<=1/18 inthisparameterinterval mustlieinthestored integerboxes and starbalance. Foreveryone, exactunitdual inequalities coverbothparametersegments and proveR>=thepiecewiseaffine radius. Each105/81 winningsectorhasliteralendpointprimalcertificates whoseaffineinterpolation attainsRthroughoutitssegment. Thereforethepiecewise radius isgloballycorrecton[355,1157], independentlyoffixed-faceKKT.',scope='This certifiesradiusandthelisted105/81 feasible minimizingsectorfamilies throughout. Completenessofminimizersectors atinteriorparameters otherthanthesaved samples requiresstrictdual exclusion; no unprovedfullmetricphaseclassification isclaimed.',complete_ordered_Gram_samples=grams,upper271_qualification='Theprevious fixed-face continuationisretained exactly; its271hit isNOTaglobalphaseevent. Globalprimaryfamilyhasalreadychangedat3200/9.',full85_95='All85 nativeperiodrows retained. No absent95geometricattachmentis inferredfromthetwo-vectorGram.',automatic_promotions=0)
(D/'work2-global-interval-v1.json.gz').write_bytes(gzip.compress(json.dumps(o,sort_keys=True).encode(),mtime=0));print('global interval',len(candidates),'duals',len(ys),'105/186/81',len(grams))
