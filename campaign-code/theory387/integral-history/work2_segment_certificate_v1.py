"""Exact whole-interval LP/QP certificate from independently checked endpoint witnesses."""
from pathlib import Path
from fractions import Fraction as Q
import json,gzip,time
from sage.all import matrix,vector,QQ,PolynomialRing
D=Path(__file__).resolve().parent
ns={'__file__':__file__};s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();exec(s[:s.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in('A','Ar','rows')];w=[QQ(1)+QQ(i%3)/5 for i in range(324)];B=Ar*matrix.diagonal(QQ,w)
p=json.load(gzip.open(D/'work2-segment-samples-v1.json.gz','rt'))['points'];assert len(p)==3
wall=p[1];wm={tuple(z['integer_periods']):z for z in wall['sector_metrics']};wp=vector(QQ,wall['radius']['periods']);Rw=QQ(wall['radius']['feasible_radius'])
ring=PolynomialRing(QQ,'s');s=ring.gen()
def affine(v0,v1):return [ring(x)+(y-x)*s for x,y in zip(v0,v1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def qminimum(q):
 vals=[(QQ(0),q(0)),(QQ(1),q(1))]
 if q.degree()==2 and q[2]>0:
  v=-q[1]/(2*q[2])
  if 0<v<1:vals.append((v,q(v)))
 return min(vals,key=lambda z:z[1])
out=[]
for point in (p[0],p[2]):
 ep=vector(QQ,point['radius']['periods']);Re=QQ(point['radius']['feasible_radius']);ev={tuple(z['integer_periods']):z for z in point['sector_metrics']};rr=ring(Re)+(Rw-Re)*s
 # Every possible integer box entry on the affine half-segment occurs in the
 # union endpoint intervals; enumerate and retain its only period relation.
 boxes=[]
 for i,c in enumerate(ns['cycles']):
  norm=sum(abs(v)*w[j]for j,v in c.items());lo=min(ep[i]-Re*norm,wp[i]-Rw*norm);hi=max(ep[i]+Re*norm,wp[i]+Rw*norm)
  boxes.append(list(range(int(lo.ceil()),int(hi.floor())+1)))
 from itertools import product
 candidates=[z for z in product(*boxes)if sum(z[:81])==0]
 radiusproof=[];unresolved=[]
 duals=[]
 for record in point['radius']['solved_sectors']+wall['radius']['solved_sectors']:
  lam=tuple(QQ(v)for v in record['dual'])
  if lam not in duals:duals.append(lam)
 for n in candidates:
  r0=ep-vector(QQ,n);r1=wp-vector(QQ,n);certs=[]
  for lam in duals:
   cyc=vector(QQ,lam)*A;norm=sum(abs(v)*ww for v,ww in zip(cyc,w));assert norm<=1
   v0=dot(lam,r0)-Re;v1=dot(lam,r1)-Rw
   if v0>=0 and v1>=0:certs.append((v0,v1,lam))
  strict=next((z for z in certs if z[0]>0 or z[1]>0),None)
  chosen=strict or (certs[0]if certs else None)
  if chosen is None:unresolved.append(n);continue
  v0,v1,lam=chosen;admitted=n in ev
  assert admitted==(strict is None), (point['t'],n,v0,v1,admitted)
  radiusproof.append(dict(integer_periods=n,dual=list(map(str,lam)),excess_at_endpoint=str(v0),excess_at_wall=str(v1),minimax_on_open_half=admitted))
 assert not unresolved
 best=point['best_indices'][0];wn=tuple(point['sector_metrics'][best]['integer_periods']);win0=ev[wn];win1=wm[wn]
 u0=vector(QQ,win0['scaled_minimizer']);u1=vector(QQ,win1['scaled_minimizer']);wu=affine(u0,u1);upper=dot(wu,wu)
 proofs=[];fail=[]
 for n,z0 in ev.items():
  z1=wm[n];v0=vector(QQ,z0['scaled_minimizer']);v1=vector(QQ,z1['scaled_minimizer']);l0=vector(QQ,z0['equality_multipliers']);l1=vector(QQ,z1['equality_multipliers']);mu0=-2*v0-B.transpose()*l0;mu1=-2*v1-B.transpose()*l1
  # Interpolate nonnegative upper/lower multipliers separately: l1 bound remains valid even if a sign changes.
  ll=affine(l0,l1);mu=affine(mu0,mu1);penalty=sum(abs(x)+(abs(y)-abs(x))*s for x,y in zip(mu0,mu1));bp=affine([ep[i]-n[i]for i in rows],[wp[i]-n[i]for i in rows]);qv=[sum(B[j,i]*ll[j]for j in range(B.nrows()))+mu[i]for i in range(324)]
  lower=-dot(qv,qv)/4-dot(ll,bp)-rr*penalty
  assert lower(0)==QQ(z0['energy'])and lower(1)==QQ(z1['energy'])
  diff=lower-upper;arg,val=qminimum(diff)
  if n==wn:
   exact=(diff==0);assert exact
  elif val<=0:fail.append(dict(integer_periods=n,difference=str(diff),minimum=str(val),argmin=str(arg)))
  proofs.append(dict(integer_periods=n,dual_energy_lower_polynomial=str(lower),winner_gap_polynomial=str(diff),exact_minimum=str(val),argmin=str(arg),strictly_positive_except_same_sector=n==wn or val>0))
 assert not fail,fail
 out.append(dict(endpoint_t=point['t'],parameter='t=endpoint_t*(1-s), 0<=s<=1',radius_polynomial=str(rr),boxes=boxes,candidate_count=len(candidates),admitted_open_half=len(ev),all_radius_duals=radiusproof,winner_integer_periods=wn,winner_scaled_affine_coefficients=[[str(u0[i]),str(u1[i]-u0[i])]for i in range(324)],winner_energy_polynomial=str(upper),all_metric_lower_certificates=proofs,all_interval_comparisons_exact=True,wall_winner_is_half_limit=wn==tuple(wall['sector_metrics'][wall['best_indices'][0]]['integer_periods'])))
 print('half',point['t'],'candidates',len(candidates),'admitted',len(ev),'metric certified',len(proofs),flush=True)
result=dict(schema='Theory387Work2WholeSegmentCertificate-v1',halves=out,wall_global_winner=wall['sector_metrics'][wall['best_indices'][0]],wall_minimax_sectors=len(wm),metric='sum(r_i/w_i)^2 with w_i=1+(i mod3)/5',guards=['All324cochain coordinates,85period rows,exact integer sectors retained.','Half-segment endpoints at wall admit additional sectors; compare wall separately.','This metric-minimizing representative need not equal its harmonic period representative.'],automatic_promotions=0)
(D/'work2-segment-certificate-v1.json.gz').write_bytes(gzip.compress(json.dumps(result,default=int).encode(),mtime=0))
