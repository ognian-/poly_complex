"""Independent bounded column enumeration, reversing producer coordinate order."""
from sage.all import ZZ,QQ,QQbar,PolynomialRing,matrix,vector,identity_matrix,RealBallField,ComplexBallField,ceil
from pathlib import Path
import json,re,hashlib
D=Path(__file__).parent; B=Path('campaign-code/theory405/root/marking')
def read(p):return json.loads(Path(p).read_text())
R=RealBallField(640); F=ComplexBallField(640)
def parse(s):
 m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
 return F(R(m[1]),R(m[2])) if m else F(R(s))
P=PolynomialRing(QQ,'x');x=P.gen()
def periods(poly):
 roots=poly.roots(QQbar,multiplicities=False)
 e=next(t for t in roots if t.imag()==0);u=next(t for t in roots if t.imag()>0);v=next(t for t in roots if t.imag()<0)
 s=F(e-v);m=F((u-v)/(e-v))
 assert m.real()>0 and m.real()<1 and s.imag()>0
 return vector(F,[4*m.elliptic_k()/s.sqrt(),4*F.gen(0)*(1-m).elliptic_k()/s.sqrt()])
p=periods(x**3+9*x*x-8*x+QQ(16)/9);q=periods(x**3-1);q[1]-=q[0]
w=vector(F,[p[i]*q[j]for i in range(2)for j in range(2)])
J=matrix(ZZ,[[0,1],[-1,0]]);S=-J.tensor_product(J)
area=(w*S*w.conjugate()).real();assert area>0
H=matrix(R,4,lambda i,j:4*(w[i]*w[j].conjugate()).real()/area-S[i,j])
assert all(H[:i,:i].det()>0 for i in range(1,5));Hi=H.adjugate()/H.det()
old=read('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json')
K=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles']);N=K*matrix(ZZ,old['intersection_Gram'])*K.transpose()
sym=read(B/'original-second-symmetry-v1.json');Pi=matrix(QQ,sym['original16_transcendental_projector'])
period=read('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json')['literal_four_by_sixteen_periods'][0]
first=matrix(R,[[w[0].real(),w[1].real()],[w[0].imag(),w[1].imag()]]);fi=first.adjugate()/first.det()
columns=[];rows=[]
for j in range(16):
 if Pi.column(j)==0:
  columns.append(vector(ZZ,[0,0,0,0]));rows.append(dict(column=j,bounds=[0]*4,enumerated_last_pairs=0,unique=[0]*4,exact_kernel=True));continue
 target=-12/F(3)**(QQ(2)/3)*parse(period[j]);sq=12*(N*Pi)[j,j]
 hnorm=4*(target*target.conjugate()).real()/area-sq
 bounds=[int(ceil((hnorm*Hi[k,k]).sqrt().upper()))for k in range(4)]
 candidates=[];cases=0
 for c in range(-bounds[2],bounds[2]+1):
  for d in range(-bounds[3],bounds[3]+1):
   cases+=1;rest=target-c*w[2]-d*w[3];sol=fi*vector(R,[rest.real(),rest.imag()]);ab=[]
   for k,v in enumerate(sol):
    n=ZZ(v.center().round())
    assert v-n>R(-1)/2 and v-n<R(1)/2
    if not (v-n).contains_zero() or abs(n)>bounds[k]:break
    ab.append(n)
   if len(ab)!=2:continue
   y=vector(ZZ,ab+[c,d])
   if y*S*y!=sq:continue
   assert (w*y-target).contains_zero();candidates.append(y)
 assert len(candidates)==1
 columns.append(candidates[0]);rows.append(dict(column=j,bounds=bounds,enumerated_last_pairs=cases,unique=list(map(int,candidates[0]))))
C=matrix(ZZ,columns).transpose();Ct=(N.inverse()*C.transpose()*S).change_ring(ZZ)
producer=read(B/'original-correspondence-period-bound-v1.json')
assert C==matrix(ZZ,producer['C_original_four_by_sixteen'])
assert Ct==matrix(ZZ,producer['C_transpose_original_sixteen_by_four'])
assert C*Ct==12*identity_matrix(ZZ,4) and Ct*C==12*Pi and C.transpose()*S*C==12*N*Pi
assert C.right_kernel().basis_matrix().row_module()==matrix(ZZ,sym['original16_algebraic_kernel_basis']).row_module()
T=matrix(ZZ,sym['original16_transcendental_integral_basis']);assert abs(T.transpose().solve_right(Ct).det())==3
out=dict(schema='Theory405IndependentCorrespondenceReview-v1',status='PASS',automatic_promotions=0,
  reconstruction='Recomputed algebraic roots and Legendre periods at 640 bits; independent last-pair enumeration solves first pair.',
  exact_matrix_agreement=True,all_columns=rows,enumerated_pairs=sum(r['enumerated_last_pairs']for r in rows),
  geometric_basis_proof='Start at m=1/2,s=1 and transport standard primitive Legendre cycles along straight paths in 0<Re(m)<1 and s in upper half-plane. Principal K and square-root continuations have no cut crossings. Intersection +1 is retained. Eplus changes both signs for its minus differential; Eomega beta-alpha is integral symplectic.',
  hodge_bound_proof='Positive-plane norm is 2|period|²/Q; subtracting the negative-plane norm gives Hodge norm 4|period|²/Q-square. Positive definite H implies coordinate² <= (H^-1)ii norm by Cauchy-Schwarz.',
  unchanged=['Named divisor coordinates','Full compact gluing','Family marking'],
  authority='Independent certified interval and exact arithmetic plus written primitive-cycle argument; not a Lean proof.')
(D/'correspondence-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS reverse-order bounded integral C reconstruction on all 16 columns')
