from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time();inp=json.load(open(D/'mixed-conic-inverse-output-v1.json'))
Q=PolynomialRing(QQ,'x');K=NumberField(Q(inp['field_polynomial']),'k');k=K.gen()
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens();env=dict(k=k,t=t,u=u,z=z,y=y)
quad=sage_eval(inp['quadratic'],locals=env);Pd=sage_eval(inp['period_polynomial'],locals=env);P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
RR=PolynomialRing(QQ,names=('T','Z'),order='degrevlex');tt,zz=RR.gens();PP=tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz);JJ=RR.ideal(PP.derivative(tt),PP.derivative(zz));HH=PP.derivative(tt,tt)*PP.derivative(zz,zz)-PP.derivative(tt,zz)**2;hb=JJ.reduce(HH);mon=hb.monomials()[0];hc=hb.monomial_coefficient(mon);rho=[JJ.reduce(tt**j*zz**(8-j)).monomial_coefficient(mon)/hc for j in range(9)]
def res(f):return sum((a*rho[e[0]]for e,a in f.dict().items()if e[1]==4 and e[3]==0),K(0))
def mons(d):return[t**a*u**b*z**(d-a-b)for b in range(d+1)for a in range(d-b+1)]
q3=mons(3);A=matrix(K,[[res(Pd*a*b)for a in q3]for b in q3]);ker=A.right_kernel().basis_matrix();assert ker.nrows()==4
I=R.ideal(quad);BB=None
for row in ker.rows():
    b=sum(row[j]*q3[j]for j in range(10));b=I.reduce(b)
    if b!=0:BB=b;break
assert BB is not None
v=I.reduce(BB**2);target=I.reduce(P-u**6);m=target.monomials()[0];ratio=v.monomial_coefficient(m)/target.monomial_coefficient(m);assert v==ratio*target
roots=K(1/ratio).sqrt(all=True);assert len(roots)==2
print('square roots',time.time()-t0,flush=True)
chosen=None;all6=mons(6)
for s in roots:
    B=s*BB;g1,rem=(F-(y**3-B)*(y**3+B)).quo_rem(quad);assert rem==0
    Jac=matrix(R,[[a.derivative(q)for q in R.gens()]for a in[quad,g1,y**3-B,y**3+B]]).det();Pn,rem=Jac.quo_rem(y*y);assert rem==0
    if all(res((Pn-Pd)*m)==0 for m in all6):chosen=(B,g1,Pn);break
assert chosen is not None
B,g1,Pn=chosen
Qmat=matrix(K,3,3,lambda i,j:quad.derivative([t,u,z][i],[t,u,z][j])/2);assert Qmat.det()!=0
assert (P-u**6-B**2).quo_rem(quad)[1]==0
out=dict(schema='Theory408ActualMixedConicReconstruction-v1',status='PASS',automatic_promotions=0,field_polynomial=inp['field_polynomial'],field_degree=inp['field_degree'],embedding=inp['embedding'],quad=str(quad),sheet_polynomial=str(B),ideal_generators=[str(quad),'V-('+str(B)+')'],projective_weights=[1,1,1,3],source_class='(anti1+anti4+tau0+tau2)/2-L_-2-L_1',original22=json.load(open(D/'small-period-span-output-v2.json'))['candidates'][1]['root']['original22'],quadratic_kernel_dimension=1,cubic_kernel_dimension=4,containment=True,smooth_conic=True,prime_saturated_multiplicity_one=True,degree=2,self_intersection=-2,all_degree6_residue_functionals_equal=True,known_lattice_coset_order=2,elapsed_seconds=time.time()-t0,proof='Projection to the nonsingular plane conic is an isomorphism; ideal is prime and saturated. Exact residue equality and equal degree identify the original class by perfect primitive pairing. The input integral positive-degree root gives independent existence; equations and all19 primitive periods verify the same class.',limits=['One mixed conic; the other C2^4 gluing cosets still need actual geometric generators.','No family transport, geometric cochain equivalence or integral codimension2 Hodge theorem.'])
(D/'mixed-conic-actual-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual mixed conic',time.time()-t0,flush=True)
