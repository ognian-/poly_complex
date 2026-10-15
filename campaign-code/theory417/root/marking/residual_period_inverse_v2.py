"""New case4 residual: exact period proposal, followed by geometric checks.

No kernel dimension alone is promoted to a cycle. The field/places are the
actual inherited C116 field and the input functional is C0+C3-C116.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json, sys, time

D=Path(__file__).resolve().parent
R0=D.parents[3]
sys.path.insert(0,str(R0/'campaign-code/theory409/root/marking'))
from tower_polynomial_v1 import divide, det3
t0=time.time()
catpath='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
cat=json.loads((R0/catpath).read_text())['generators']
field=cat[116]['coefficient_field']
Q=PolynomialRing(QQ,'x');x=Q.gen()
K=NumberField(Q(field['absolute_polynomial']),'k');k=K.gen()
g=K(sage_eval(field['g_in_k'],locals={'k':k}))
z12=K(sage_eval(field['z12_in_k'],locals={'k':k}))
assert z12**4-z12**2+1==0
c=-sage_eval(cat[0]['coefficient_field']['c_equation'],locals={'g':g,'c':K(0)})
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex')
t,u,z,y=R.gens();P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
env=dict(k=k,g=g,c=c,ii=z12**3,i=z12**3,zeta3=z12**4,zz3=z12**4,rt2=z12+1/z12,t=t,u=u,z=z,V=y**3)
def period_polynomial(q,B):
    H,rem=divide(F-y**6+B**2,q)
    assert rem==0, 'Actual supplied curve containment failed'
    return -6*det3([[f.derivative(a) for a in [t,u,z]] for f in [q,H,B]])
pieces=[];curves={}
for idx,coeff in [(0,1),(3,1),(116,-1)]:
    q=R(sage_eval(cat[idx]['ideal_generators'][0],locals=env))
    B=y**3-R(sage_eval(cat[idx]['ideal_generators'][1],locals=env))
    curves[idx]=(q,B)
    pieces.append(coeff*period_polynomial(q,B))
    print('actual curve functional',idx,'elapsed',time.time()-t0,flush=True)
Pd=sum(pieces)
RR=PolynomialRing(QQ,names=('T','Z'));tt,zz=RR.gens()
PP=tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz)
JJ=RR.ideal(PP.derivative(tt),PP.derivative(zz))
HH=PP.derivative(tt,tt)*PP.derivative(zz,zz)-PP.derivative(tt,zz)**2
hb=JJ.reduce(HH);mon=hb.monomials()[0];hc=hb.monomial_coefficient(mon)
rho=[JJ.reduce(tt**j*zz**(8-j)).monomial_coefficient(mon)/hc for j in range(9)]
def residue(f):
    ans=K(0)
    for e,a in f.dict().items():
        if e[1]==4 and e[3]==0:
            assert e[0]+e[2]==8
            ans+=a*rho[e[0]]
    return ans
def mons(d):return [t**a*u**b*z**(d-a-b) for b in range(d+1) for a in range(d-b+1)]
def pin(p):
    p=Path(p);b=p.read_bytes()
    return dict(path=str(p.relative_to(R0)) if p.is_absolute() else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory417ResidualPeriodReconstruction-v1',automatic_promotions=0,
    source_class='C0+C3-C116',catalog=pin(R0/catpath),implementation=pin(Path(__file__)),
    source_proposal=pin(D/'reconstruction-source-proposal-v1.json'),field=field,
    field_degree=int(K.degree()),original22=list(map(str,vector(QQ,cat[0]['original22'])+vector(QQ,cat[3]['original22'])-vector(QQ,cat[116]['original22']))),
    NS_coordinates=list(map(str,vector(QQ,cat[0]['NS_coordinates'])+vector(QQ,cat[3]['NS_coordinates'])-vector(QQ,cat[116]['NS_coordinates']))),
    period_polynomial=str(Pd),inherited_effective_degree=2,inherited_square=-2,
    guard='Input exact marked functional comes from actual signed curve ideals; no arbitrary period kernel or bare class lattice is a curve.')
q2=mons(2);q4=mons(4)
A=matrix(K,[[residue(Pd*a*b) for a in q2] for b in q4]);ker=A.right_kernel().basis_matrix()
out['quadratic_kernel_dimension']=int(ker.nrows())
print('quadratic kernel',ker.nrows(),'elapsed',time.time()-t0,flush=True)
if ker.nrows()!=1:
    out['status']='OUTSIDE-ONE-QUADRATIC-DOMAIN'
else:
    quad=sum(ker[0,j]*q2[j] for j in range(6));quad/=quad.leading_coefficient()
    q3=mons(3);A3=matrix(K,[[residue(Pd*a*b) for a in q3] for b in q3]);ker3=A3.right_kernel().basis_matrix()
    out.update(quad=str(quad),cubic_kernel_dimension=int(ker3.nrows()))
    print('cubic kernel',ker3.nrows(),'elapsed',time.time()-t0,flush=True)
    if ker3.nrows()!=4:
        out['status']='OUTSIDE-FOUR-CUBIC-DOMAIN'
    else:
        red=lambda a:divide(a,quad)[1]
        BB=next(red(sum(row[j]*q3[j] for j in range(10))) for row in ker3.rows() if red(sum(row[j]*q3[j] for j in range(10)))!=0)
        val=red(BB**2);target=red(P-u**6);m=target.monomials()[0]
        ratio=val.monomial_coefficient(m)/target.monomial_coefficient(m)
        assert ratio!=0 and val==ratio*target, 'Kernel candidate fails containment up to scale'
        H,rem=divide(F-y**6+BB**2/ratio,quad);assert rem==0
        raw=-6*det3([[f.derivative(a) for a in [t,u,z]] for f in [quad,H,BB]])
        m=next(m for m in mons(6) if residue(raw*m)!=0)
        scale=residue(Pd*m)/residue(raw*m)
        assert scale*scale*ratio==1,'Exact marked period normalization does not supply a geometric sheet'
        B=scale*BB;Pn=scale*raw
        assert divide(P-u**6-B*B,quad)[1]==0
        assert all(residue((Pn-Pd)*m)==0 for m in mons(6))
        qm=matrix(K,3,3,lambda i,j:quad.derivative([t,u,z][i],[t,u,z][j])/2)
        smooth=qm.det()!=0
        out.update(status='EXACT-SMOOTH-SPLIT-CONIC' if smooth else 'EXACT-DEGREE2-SCHEME-REQUIRES-COMPONENT-REVIEW',
            sheet_polynomial=str(B),ideal_generators=[str(quad),'V-('+str(B)+')'],containment=True,
            all_degree6_residue_functionals_equal=True,period_tests=len(mons(6)),smooth_projected_conic=bool(smooth),
            prime_saturated_multiplicity_one=bool(smooth),degree_and_primitive_functional_identify_full_class=True,
            local_fiber_type_uncomputed=True,source_formula_receiver='Ordinary sextic cover y^6+u^6-P, V=y^3, common degree3 trace normalization.',
            residual_identification='A verified irreducible effective divisor in F-C116 is unique since square=-2; it is the actual residual of the named fiber. Root written proof and independent review required.')
out['elapsed_seconds']=time.time()-t0
p=D/'residual-period-inverse-v2.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print(out['status'],'elapsed',time.time()-t0,flush=True)
