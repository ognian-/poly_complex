from sage.all import *
from pathlib import Path
from itertools import product
import json,sys
OUT=Path(__file__).parent
results={}
def save(k,v):
    results[k]=v;(OUT/'remaining-output-v1.json').write_text(json.dumps(results,indent=2,default=str)+'\n');print('PASS',k,flush=True)
sys.path.insert(0,str(Path('apoly').resolve()))
import theory348_integral as C
cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
A=matrix(QQ,[[c.get(i,0)for i in range(324)]for c in cycles]);rows=A.T.pivots();Ar=A.matrix_from_rows(rows)
P=PolynomialRing(QQ,'s');s=P.gen();d=json.load(open('campaign-code/theory420/integral-history/work2-next-dual-v1.json'))
u=vector(P,d['scaled324']);period=vector(P,d['full85_periods']);n=vector(ZZ,d['integer_periods']);R=P(d['radius']);w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)])
lo,hi=map(QQ,d['globally_certified_interval']);act=dict(d['active_bounds']);lm=vector(P,d['multipliers']);grad=2*u+diagonal_matrix(w)*Ar.T*lm
assert A*vector(P,[u[j]*w[j]for j in range(324)])==period-n
for j in range(324):
    assert all(abs(u[j](t))<=R(t)for t in [lo,hi])
    if j in act:assert all(act[j]*grad[j](t)<=0 for t in [lo,hi])
    else:assert grad[j]==0
assert u[127](hi)==-R(hi) and u[111]==R
supports={tuple(row['integer_periods']):row for row in d['all_sector_duals']}
norm=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
box=[range(ceil(min((period[i]-norm[i]*R)(lo),(period[i]-norm[i]*R)(hi))),floor(max((period[i]+norm[i]*R)(lo),(period[i]+norm[i]*R)(hi)))+1)for i in range(85)]
allsectors=set(tuple(v)for v in product(*box)if sum(v[:81])==0);assert set(supports)==allsectors and len(allsectors)==81
for nn,row in supports.items():
    y=vector(QQ,row['dual']);gap=y*(period-vector(ZZ,nn))-R
    assert sum(abs(z)*w[j]for j,z in enumerate(A.T*y))<=1
    assert all(gap(t)>=0 for t in [lo,hi])
minima=[];interior=0
for row in d['all80_secondary_gaps']:
    g=P(row['gap']);points=[lo,hi]
    if g.degree()==2 and g[2]>0:
        critical=-g[1]/(2*g[2])
        if lo<critical<hi:points.append(critical);interior+=1
    mn=min(g(t)for t in points);assert mn>0;minima.append(mn)
save('work2',dict(all85_constraints=True,all324_primal_and_KKT=True,all81_integer_sectors=True,all80_secondary_polynomials_positive=True,interior_quadratic_minima_checked=interior,next_event=[127,-1],persistent_active=[111,1],exact_interval=list(map(str,[lo,hi])),scope='One prescribed phase line and weights; no full84parameter fan.'))

# Reconstruct curl from momentum components rather than importing the author's operator.
import sympy as S
r,y,t=S.symbols('r y t',positive=True)
loc={'r':r,'y':y,'t':t}
for name in ['D','a0','a2','a3','b0','b2','b3','c0','c2','c3']:loc[name]=S.Function(name)
p=json.load(open('campaign-code/theory420/integral-history/physical-full-quadratic-v1.json'))
Ds=loc['D'](t);As=loc['a0'](t)+loc['a2'](t)*r**2+loc['a3'](t)*r**3
Bs=S.sympify(p['B'],locals=loc);Cs=S.sympify(p['C'],locals=loc)
psi=Ds*y**3+As*y**2+Bs*y+Cs
ur=S.diff(psi,y)/r;uy=-S.diff(psi,r)/r
pr=r*(S.diff(ur,t)+ur*S.diff(ur,r)+uy*S.diff(ur,y))-S.diff(r*S.diff(ur,r),r)-r*S.diff(ur,y,2)
py=r*(S.diff(uy,t)+ur*S.diff(uy,r)+uy*S.diff(uy,y))-S.diff(r*S.diff(uy,r),r)-r*S.diff(uy,y,2)-(r-1)
curl=S.Poly(S.expand(S.diff(py,r)-S.diff(pr,y)),y)
assert S.simplify(curl.coeff_monomial(y**3))==0 and S.simplify(curl.coeff_monomial(y**2))==0
assert S.simplify(curl.coeff_monomial(y**4))==0
q1=S.expand(curl.coeff_monomial(y));assert S.simplify(q1.coeff(S.log(r),2))==144*Ds**2
assert S.Poly(Cs,S.log(r)).degree()<=1
save('physical',dict(independent_momentum_curl=True,q4_q3_q2_identically_zero=True,q1_log_squared_coefficient='144D(t)^2',C_log_degree_at_most=1,scope='All a0,a2,a3 on the r-constant nonzero leading cubic branch; no unrestricted flow nonexistence.'))
