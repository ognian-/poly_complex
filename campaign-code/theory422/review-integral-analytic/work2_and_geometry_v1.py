from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':str(D/'work2_and_geometry_v1.py')};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k] for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
z=json.load(open('campaign-code/theory422/integral-history/work2-next-dual-v1.json'))
P=PolynomialRing(QQ,'s');s=P.gen();u=vector(P,[P(v) for v in z['scaled324']]);R=P(z['radius']);period=vector(P,[P(v) for v in z['full85_periods']]);n=vector(ZZ,z['integer_periods'])
lo,hi=map(QQ,z['globally_certified_interval']);lam=vector(P,[P(v) for v in z['multipliers']]);grad=2*u+B.T*lam
active=dict(z['active_bounds']);free=[i for i in range(324) if i not in active]
assert A*vector(P,[u[i]*w[i] for i in range(324)])==period-n
assert all(grad[i]==0 for i in free)
assert all(min((R-u[i])(lo),(R-u[i])(hi),(R+u[i])(lo),(R+u[i])(hi))>=0 for i in range(324))
assert all(max((sg*grad[i])(lo),(sg*grad[i])(hi))<=0 for i,sg in active.items())
assert u[111]==R and 54 in free and u[54](hi)==R(hi)
for row in z['all_sector_duals']:
    y=vector(QQ,row['dual']);nn=vector(ZZ,row['integer_periods']);g=y*(period-nn)-R
    assert g==P(row['gap']) and min(g(lo),g(hi))>=0
    assert sum(abs(v)*w[i] for i,v in enumerate(A.T*y))<=1
for row in z['all80_secondary_gaps']:
    g=P(row['gap']);assert g.degree()<=2 and g[2]<=0 and min(g(lo),g(hi))>0
# Check new chamber at two interior rational parameters, beyond endpoint-only summaries.
for st in [(2*lo+hi)/3,(lo+3*hi)/4]:
    assert all(abs(v(st))<=R(st) for v in u)
out={'schema':'Theory422IndependentWork2Geometry-v1','work2':{'all85_equations':True,'all81_supports':len(z['all_sector_duals']),'all80_gaps_concave_and_positive':len(z['all80_secondary_gaps']),'new_event':[54,1],'identically_saturated':111,'changed_interior_parameters':2}}
# Independently reconstruct geometric maps, on new non-torsion points.
K=QQbar;E=EllipticCurve(K,[-1,0]);ii=K.zeta(4)
x=(1+K(3).sqrt()*QQ(2)/3).sqrt();P3=E(x,(x**3-x).sqrt());assert 3*P3==E(0);P3.set_order(3);phi=E.isogeny(P3);F=phi.codomain()
def cm(T):return E(0) if T.is_zero() else E(-T[0],ii*T[1])
T3=phi(cm(P3));assert 3*T3==F(0) and T3!=F(0);T3.set_order(3);et=F.isogeny(T3)
def dual(T):
    U=et(T);return E(0) if U.is_zero() else E(U[0]/9,U[1]/27)
def mu(T):return phi(cm(dual(T)))
x=1+K(2).sqrt();P4=E(x,-(x**3-x).sqrt());R4=-phi(P4);S4=phi(cm(P4));T2=2*R4+2*S4;assert 2*T2==F(0) and T2!=F(0);T2.set_order(2);eta=F.isogeny(T2)
assert mu(R4)==S4 and mu(S4)==-R4
H=[a*R4+b*S4 for a in range(4) for b in range(4) if (a-b)%2==0]
def fn(U,V):return eta(2*U),V-mu(U)
for x,y in [(5,7),(6,11)]:
    U=phi(E(K(x),(K(x)**3-x).sqrt()));V=phi(E(K(y),(K(y)**3-y).sqrt()))
    assert all(fn(U+T,V+mu(T))==fn(U,V) for T in H)
    assert mu(mu(U))==-9*U and dual(phi(E(K(x),(K(x)**3-x).sqrt())))==3*E(K(x),(K(x)**3-x).sqrt())
out['central_geometry']={'changed_non_torsion_pairs':2,'translations_per_pair':8,'mu_square_and_duality':True,'field':'QQbar; no rational descent'}
out['status']='PASS';out['automatic_promotions']=0
(D/'work2-geometry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent full Work2 certificate and changed geometric map points',flush=True)
