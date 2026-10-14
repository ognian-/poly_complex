"""Exact Gauss--Manin reduction on the literal Theory396 branch-root path."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
F=CyclotomicField(5); zeta=F.gen(); T=PolynomialRing(F,'tau');tau=T.gen(); Q=T.fraction_field();R=PolynomialRing(Q,'x');x=R.gen()
a=[Q((1-tau)*j+tau*zeta**j) for j in range(5)]
f=prod(x-b for b in a);fx=f.derivative();ft=R([c.derivative() for c in f.list()])
# Inverse of f' modulo f by interpolation; denominators are only root differences.
inv=sum(prod((x-a[k]) for k in range(5) if k!=i)/(prod(a[i]-a[k] for k in range(5) if k!=i)**2) for i in range(5))
assert (inv*fx)%f==1
rows=[];corrections=[]
for j in range(4):
 r=(x**j*ft*inv)%f
 n=-x**j*ft-3*r.derivative()*f+r*fx
 p,rem=n.quo_rem(3*f)
 assert rem==0 and p.degree()<=3
 assert (-x**j*ft/3-(r.derivative()*f-r*fx/3)-p*f)==0
 rows.append([p[k] for k in range(4)]);corrections.append(r)
A=matrix(Q,rows)
# No root collisions: imaginary parts of all nontrivial fifth roots differ,
# and the only real fifth root has imaginary part zero. At tau0 roots0..4 differ.
CBF=ComplexBallField(160);zc=(2*CBF.pi()*CBF.gen(0)/5).exp()
im=[(zc**j).imag() for j in range(5)]
assert all(not (im[i]-im[j]).contains_zero() for i in range(5) for j in range(i))
# Changed receiver: a collision destroys the inversion premise, cannot emit A.
Rc=PolynomialRing(QQ,'X');X=Rc.gen();fc=X**2*(X-1)*(X-2)*(X-3)
assert gcd(fc,fc.derivative()).degree()==1
# Frozen old actual Betti basis and eigenspace selection.
old=json.loads(Path('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json').read_text())
K=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles'])
F30=CyclotomicField(30);w=F30.gen();u5=w**6;u6=w**5
# Four period rows for x^j dx du/v at Fermat, after nonzero Beta row factors.
E=matrix(F30,4,20,lambda j,k:(u5**((j+1)*(k//5+1))-u5**((j+1)*(k//5)))*(u6**(k%5+1)-u6**(k%5))*(-2))
assert E.rank()==4 and (E*K.transpose()).rank()==4
# Constant-phase normalizations are retained: U=exp(pi i/6)u, W=i v.
# Hence dx du/v = i exp(-pi i/6) dx dU/W = exp(pi i/3) dx dU/W.
# Do not identify source residue Omega=dx dU/(2W) with dx dU/W: factor2.
enc=lambda m:[[str(c) for c in row] for row in m.rows()]
pin=lambda p:dict(path=str(p),bytes=len(Path(p).read_bytes()),sha256=sha256(Path(p).read_bytes()).hexdigest())
o=dict(schema='Theory404OriginalPhamGaussManin-v1',automatic_promotions=0,
 source=pin('../poly-assist/sources/arxiv/2609.27301/source/sections/s02.tex'),
 receiver=pin('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json'),
 root_path=[str(b) for b in a],f=str(f),connection=A.nrows(),matrix=enc(A),
 exact_corrections=[str(r) for r in corrections],
 convention='column of four periods satisfies Pprime=A P; derivative along tau on horizontal cycles; monomials x^j, j0..3',
 singular_free_interval=[0,1],singular_free_proof='At positive real tau distinct imaginary parts of the fifth roots separate every pair; at zero the five integers are distinct. Only root differences enter inverse denominators.',
 endpoint_normalized_periods=enc(E),endpoint_restricted_rank=int((E*K.transpose()).rank()),
 endpoint_beta_rows=[dict(j=j,exponents=[str(QQ(j+1)/5),'1/6','1/2'],simplex_dxdu_over_v='B3(exponents)/30',physical_phase='exp(pi*i/3)',signed_deck_factor='(zeta5^((j+1)(a+1))-zeta5^((j+1)a))*(zeta6^(b+1)-zeta6^b)*(-2)') for j in range(4)],
 scope='Actual rank4 character subsystem for holomorphic two-form transport, not the whole rank16 Betti correspondence matrix.',
 hostile_collision_rejected=True,source_residue_to_dxdu_over_v_factor=2,
 actual_endpoint_transport_evaluated=False,original_rational_betti_correspondence_matrix_computed=False,
 remaining=['Certified integration from tau1 to tau0 with exact endpoint row normalizations and complex embedding.','Compare a literal closed product cycle against transported Pham cycles by intersection or certified period lattice separation.','Construct rational4x16 correspondence plus12dimensional algebraic kernel and remaining invariant blocks; do not read a complex kernel as a rational lattice.','Integral saturation and family monodromy remain separate.'])
(D/'original-pham-gauss-manin-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print('PASS original root-path exact4x4 connection; four polynomial identities; rank4 restriction; collision hostile; transport evaluation remains open')
