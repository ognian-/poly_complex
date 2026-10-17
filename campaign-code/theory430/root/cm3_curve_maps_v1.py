"""Literal original lattice -> actual C15 elliptic factor, with geometric cycle marks."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def rows(M):return [[str(x)for x in r]for r in M.rows()]
source=D/'cm-carrier-probe-output-v1.json';data=json.loads(source.read_bytes());U=matrix(ZZ,data['CM3']['inverse'])
E15=matrix(ZZ,14,14,lambda i,j:1 if j==i+1 else -1 if i==j+1 else 0)
E3=matrix(ZZ,[[0,1],[-1,0]])
tau=zero_matrix(ZZ,14)
for i in range(13):tau[i+1,i]=1
tau.set_column(13,vector(ZZ,[-1]*14))
rho=matrix(ZZ,[[0,-1],[1,-1]])
P=matrix(ZZ,2,14,lambda i,j:([1,0]if j%3==0 else [0,1]if j%3==1 else [-1,-1])[i])
T=E15.inverse()*P.T*E3
assert E15.det()==1 and tau**15==identity_matrix(ZZ,14) and tau.T*E15*tau==E15
assert P*tau==rho*P and P*T==5*identity_matrix(ZZ,2)
assert T*P==sum([tau**(3*j)for j in range(5)],zero_matrix(ZZ,14))
assert T.T*E15*T==5*E3
assert all(x in ZZ for x in T.list()) and T.smith_form()[0].diagonal()==[1,1]
N=matrix(ZZ,[[0,1],[-1,0]])
models=[]
EC=EllipticCurve(QQ,[0,0,0,0,-1])
for i,m in [(0,1),(1,2),(0,-3)]:
    A=m*N*U[2*i:2*i+2,:];M=T*A
    assert M.rank()==2 and P*M==5*A and tau**3*M==M
    models.append(dict(projection=i,multiple=m,original_H1_to_E3=rows(A),original_H1_to_C15_Jacobian=rows(M),cohomology_pullback=rows(M.T),norm_composition=rows(P*M),projector_fixed=True,primitive_CM15_component_zero=True))
R=PolynomialRing(QQ,names=('x','y','u','v'));x,y,u,v=R.gens()
graph=R.ideal([y*y-x**3+1,v*v-u**15+1,x-u**5,y-v])
assert graph.dimension()==1 and graph.reduce(v*v-u**15+1)==0
assert graph==R.ideal([x-u**5,y-v,v*v-u**15+1])
# Affine graph of f, plus free E factor, is a divisor on A x C15;
# projective closure is the graph-pullback of a proper curve morphism.
jpoly=PolynomialRing(QQ,'j');j=jpoly.gen();h=j*j-37018076625*j+153173312762625
K=NumberField(h,'jj');jj=K.gen();k=jj/(jj-1728);E60=EllipticCurve(K,[-3*k,-2*k])
assert E60.j_invariant()==jj and E60.discriminant()!=0
out=dict(schema='Theory430CM3ActualCurveMaps-v1',status='EXACT-COMPUTATION-PENDING-GEOMETRIC-REVIEW',input=dict(path=str(source.relative_to(ROOT)),bytes=source.stat().st_size,sha256=hashlib.sha256(source.read_bytes()).hexdigest()),curves=dict(C15='v^2=u^15-1',C3='y^2=x^3-1',map='(u,v)->(u^5,v)',degree=5,branch_points=['u=0,v=i','u=0,v=-i','infinity'],ramification_index_each=5,genus=[7,1]),cycle_mark='gamma_i=tau^i gamma0 on successive unit-circle branch arcs, gamma14=-sum(gamma0..13); delta0,delta1 analogous C3 arcs',intersection_C15=rows(E15),deck_rotation=rows(tau),curve_pushforward=rows(P),curve_transfer=rows(T),transfer_is_primitive=True,transfer_cup_scale=5,elliptic_projector='(1/5)*sum(tau^(3j),j=0..4)',period_mark_change=rows(N),period_mark_guard='N requires the separately proved positively phased unit-arc period delta0=Omega*omega,delta1=-Omega; algebra alone does not choose branches.',maps=models,affine_graph_generators=[str(z)for z in graph.groebner_basis()],CM60_model=dict(field_polynomial=str(h),a4=str(E60.a4()),a6=str(E60.a6()),j=str(E60.j_invariant()),embedding='Choose large real root j>10^10 to match tau=i*sqrt(15); this analytic identification is separately justified.'),guards=['New literal chosen CM3 complex structure, not an arbitrary original benchmark marking.','Nonzero H1 maps land in C15 elliptic factor; primitive simple CM15 fourfold remains excluded.','E60 product is doubled compact original lattice with new complex structure, not original punctured product.'],automatic_promotions=0,root_adjudicated=False)
(D/'cm3-curve-maps-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],maps=len(models),rank=2,transfer_scale=5,transfer_primitive=True)))
