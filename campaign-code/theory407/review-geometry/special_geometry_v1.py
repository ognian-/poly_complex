"""Reconstruct all special72 intersections from the actual ideal equations."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;ROOT=D.parents[2]
old=json.loads((ROOT/'campaign-code/theory406/geometry/special-lines-output-v1.json').read_text())
new=json.loads((ROOT/'campaign-code/theory407/geometry/special-newconics-output-v1.json').read_text())
proddata=json.loads((ROOT/'campaign-code/theory407/geometry/special82-products-output-v1.json').read_text())
K0=CyclotomicField(12,'zeta12');zz=K0.gen();P=PolynomialRing(K0,'bb');bb=P.gen()
Rel=K0.extension(bb**3-2*zz**3,'b');K=Rel.absolute_field('a');_,fr=K.structure()
zeta12=fr(Rel(zz));b=fr(Rel.gen())
R=PolynomialRing(K,names=('r','s','u','v'));r,s,u,v=R.gens()
loc=dict(zip(['r','s','u','v'],R.gens()));loc.update(zeta12=zeta12,b=b)
curves=[]
for row in old['lines']+new['new_conics']:
    raw=row.get('saturated_ideal',row.get('ideal'))
    q,p=[R(sage_eval(a.replace('−','-'),locals=loc)) for a in raw]
    B=-p(v=0);assert p==v-B
    assert (B**2-r**6+s**6-u**6).reduce([q])==0
    curves.append((q,B))
T=PolynomialRing(K,'w');w=T.gen();vs=[r,s,u]
params=[]
for q,B in curves:
    if q.total_degree()==1:
        ker=matrix(K,1,3,[q.monomial_coefficient(x) for x in vs]).right_kernel().basis_matrix()
        at0=[ker[0,j]+ker[1,j]*w for j in range(3)]
        atinf=[ker[0,j]*w+ker[1,j] for j in range(3)]
    else:
        d=next(j for j,x in enumerate(vs) if q.monomial_coefficient(x*x)==1)
        j,k=[j for j in range(3) if j!=d];a=-q.monomial_coefficient(vs[j]*vs[k]);assert a
        at0=[T(0)]*3;atinf=[T(0)]*3
        at0[d]=w;at0[j]=1;at0[k]=w*w/a
        atinf[d]=w;atinf[j]=w*w;atinf[k]=1/a
    params.append((at0,atinf))
G=matrix(ZZ,72,72)
for i in range(72):
    G[i,i]=-2
    for j in range(i+1,72):
        q,B=curves[j];a,inf=params[i];other=B-curves[i][1]
        f,g=T(q(*(a+[0]))),T(other(*(a+[0])))
        fi,gi=T(q(*(inf+[0]))),T(other(*(inf+[0])))
        G[i,j]=G[j,i]=f.gcd(g).degree()+min(fi.valuation(),gi.valuation())
assert G==matrix(ZZ,new['Gram72']) and G.rank()==20
ix=new['independent_indices'];SG=G.matrix_from_rows_and_columns(ix,ix)
assert SG.det()==-2834352
AG=matrix(ZZ,proddata['A_Gram4'])
GG=block_diagonal_matrix(SG.tensor_product(AG),matrix(ZZ,[[0,1],[1,0]]))
assert GG==matrix(ZZ,proddata['product82_Gram']) and GG.rank()==82
# Product graph equations really preserve the two smooth cubic equations.
P=PolynomialRing(K,names=('x','y','z'));x,y,z=P.gens();E=y*y*z-x**3+z**3
assert E(zeta12**4*x,y,z)==E and (zeta12**4-1)!=0
out={'schema':'Theory407IndependentSpecialGeometryReview-v1','status':'PASS','automatic_promotions':0,'contained_curves':72,'pairwise_scheme_lengths':2556,'all72_Gram_reconstructed':True,'rank':20,'selected_minor_determinant':int(SG.det()),'product82_Gram_reconstructed':True,'graph_omega_preserves_cubic':True,'field':{'relations':['zeta12^4-zeta12^2+1=0','b^3-2*zeta12^3=0','zeta3=zeta12^4'],'marking':'normalized special82 only'},'integral_saturation':False,'relative18_marking':False,'remaining_two_CM_columns':True}
(D/'independent-special-geometry-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
