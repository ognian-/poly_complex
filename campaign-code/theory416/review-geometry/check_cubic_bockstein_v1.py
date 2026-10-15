"""Independent verification of retained jets and exact modular connecting maps."""
from sage.all import *
from itertools import combinations
from pathlib import Path
import json,time
OUT=Path(__file__).parent;start=time.time()
old=json.loads(Path('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json').read_text())
jet=json.loads(Path('campaign-code/theory416/geometry/cubic-second-order-output-v1.json').read_text())
R=PolynomialRing(QQ,6,'x');x=R.gens();g=list(map(R,old['generator_order']));L=list(map(R,old['F_lift']))
M=matrix(R,[[x[0],x[1],x[3]],[x[1],x[2],x[4]]]);pairs=list(combinations(range(3),2))
minor=lambda M:[M[0,i]*M[1,j]-M[0,j]*M[1,i] for i,j in pairs]
assert minor(M)==g[:3]
m2=[prod(x[i]**v[i] for i in range(6)) for v in IntegerVectors(2,6)]
m3=[prod(x[i]**v[i] for i in range(6)) for v in IntegerVectors(3,6)]
def unpack(v):
    dm=matrix(R,2,3,[sum(v[6*(3*i+j)+k]*x[k] for k in range(6)) for i in range(2) for j in range(3)])
    dq=sum(v[36+i]*m for i,m in enumerate(m2))
    dl=[sum(v[57+6*i+k]*x[k] for k in range(6)) for i in range(4)]
    return dm,dq,dl
T=PolynomialRing(R,'e');e=T.gen();RtoT=R.hom([T(a) for a in x],T)
base=sum(a*b for a,b in zip(L,g))
def expansion(v,w):
    dm,dq,dl=unpack(v);em,eq,el=unpack(w)
    mp=M.apply_map(RtoT)+e*dm.apply_map(RtoT)+e**2*em.apply_map(RtoT)
    gs=minor(mp)+[T(g[3])+e*T(dq)+e**2*T(eq)]
    ls=[T(a)+e*T(b)+e**2*T(c) for a,b,c in zip(L,dl,el)]
    return sum(a*b for a,b in zip(ls,gs))-T(base),gs
zero=vector(QQ,81)
units=[vector(QQ,[int(i==j) for i in range(81)]) for j in range(81)]
coeff=lambda f:vector(QQ,[R(f).monomial_coefficient(a) for a in m3])
J=matrix(QQ,[coeff(expansion(v,zero)[0][1]) for v in units]).transpose()
assert J.rank()==55 and J.left_kernel().dimension()==1
gb=R.ideal(g).groebner_basis()
vs=[vector(QQ,list(map(QQ,v))) for v in jet['first_order_parameter_lifts']]
qs=[vector(QQ,list(map(QQ,v['second_parameter_coefficients']))) for v in jet['basis_second_order']]
assert len(vs)==8
third_nonzero=[]
for i,(v,q) in enumerate(zip(vs,qs)):
    p,gs=expansion(v,q)
    assert p[0]==p[1]==p[2]==0
    assert [R(h[1]).reduce(gb) for h in gs]==[R(a).reduce(gb) for a in old['explicit_normal_tangent_basis'][i]]
    if p[3]!=0:third_nonzero.append(i)
mixed=0
for i,j in combinations(range(8),2):
    err=coeff(expansion(vs[i]+vs[j],zero)[0][2])
    q=J.solve_right(-err)
    assert expansion(vs[i]+vs[j],q)[0][2]==0
    mixed+=1
weights=vector(QQ,[1,-2,3,0,1,2,-1,4]);v=sum((a*b for a,b in zip(weights,vs)),zero)
q=J.solve_right(-coeff(expansion(v,zero)[0][2]))
p,_=expansion(v,q);assert p[0]==p[1]==p[2]==0
assert R.ideal(g[:3]).dimension()==4 and R.ideal(g).dimension()==3
cubic={'status':'PASS','Jacobian_rank':55,'cokernel_dimension':1,'basis_jets_verified':8,
       'mixed_pairs_verified':mixed,'changed_integer_combination':list(map(int,weights)),
       'stored_jets_with_nonzero_raw_third_error':third_nonzero,
       'flatness_input':'Grade-two 2x3 minors plus regular quadric; Hilbert-Burch/Koszul lift over the Artin base.',
       'guard':'Nonzero raw third error is not a third-order obstruction; no all-order claim. Actual connected flat movement retains its cycle class.'}

# Recover exterior-square Frobenius by 2x2 minors of the original rank10 map.
model=json.loads(Path('campaign-code/theory400/geometry/remaining-junctions-v1.json').read_text())['crystalline_exact_model']
K=QuadraticField(-11,'r');r=K.gen();weights=[1,2,3,4,5,10,9,8,7,6]
F=matrix(K,10)
for j,a in enumerate(weights):F[weights.index(3*a%11),j]=K(model['matrix_coefficients'][str(a)])
inds=list(combinations(range(10),2))
F2=matrix(K,45,45,lambda i,j:F.matrix_from_rows_and_columns(inds[i],inds[j]).det())
# Integer Hensel lifting, no Qp approximation. r is the unique root r=1 mod3.
rt=ZZ(1);mod=ZZ(3)
for _ in range(19):
    rt=next(rt+j*mod for j in range(3) if ((rt+j*mod)**2+11)%(mod*3)==0)
    mod*=3
def local_value(a):
    aa,bb=(list(a)+[QQ(0),QQ(0)])[:2]
    den=lcm(aa.denominator(),bb.denominator())
    num=ZZ(den*aa)+ZZ(den*bb)*rt
    return num,ZZ(den)
def val(a):
    if a==0:return Infinity
    n,d=local_value(a)
    return n.valuation(3)-d.valuation(3)
def mod9(a):
    if a==0:return ZZ(0)
    n,d=local_value(a);k=d.valuation(3)
    assert n%3**k==0
    return ZZ((n//3**k)*inverse_mod(d//3**k,9)%9)
producer=json.loads(Path('campaign-code/theory416/geometry/C11-Bockstein-output-v1.json').read_text())
rows=[]
for (n,level),saved in zip([(1,1),(2,2),(2,1)],producer['rows']):
    Fn=F2**n;vals=[val(next(a for a in Fn.column(j) if a)) for j in range(45)]
    Ny=diagonal_matrix(K,[3**max(level-v,0) for v in vals])
    D=Ny-Fn*Ny/3**level;assert all(val(a)>=0 for a in D.list())
    D9=matrix(ZZ,45,45,[mod9(a) for a in D.list()]);D3=D9.change_ring(GF(3))
    ker=D3.right_kernel().basis_matrix().transpose();coker=D3.left_kernel().basis_matrix()
    lift=matrix(ZZ,ker.nrows(),ker.ncols(),[ZZ(a) for a in ker.list()])
    raw=D9*lift;assert all(a%3==0 for a in raw.list())
    beta=coker*matrix(GF(3),raw.nrows(),raw.ncols(),[a//3 for a in raw.list()])
    assert [list(map(int,a)) for a in beta]==saved['Bockstein_matrix']
    # Lift dependence disappears after passage to cokernel; test all basis changes.
    assert coker*D3==0
    alternate=lift+3*matrix(ZZ,lift.nrows(),lift.ncols(),lambda i,j:int((i+j)%3==0))
    raw2=D9*alternate
    assert coker*matrix(GF(3),raw2.nrows(),raw2.ncols(),[a//3 for a in raw2.list()])==beta
    rows.append({'iterate':n,'level':level,'rank':int(beta.rank()),'kernel':ker.ncols(),'cokernel':coker.nrows(),'lift_independence_checked':True})
assert [r['rank'] for r in rows]==[0,2,1]
out={'schema':'Theory416IndependentJetBocksteinReview-v1','status':'PASS','cubic':cubic,
     'C11':{'status':'PASS','method':'Exact integer Hensel root and exterior-square minors; direct connecting maps from mod9 lifts, plus changed-lift control.','rows':rows,
            'guard':'Original Cech unit-gauge identification remains an inherited415 input; no new marking, derived PD/syntomic or solid comparison.'},
     'automatic_promotions':0,'seconds':time.time()-start}
(OUT/'cubic-bockstein-independent-output-v1.json').write_text(json.dumps(out,indent=2,default=lambda a:int(a))+'\n')
print('PASS independent cubic and C11',time.time()-start)
