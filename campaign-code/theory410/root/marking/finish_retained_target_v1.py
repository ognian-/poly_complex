from sage.all import *
from pathlib import Path
import json,time,sys
sys.path.insert(0,"campaign-code/theory409/root/marking")
from tower_polynomial_v1 import divide,det3
D=Path(__file__).parent;t0=time.time();n=int(sys.argv[1]);assert n in [0,1];inp=json.load(open(D/f'retained-target-{n}-inverse-output-v2.json'))
Q=PolynomialRing(QQ,'x');Kb=NumberField(Q(inp['field_polynomial']),'k');k=Kb.gen();RR0=PolynomialRing(Kb,'rr');rr=RR0.gen();K=RR0.quotient(rr**3-3,'r');r=K.gen()
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens();env=dict(k=K(k),r=r,t=t,u=u,z=z,y=y)
quad=sage_eval(inp['quadratic'],locals=env);Pd=sage_eval(inp['period_polynomial'],locals=env);P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
RR=PolynomialRing(QQ,names=('T','Z'),order='degrevlex');tt,zz=RR.gens();PP=tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz);JJ=RR.ideal(PP.derivative(tt),PP.derivative(zz));HH=PP.derivative(tt,tt)*PP.derivative(zz,zz)-PP.derivative(tt,zz)**2;hb=JJ.reduce(HH);mon=hb.monomials()[0];hc=hb.monomial_coefficient(mon);rho=[JJ.reduce(tt**j*zz**(8-j)).monomial_coefficient(mon)/hc for j in range(9)]
def res(f):return sum((a*rho[e[0]]for e,a in f.dict().items()if e[1]==4 and e[3]==0),K(0))
def mons(d):return[t**a*u**b*z**(d-a-b)for b in range(d+1)for a in range(d-b+1)]
q3=mons(3);A=matrix(K,[[res(Pd*a*b)for a in q3]for b in q3]);ker=A.right_kernel().basis_matrix();assert ker.nrows()==4
reduce_quad=lambda f:divide(f,quad)[1];BB=None
for row in ker.rows():
    b=sum(row[j]*q3[j]for j in range(10));b=reduce_quad(b)
    if b!=0:BB=b;break
assert BB is not None
v=reduce_quad(BB**2);target=reduce_quad(P-u**6);m=target.monomials()[0];ratio=v.monomial_coefficient(m)/target.monomial_coefficient(m);assert v==ratio*target
# The source period determinant is linear in the sheet once H is fixed by containment.
# Recover its scale from one nonzero period, then certify its square and every period.
g1,rem=divide(F-y**6+BB**2/ratio,quad);assert rem==0
Pn0=-6*det3([[f.derivative(q)for q in [t,u,z]]for f in[quad,g1,BB]])
all6=mons(6);s=None
for monomial in all6:
    a=res(Pn0*monomial)
    if a!=0:s=res(Pd*monomial)/a;break
assert s is not None and s*s*ratio==1
B=s*BB;Pn=s*Pn0
assert all(res((Pn-Pd)*m)==0 for m in all6)
print('sheet fixed by exact period ratio',time.time()-t0,flush=True)
Qmat=matrix(K,3,3,lambda i,j:quad.derivative([t,u,z][i],[t,u,z][j])/2);assert Qmat.det()!=0
assert divide(P-u**6-B**2,quad)[1]==0
out=dict(schema='Theory410ActualRetainedConicReconstruction-v1',target_index=n,status='PASS',automatic_promotions=0,field_polynomial=inp['field_polynomial'],field_degree=inp['field_degree'],field_tower_relation='r^3-3',field_tower_base='k',embedding=inp['embedding'],quad=str(quad),sheet_polynomial=str(B),ideal_generators=[str(quad),'V-('+str(B)+')'],projective_weights=[1,1,1,3],source_class=inp['recipe'],original22=inp['original22'],quadratic_kernel_dimension=1,cubic_kernel_dimension=4,containment=True,smooth_conic=True,prime_saturated_multiplicity_one=True,degree=2,self_intersection=-2,all_degree6_residue_functionals_equal=True,elapsed_seconds=time.time()-t0,proof='Projection to the nonsingular plane conic is an isomorphism; ideal is prime and saturated. Exact residue equality and equal degree identify the original class by perfect primitive pairing. The input integral positive-degree root gives independent existence; equations and all19 primitive periods verify the same class.',limits=['This is one of the two literal retained target roots on fixed S; no global1620 equation census is asserted.','Full fixed integral Hodge40 is a completed409 input; family transport and original geometric cochain equivalence remain separate.'])
(D/f'retained-target-{n}-actual-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual retained conic',n,time.time()-t0,flush=True)
