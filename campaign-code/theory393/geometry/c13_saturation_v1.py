from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();enc=lambda M:[[str(x) for x in r]for r in M.rows()]
K=CyclotomicField(13);z=K.gen();bar=K.hom([z**-1]);sig=[K.hom([z**(3**i)]) for i in range(3)]
alpha=K(json.load(open('campaign-code/theory392/geometry/cyclotomic-chow-v1.json'))['C13_full_rational_marking']['Jacobi_alpha_pi_cubed'].replace('zeta13','zeta13'))
zero=lambda:[K(0)]*3
one=[K(1),K(0),K(0)]
def mon(i,j):
 a=zero();a[j%3]=z**i*alpha**(j//3);return a
def add(a,b):return [x+y for x,y in zip(a,b)]
def mul(a,b):
 c=zero()
 for i in range(3):
  for j in range(3):c[(i+j)%3]+=a[i]*sig[i](b[j])*(alpha if i+j>=3 else 1)
 return c
def adj(a):
 c=zero();c[0]=bar(a[0])
 for j in range(1,3):c[3-j]+=3**j/alpha*sig[(-j)%3](bar(a[j]))
 return c
coord=lambda a:vector(QQ,[a[j][i] for j in range(3) for i in range(12)])
uncoord=lambda v:[K(list(v[j*12:(j+1)*12])) for j in range(3)]
def lat(rows):
 M=matrix(QQ,rows);d=M.denominator();return (d*M).change_ring(ZZ).row_module().basis_matrix()/d
pi=mon(0,1);V=[3*x for x in mon(0,-1)];h=[1/(1-z),1/(1-z**3),K(0)]
assert mul(h,add(one,[-x for x in mon(1,0)]))==add(pi,one)
gens=[mon(1,0),pi,V,h,adj(h)];O=identity_matrix(QQ,36);hist=[]
for step in range(10):
 rows=list(O.rows())
 for row in O:
  a=uncoord(row);rows.append(coord(adj(a)))
  for b in gens:rows.append(coord(mul(a,b)))
 new=lat(rows);index=abs((O*new.inverse()).det());hist.append(str(index));print('C13 order round',step,'index',index,'seconds',time.time()-start,flush=True)
 if new==O:break
 O=new
else:raise RuntimeError('not closed')
E=[uncoord(v) for v in O];OI=O.inverse();ad=matrix(ZZ,[coord(adj(v))*OI for v in E]);S=(ad-1).left_kernel().basis_matrix()*O
assert S.nrows()==18
tr=lambda a:a[0].trace()
Tr=matrix(QQ,36,lambda i,j:tr(mul(E[i],E[j])));disc=abs(Tr.det());print('disc',factor(disc),flush=True)
assert disc==3**12*13**27
# Norm/polarization actual divisors compared directly against full symmetric order.
norm=[]
for i,a in enumerate(E):
 norm.append(coord(mul(adj(a),a)))
 for j in range(i):norm.append(coord(add(mul(adj(a),E[j]),mul(adj(E[j]),a))))
N=lat(norm);piv=S.pivots();SC=S.matrix_from_columns(piv).inverse();NScoord=N.matrix_from_columns(piv)*SC
assert NScoord*S==N and NScoord.denominator()==1
index=abs(NScoord.det());assert index==1
Dold=[one]+[add(mon(k,0),mon(-k,0)) for k in range(1,6)]+[add(mon(k,1),adj(mon(k,1))) for k in range(12)]
DC=matrix(QQ,[coord(d) for d in Dold]);oldtoN=DC.matrix_from_columns(piv)*N.matrix_from_columns(piv).inverse();assert oldtoN*N==DC and oldtoN.denominator()==1
EN=[uncoord(v)for v in N];G=matrix(QQ,18,lambda i,j:tr(mul(EN[i],EN[j]))/2);assert G.denominator()==1
T=matrix(QQ,[coord(mul(mul(pi,d),mon(0,-1))).list() for d in EN]).matrix_from_columns(piv)*N.matrix_from_columns(piv).inverse();assert T.denominator()==1 and T**3==1
C=vector(QQ,[tr(d)/2 for d in EN]);assert C.denominator()==1
newden=abs(oldtoN.det());print('NS old index',factor(newden),'gram',factor(G.det()),'seconds',time.time()-start,flush=True)
out={'schema':'Theory393C13ActualSaturation-v1','automatic_promotions':0,'receiver':'J(y^2=x^13-1)/F3 geometrically, actual zeta and3-Frobenius','h_coordinates':list(map(str,coord(h))),'h_geometric_relation':'h(1-zeta)=pi+1, ker(1-zeta)=<[(0,i)-infinity]> order13 and pi sends this point to its negative','closure_indices':hist,'order_basis':enc(O),'adjoint_matrix':enc(ad),'symmetric_order_basis':enc(S),'norm_divisor_basis':enc(N),'norm_symmetric_index':str(index),'absolute_reduced_trace_discriminant':str(disc),'expected_maximal_discriminant':'3^12*13^27','old_divisor_to_full_basis':enc(oldtoN),'old_divisor_index':str(newden),'full_NS_Gram':enc(G),'full_NS_action':enc(T),'Abel_full_functional':list(map(str,C)),'full_NS_saturation_claim':'written quotient-isogeny producer + independent maximal-order discriminant + exact norm/symmetric sandwich; root adjudication required','elapsed_seconds':time.time()-start}
P.joinpath('C13-saturation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
