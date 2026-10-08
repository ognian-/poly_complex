from sage.all import *
from itertools import product,permutations
from math import factorial
import theory359_periods as p
import json
K=CyclotomicField(3);z=K.gen();eta=-z**2;Tcoef=z-z**2
raw=json.load(open('campaign-code/theory360/period-hodge/generic-phase-probe.json'))
coeff={tuple(i['origin']):i['coefficient'] for i in raw['attachment_coefficients']}
# A monomial (K coefficient,power Gamma(1/3),power Gamma(2/3)).
def mul(x,y):return (x[0]*y[0],x[1]+y[1],x[2]+y[2])
def inv(x):return (1/x[0],-x[1],-x[2])
def gamma_third(n):
 # Gamma(n/3), except its nonpositive integer poles.
 q,r=divmod(n,3)
 if not r:
  if q<=0:return None
  return (K(factorial(q-1)),0,0)
 c=K(1)
 if q>=0:
  for j in range(q):c*=QQ(r)/3+j
 else:
  for j in range(q,0):c/=QQ(r)/3+j
 return (c,int(r==1),int(r==2))
def J(n):
 if n%3:return mul((z**n-1,0,0),gamma_third(n))
 q=n//3
 if q>0:return (K(0),0,0)
 return (Tcoef*K((-1)**(-q))/factorial(-q),1,1)
def P(a,b):
 den=gamma_third(a+b)
 if den is None:return(K(0),0,0)
 return mul(mul((-1,0,0),mul(J(a),J(b))),inv(den))
def period(a,perm):
 aa=[a[j] for j in perm];r=mul(mul(P(aa[1],sum(aa[2:])),P(aa[2],sum(aa[3:]))),P(aa[3],aa[4]))
 return mul((-K(p.permutation_sign(perm))*eta**sum(aa[1:])/81,0,0),r)
def fourier(a,perm):
 s=K(0)
 for v,c in coeff.items():
  vv=p.transform_origin(v,perm)
  s+=p.permutation_sign(perm)*c*z**sum(a[i]*(vv[i-1]+1) for i in range(1,5))
 return s
rows=[];fails=[];checks=0
for aa in product(range(3),repeat=4):
 if not any(aa):continue
 a=(3-sum(aa),)+aa;normal=None;nonzero=0
 for perm in permutations(range(5)):
  per=period(a,perm);f=fourier(a,perm);checks+=1
  if bool(per[0])!=bool(f):fails.append({'a':a,'perm':perm,'failure':'zero mismatch','period':str(per),'fourier':str(f)});continue
  if not f:continue
  c=(per[0]/f,per[1],per[2]);nonzero+=1
  if normal is None:normal=c
  elif c!=normal:fails.append({'a':a,'perm':perm,'failure':'ratio mismatch','normal':str(normal),'new':str(c)})
 rows.append({'character':list(aa),'homogeneous_exponents':list(a),'nonzero_permutations':nonzero,'normalization':{'coefficient':str(normal[0]),'Gamma1_power':normal[1],'Gamma2_power':normal[2]} if normal else None})
out={'checks':checks,'failures':fails,'row_count':len(rows),'rows':rows,'first_origin':'fresh analytic continuation of three literal commutator integrals; no new source required'}
open('campaign-code/theory360/period-hodge/analytic-period-probe.json','w').write(json.dumps(out,indent=2)+'\n')
print(json.dumps({'checks':checks,'failures':fails[:8],'failure_count':len(fails),'nonzero_rows':sum(bool(r['normalization'])for r in rows)},indent=2))
