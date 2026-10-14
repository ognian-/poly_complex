"""Actual weighted conic CI residue via a smooth ordinary sextic cover.

Villaflor Loyola 1812.03964v5 Theorem 1.2 is applied on Y, never silently
extended to weighted projective space. No marking is inferred by this script.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json, tarfile
D=Path(__file__).parent
old=json.load(open('campaign-code/theory402/geometry/k3-ordered-output-v1.json'))
models=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'))
s=old['ordered_sections'][3]
W0=PolynomialRing(QQ,'w'); w=W0.gen()
K=NumberField(W0(s['g_minpoly']),'g'); g=K.gen()
Cp=PolynomialRing(K,'c'); cp=Cp(s['selected_c_factor']); assert cp.degree()==1
c=-cp[0]; v={'g':g,'c':c}
for key,rule in models[s['model']]['coordinates'].items():
 v[key]=W0(rule['g_polynomial'])(g)*c**rule['c_power']
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex'); t,u,z,y=R.gens()
A=v['a']*t*t+v['b']*t*z+c*z*z
B=v['d']*t**3+v['e']*t*t*z+v['f']*t*z*z+g*z**3
P=t*z*(t*t-z*z)*(t*t-4*z*z)
assert B*B-A**3==P
F=y**6+u**6-P
H=[y**3-B,y**3+B,u*u+A,u**4-A*u*u+A*A]
assert H[0]*H[1]+H[2]*H[3]==F
J=matrix(R,[[h.derivative(q) for q in R.gens()] for h in H]).det()
W=B.derivative(t)*A.derivative(z)-B.derivative(z)*A.derivative(t)
assert J==36*y*y*u*(u*u-A)*W
Hb=P.derivative(t,2)*P.derivative(z,2)-P.derivative(t,z)**2
assert matrix(R,[[F.derivative(q,r) for r in R.gens()] for q in R.gens()]).det()==900*u**4*y**4*Hb
# Distinct six binary roots give smooth Y. Quotient computation is exact over K.
Jbin=R.ideal([P.derivative(t),P.derivative(z)])
hb=Jbin.reduce(Hb); assert hb!=0
mon=hb.monomials()[0]; hco=hb.monomial_coefficient(mon)
def ratio(f):
 red=Jbin.reduce(f); q=red.monomial_coefficient(mon)/hco
 assert red==q*hb
 return q
Jfull=R.ideal([F.derivative(q) for q in R.gens()])
rows=[]
for b in [1,3]:
 for a in range(4):
  Q=t**a*u**b*z**(6-a-b)
  rat=ratio((1 if b==1 else -A)*t**a*z**(6-a-b)*W)
  coeff=QQ(3)/25*rat
  assert Jfull.reduce(3*y*y*Q*J-coeff*900*u**4*y**4*Hb)==0
  # Y period=(2*pi*i)*625*c. Divide by degree pi=3.
  rows.append(dict(a=a,b=b,period_over_2pi_i=str(25*rat),cover_hessian_coefficient=str(coeff)))
# Opposite B negates determinant and periods; wrong sign A breaks containment.
assert (-B).derivative(t)*A.derivative(z)-(-B).derivative(z)*A.derivative(t)==-W
assert B*B-(-A)**3!=P
# Exact affine reduction of order-two residues to transported b-character forms.
RX=PolynomialRing(QQ,'x'); x=RX.gen(); f=prod(x-j for j in range(5)); fp=f.derivative()
reducers={}
for b in [1,3]:
 alpha=QQ(b-2)/6; mat=[]
 for a in range(4):
  q=(x-2)**a; r=(q/alpha*fp.inverse_mod(f))%f
  p,rem=(q-alpha*r*fp).quo_rem(f); assert rem==0
  p-=r.derivative(); assert p.degree()<=3
  assert q==(p+r.derivative())*f+alpha*r*fp
  mat.append([str(alpha/2*p[j]) for j in range(4)])
 reducers[str(b)]=mat
# Declare one actual archimedean embedding, distinct from the existing p-adic label.
realroots=sorted(W0(s['g_minpoly']).roots(AA,multiplicities=False))
positive=[q for q in realroots if q>0]; assert positive
ga=positive[0]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
tar='../poly-assist/sources/arxiv/1812.03964v5/source.tar'
with tarfile.open(tar) as tf:
 intro=tf.extractfile('intro.tex').read()
out=dict(schema='Theory406ActualConicResidue-v1',automatic_promotions=0,status='PASS',
 source=dict(**pin(tar),member='intro.tex',member_sha256=sha256(intro).hexdigest(),anchor='Theorem1.2 labelled15.5.2018.2'),
 receivers=[pin('campaign-code/theory402/geometry/k3-ordered-output-v1.json'),pin('campaign-code/theory401/geometry/section-short-fields-v1.json')],
 ordered_index=3,section_index=old['ordered_section_indices'][3],coefficient_field=s,
 complex_embedding=dict(rule='smallest positive real root of the literal degree16 g_minpoly; c from the literal linear factor',g_isolating_interval=str(ga.interval_exact(RealIntervalField(256))),independent_of_padic_label=True),
 variables=['t','u','z','y'],cover='Y:y6+u6-P(t,z)=0; pi(t,u,z,y)=(t,u,z,V=y3)',cover_degree=3,
 CI=[str(H[0]),str(H[2])],determinant_formula='36*y²*u*(u²-A)*(B_t*A_z-B_z*A_t)',
 smooth_cover_reason='P is the product of six distinct linear forms; a singular point has u=y=0 and P_t=P_z=0, impossible projectively.',
 primitive_class='d=R-h, hdegree2; hyperplane pairs trivially with primitive residue forms',
 conic_periods=rows,residue_to_character_matrices=reducers,
 differential_convention='eta=Res(Q Omega_weighted/F²); affine eta=-t^a*u^b*dxdu/(4V³); omega_j,b=x^j*u^b*dxdu/V; eta_period=(alpha/2)*p dot omega, alpha=(b-2)/6',
 exact_checks=dict(CI_containment=True,Jacobian_determinant=True,Hessian_determinant=True,eight_Macaulay_quotients=True,eight_affine_reductions=True,opposite_sheet_negates=True,wrong_A_rejected=True),
 original_coordinates_computed=False,joint_eight_complex_embedding=False,
 remaining=['Independently review residue normalization and degree3 trace.','Transport b1,b3 characters on the literal original root path.','Certified integral-coordinate separation for this one embedding; eight-conic joint complex/padic branch comparison remains separate.'])
(D/'actual-conic-residue-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS eight exact CI residue evaluations and eight exact character reductions; no marking promoted',flush=True)
