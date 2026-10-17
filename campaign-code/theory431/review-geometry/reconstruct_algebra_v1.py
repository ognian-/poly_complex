"""Independent receiver-local reconstructions. No imports of candidate probes."""
from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,time
ROOT=Path(__file__).resolve().parents[3]; D=Path(__file__).parent
G=ROOT/'campaign-code/theory431/geometry'; checks=[]; started=time.time()
def add(name,**fields):checks.append(dict(name=name,status='PASS',**fields));print(name,flush=True)

# Reconstruct the eight-branch point algebra with c fixed in its number field.
K=CyclotomicField(3,'z');z=K.gen();P=PolynomialRing(K,'c');relative=K.extension(P.gen()**3-3,'c');Kc=relative.absolute_field('cc');to_relative,to_absolute=Kc.structure();c=to_absolute(relative.gen());z=to_absolute(relative(z))
R=PolynomialRing(Kc,['t','k']);t,k=R.gens();I=R.ideal(t**4-8*t*t+4,k*k-z*c*t)
assert I.vector_space_dimension()==8
fraction=R.fraction_field();Z=-(t**4-4)/(3*t*t);w=k*k
T1=Z*(2*c/3)*(w-c*t)/w**2;T2=Z*(2*c/3)*(z*z*w-c*t)/(z*z*w)**2
det=fraction((z*k-k)*(T2-T1));assert I+R.ideal(det.numerator())==R.ideal(1);assert I+R.ideal(det.denominator())==R.ideal(1)
# The point scheme itself is reduced, and collapsing either branch kills transversality.
jac=matrix(R,[[f.derivative(x) for x in R.gens()] for f in I.gens()]);assert I+R.ideal(jac.det())==R.ideal(1)
assert (k-k)*(T2-T1)==0 and (z*k-k)*(T1-T1)==0
S=PolynomialRing(QQ,['r','s']);r,s=S.gens();F=S.fraction_field();d0=vector(F,[r,s]);d1=vector(F,[-s,r]);hr=vector(F,[0,1/r]);hs=vector(F,[-1/s,0])
assert d1.dot_product(hr)==1 and d1.dot_product(hs)==1 and hr-hs==d0/(r*s)
assert d1.dot_product(hr+hs)==2 # wrong transition sign is detected
add('same-W eight reduced actual points and sixteen oriented local cross residues',point_degree=8,ordered_cross_generators=16,branch_collapse_hostile=True,wrong_cech_sign_hostile=True,global_d2_and_trace='not computed')

# Original source matrix, explicit enlarged lattice and independent Riemann checks.
raw=json.loads((ROOT/'campaign-code/theory430/root/cm-carrier-probe-output-v1.json').read_text());J=matrix(QQ,raw['doubled']['complex_numerator']);E=matrix(QQ,raw['doubled']['polarization'])
Id=identity_matrix(QQ,4);Zero=zero_matrix(QQ,4);B=block_matrix([[Id,Id/2],[Zero,Id/2]]);A=B.inverse();Enew=B.T*E*B;Jnew=A*J*B;omega=(identity_matrix(QQ,8)+Jnew)/2
assert J*J==-15*identity_matrix(QQ,8)
assert omega in MatrixSpace(ZZ,8) and Enew in MatrixSpace(ZZ,8)
assert omega**2-omega+4*identity_matrix(QQ,8)==0
assert A.T*Enew*A==E and Jnew*A==A*J
assert list(A.change_ring(ZZ).smith_form()[0].diagonal())==[1,1,1,1,2,2,2,2]
assert Enew*Jnew==(Enew*Jnew).T and (Enew*Jnew).is_positive_definite()
assert Jnew.T*Enew*Jnew==15*Enew
assert (identity_matrix(QQ,8)+J)/2 not in MatrixSpace(ZZ,8)
L=matrix(ZZ,raw['CMtype']['new_lattice_basis']).row_module();target=vector(ZZ,[(1+s)//2 for s in raw['CMtype']['sign_vector']]);assert target not in L and 2*target in L
add('CM15 degree16 isogeny and positive integral descended polarization',degree=int(abs(A.det())),kernel='(Z/2)^4',new_polarization_smith=list(map(int,Enew.change_ring(ZZ).smith_form()[0].diagonal())),old_order_hostile=True,character_index2_retained=True,qualification='The scalar quadratic CM order changes; no claim that the full endomorphism ring is a quadratic order.')

# Rebuild the conic fiber conclusion from the full primitive NS catalog.
catdata=json.loads((ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json').read_text());cats=catdata['generators'];Gram=matrix(ZZ,catdata['primitive_NS_Gram']);vectors=[vector(ZZ,r['NS_coordinates']) for r in cats]
pairs=[(49,65),(54,72),(69,80),(0,3)];F=vectors[49]+vectors[65]
assert all(vectors[a]+vectors[b]==F for a,b in pairs);assert F*Gram*F==0 and gcd(list(F))==1 and gcd(list(F*Gram))==2
assert all(F*Gram*v>=0 for v in vectors)
vertical=[i for i,v in enumerate(vectors) if F*Gram*v==0]
assert set(vertical)=={0,3,49,54,65,69,72,80,116}
for a,b in pairs:
    assert vectors[a]*Gram*vectors[a]==-2 and vectors[b]*Gram*vectors[b]==-2 and vectors[a]*Gram*vectors[b]==2
for pair1,pair2 in combinations(pairs,2):
    assert all(vectors[a]*Gram*vectors[b]==0 for a in pair1 for b in pair2)
add('one primitive index2 pencil with four distinct reducible fibers',fiber_pairs=pairs,vertical_catalog_indices=vertical,same_class=True,missing_partner=116,fiber_type='I2 versus III not resolved',geometric_hypotheses='Inherited catalog curves are actual distinct irreducible effective curves. Each pair implies nefness against all other irreducible curves by intersection positivity, beyond the finite catalog test.')

# General torsion linking via Smith coordinates, now include negative orientation and g=3.
linkrows=[]
for g in [-3,1,3,7]:
    differential=matrix(ZZ,[[0,0,g],[-2*g,0,-g*g],[0,0,0]]);S,U,V=differential.smith_form();s0,s1=S[0,0],S[1,1]
    reps=U.inverse();dual=V.T.inverse();lifts=V.change_ring(QQ)*diagonal_matrix(QQ,[1/s0,1/s1,0]);pairing=lifts.T*dual
    assert pairing[:2,:2]==diagonal_matrix(QQ,[1/s0,1/s1])
    assert differential*lifts==reps*diagonal_matrix(QQ,[1,1,0])
    assert abs(s0)==abs(g) and abs(s1)==2*abs(g)
    linkrows.append(dict(g=g,smith=list(map(int,S.diagonal())),pairing=[str(1/s0),str(1/s1)]))
add('torsion linking exact changed and negative g receivers',rows=linkrows,orientation='Smith orientations may absorb signs; duality reversal negates the form.',g0='rank0; no nonzero torsion or inverse formula')

# Galois rationality of Hodge vectors independently: intersect all translated Hodge sets.
phi=set(range(1,10));hodge={}
for degree in [2,4]:
    hodge[degree]=[c for c in combinations(range(1,19),degree) if {sum((a*x)%19 in phi for x in c) for a in range(1,19)}=={degree//2}]
assert len(hodge[2])==9 and len(hodge[4])==36
assert all(any(tuple(sorted(p+q))==c for p,q in combinations(hodge[2],2)) for c in hodge[4])
K19=CyclotomicField(19);zz=K19.gen();cos=matrix(K19,9,9,lambda a,j:zz**((a+1)*j)+zz**(-(a+1)*j));assert cos.det()!=0
productmatrix=matrix(K19,[[cos[a,j]*cos[b,k]+cos[b,j]*cos[a,k] for a,b in combinations(range(9),2)] for j,k in combinations(range(9),2)])
# Square-free products alone need not be a chosen basis; all45 rank is the claim.
allproducts=matrix(K19,[[cos[a,j]*cos[b,k]+cos[b,j]*cos[a,k] for a,b in combinations(range(9),2)] for j in range(9) for k in range(j,9)])
assert allproducts.rank()==36
add('CM19 Hodge rationality intersection and divisor products',Hodge_H2=9,Hodge_H4=36,divisor_rank=9,product_rank=36,products=45,original_target_map=False)

out={'schema':'Theory431IndependentGeometryAlgebra-v1','status':'PASS','checks':checks,'seconds':time.time()-started,'automatic_promotions':0,'independent_reconstruction':True,'candidate_probes_imported':False}
(D/'algebra-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent algebra',time.time()-started)
