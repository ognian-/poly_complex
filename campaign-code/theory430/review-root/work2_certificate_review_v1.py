"""Independently verify stored exact Work2 certificate, without rerunning its LP search."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory386/integral-history/work2_metric_v1.py')};exec(src[:src.index('out=[]')],ns)
A=ns['A'];rr=ns['rows'];Ar=A.matrix_from_rows(rr);w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
x=json.loads((R/'campaign-code/theory430/integral-history/work2-global-v2.json').read_bytes());PR=PolynomialRing(QQ,'s');s=PR.gen();u=vector(PR,[PR(z)for z in x['scaled324']]);p=vector(PR,[PR(z)for z in x['full85_periods']]);rad=PR(x['radius']);n=vector(ZZ,x['integer_periods']);lo,hi=map(QQ,x['globally_certified_interval']);klo,khi=map(QQ,x['KKT_interval']);lam=vector(PR,[PR(z)for z in x['multipliers']]);active=dict(x['active_bounds']);checks=[]
def ck(name,cond):
 if not cond:raise AssertionError(name)
 checks.append(name)
ck('Intended certificate endpoint',hi==QQ(57)/100 and klo==lo and khi>=hi)
ck('All85 literal periods',A*diagonal_matrix(w)*u==p-n)
for endpoint in [lo,hi]:
 ck('All324 primal boxes at '+str(endpoint),all(abs(z(endpoint))<=rad(endpoint)for z in u))
 ck('At least one active box at '+str(endpoint),max(abs(z(endpoint))for z in u)==rad(endpoint))
grad=2*u+B.transpose()*lam
ck('KKT free stationarity',all(grad[i]==0 for i in range(324)if i not in active))
ck('KKT active signs full interval',all(sg*grad[i](a)<=0 for i,sg in active.items()for a in [lo,hi]))
ck('Displayed constrained energy',PR(x['energy'])==u*u)
# Reconstruct every admissible integer period box by exact endpoint extrema.
norm=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((p[i]-norm[i]*rad)(a)for a in [lo,hi])),floor(max((p[i]+norm[i]*rad)(a)for a in [lo,hi]))+1)for i in range(85)]
sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0};cs=x['all_sector_duals'];ck('All81 sectors exactly enumerated',len(sectors)==81 and sectors=={tuple(z['integer_periods'])for z in cs})
for i,z in enumerate(cs):
 v=vector(QQ,[QQ(a)for a in z['dual']]);f=v*(p-vector(ZZ,z['integer_periods']))-rad
 ck('Dual%d norm'%i,sum(abs(a)*w[j]for j,a in enumerate(A.transpose()*v))<=1)
 ck('Dual%d affine lower bound'%i,f==PR(z['gap']) and f(lo)>=0 and f(hi)>=0)
# Compute one inverse independently and reconstruct all80 secondary lower bounds.
Inv=(B*B.transpose()).inverse();E=u*u;gaprows=x['all80_secondary_gaps'];ck('80 secondary rows',len(gaprows)==80)
for k,z in enumerate(gaprows):
 zc=cs[z['index']];rhs=vector(PR,[p[i]-zc['integer_periods'][i]for i in rr]);f=rhs*Inv*rhs-E
 ck('Secondary%d polynomial'%k,f==PR(z['gap']))
 pts=[lo,hi]
 if f.degree()==2 and f[2]>0:
  c=-f[1]/(2*f[2])
  if lo<c<hi:pts.append(c)
 ck('Secondary%d strict global energy gap'%k,min(f(a)for a in pts)==QQ(z['exact_minimum']) and min(f(a)for a in pts)>0)
(D/'work2-certificate-review-output-v1.json').write_text(json.dumps(dict(schema='Theory430IndependentWork2Certificate-v1',status='PASS',checks=checks,check_count=len(checks),sectors=len(sectors),energy_gaps=len(gaprows),interval=[str(lo),str(hi)],method='Reconstruct literal inherited A; verify stored exact primal/dual/KKT and all finite-sector secondary certificates without relying on source optimizer output or rerunning LP discovery.',guard='Only named branch and fixed weights; endpoint0.57 is chosen certificate scope, not a wall.',automatic_promotions=0),indent=2)+'\n');print('PASS',len(checks),'Work2 certificate checks',flush=True)
