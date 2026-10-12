from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t=time.time();p=29;Fp=GF(p);R=PolynomialRing(Fp,'u');L=GF(p*p,'u',modulus=R.gen()**2-2);u=L.gen();r=L.multiplicative_generator()**(p-1);assert r.multiplicative_order()==30 and r**p==r**-1
a,b=r.polynomial()[0],r.polynomial()[1];M=matrix(Fp,[[a,2*b],[b,a]]);assert M.det()==1 and M**30==1 and M**15==-identity_matrix(Fp,2)
C=CyclotomicField(p);z=C.gen();psi=lambda x:z**int(Fp(x));half=Fp(1)/2;gauss=sum(psi(half*x*x)for x in Fp);assert gauss*gauss==29
# Metaplectic kernel on finite Schrödinger space; retain exact Gauss phase.
def weil(A):
 a,b,c,d=A.list()
 if b==0:return matrix(C,p,p,lambda x,y:legendre_symbol(int(a),p)*psi(c*half/a*x*x)if Fp(y)==Fp(x)/a else 0)
 return matrix(C,p,p,lambda x,y:C(legendre_symbol(int(-b),p))*gauss/p*psi((d*x*x-2*x*y+a*y*y)*half/b))
W=weil(M);W2=W*W;W3=W2*W;assert W2==weil(M**2) and W3==weil(M**3)
assert W**15==weil(M**15) and W**30==identity_matrix(C,p)
# Two opposite torus factors embed in SU(3); Weil phases multiply compatibly.
Winv=weil(M.inverse());assert W*Winv==1
out={'schema':'theory388-CM15-nonsplit-local-Weil-v1','automatic_promotions':0,'prime':p,'nonsplit_reason':'29=-1 mod15, so every residueF29 place of realCM15 has unramified quadratic CM extension','norm_one_generator':str(r),'order':30,'symplectic_matrix':[[int(x)for x in row]for row in M],'unitary_embedding':'diag(r,r^-1,1) in SU3 overF29, for diagonal Hermitian form','Schrodinger_dimension':29,'Gauss_sum':str(gauss),'Gauss_square':29,'kernel_formula':'chi(-b)*Gauss/29 * psi((d*x²-2*x*y+a*y²)/(2b))','first_three_powers_cocycle_checked':True,'order30_with_phase_checked':True,'opposite_pair_tensor_phase_compatibility':True,'odd_N101_source_input_at29':'unramified spherical p-adic factor; finiteF29 function model is an auxiliary local phase audit, not an identification with that spherical vector','global_common_level_cover_produced':False,'exact_missing_common_cover':'Explicit arithmetic SU(V) lattice generators and all four switched multiplicity forms, with compatible local integral/self-dual lattices at2,3,5,101 and rational unitary splitting; this one29 place doesnot specify commoncongruencelevel.','actual_rational_same_surface_H1_map':False,'source_guard':'Source circle-scalar extension lifts SU honestly; no assertion that every unitary doublecover splits. Local metaplectic calculation cannot manufacture rationalH1.','registered_producer':'compiler-cm-primitive-field-extension','seconds':time.time()-t}
(P/'CM15-nonsplit-local-Weil-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS nonsplit29 order30 finiteWeil phases',time.time()-t)
