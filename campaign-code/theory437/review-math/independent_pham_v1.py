from sage.all import *
from itertools import product
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
K=CyclotomicField(16,'eta');eta=K.gen();z=eta**2;ii=z*z;rt=z-z**3
P=PolynomialRing(K,6,'x');x=P.gens()
Q=-2048*rt*(x[0]**4-x[1]**4)*(x[3]**4-x[4]**4)*x[2]*x[5]*(x[2]**4*x[5]**4-2*x[0]**2*x[1]**2*x[3]**2*x[4]**2)
terms=[]
for mono,coef in Q.dict().items():
 alpha=tuple(e+1 for e in mono)
 assert sum(alpha)==24 and min(alpha)>0 and max(alpha)<8
 # Gamma duplication/reflection gives these values according to actual multiset.
 if sorted(alpha)==[1,1,5,5,6,6]:gam=4*rt
 elif sorted(alpha)==[2,2,3,3,7,7]:gam=2*rt
 else:raise AssertionError(alpha)
 terms.append((alpha,coef,gam))
def raw_period(w,a):
 out=K.zero()
 for alpha,coef,gam in terms:
  sign_transport=eta**(-alpha[2]-alpha[5])
  sin0=(eta**alpha[0]-eta**(-alpha[0]))/(2*ii)
  delta=prod(1-z**(-alpha[j]) for j in range(1,6))
  residue=eta**sum(alpha[1:])*gam*sin0*delta/(8**6)
  phase=z**(sum(alpha[j]*w[j] for j in range(6))+sum(alpha[j]*a[j-1] for j in range(1,6)))
  out+=coef*sign_transport*residue*phase
 assert out in QQ
 return QQ(out)
bits=list(product(range(2),repeat=3))
phases=[(0,u,0,0,v,w) for u,v,w in bits]
dual=[(1-u,0,0,1-v,1-w) for u,v,w in bits]
M=matrix(QQ,[[raw_period(w,a) for a in dual] for w in phases])
assert M==identity_matrix(QQ,8)
# Derive arithmetic action from coefficient-conjugated full residue polynomial.
mons=list(Q.dict())
def vec(w):
 return vector(K,[Q.monomial_coefficient(P.monomial(*m))*z**sum((m[j]+1)*w[j] for j in range(6)) for m in mons])
B=matrix(K,[vec(w) for w in phases]).transpose();assert B.det()!=0
Gs={}
for a in (1,3,5,7):
 sig=K.hom([eta**a]); C=B.apply_map(sig)
 G=B.inverse()*C
 assert all(v in ZZ for v in G.list())
 G=G.change_ring(ZZ)
 assert G.transpose()*G==identity_matrix(ZZ,8)
 Gs[a]=G
for a in Gs:
 for b in Gs:assert Gs[a]*Gs[b]==Gs[(a*b)%8]
F=(Gs[3]-identity_matrix(ZZ,8)).stack(Gs[5]-identity_matrix(ZZ,8)).right_kernel_matrix()
assert F.nrows()==2
N=sum(Gs.values(),zero_matrix(ZZ,8));assert N.rank()==2
transfer=[]
for H,expected_index in [((1,),1),((1,3),4),((1,5),16),((1,7),4),((1,3,5,7),4)]:
 stack=block_matrix([[Gs[a]-identity_matrix(ZZ,8)] for a in H])
 inv=stack.right_kernel_matrix()
 norm=sum((Gs[a] for a in H),zero_matrix(ZZ,8))
 coords=inv.transpose().change_ring(QQ).solve_right(norm).change_ring(ZZ)
 idx=prod(abs(d) for d in coords.smith_form()[0].diagonal() if d)
 assert idx==expected_index
 transfer.append(dict(H=list(H),fixed_rank=int(inv.nrows()),image_index=int(idx)))
# Compare a changed rational class against the honest integral splitting.
rational_coeff=vector(QQ,[QQ(1)/2,0,0,0,0,0,0,0]);assert (rational_coeff*M)[0]==QQ(1)/2
# Check the 2*pi*i normalization against a directly differentiated CI plane.
# Each block determinant is -8 sum b^k z_even^(k-1) z_odd^(7-k);
# source class -det/4 gives +128 product.
plane=[]
def s8(k):return 1 if k%8==0 else -1 if k%8==7 else 0
for a,b in [((0,0,0,0,0),(0,0,0)),((3,1,7,2,0),(2,6,6)),((7,2,3,4,5),(6,1,1)),((1,0,0,0,0),(0,0,0))]:
 val=K.zero()
 for ks in product(range(1,8),repeat=3):
  al=(ks[0],8-ks[0],ks[1],8-ks[1],ks[2],8-ks[2])
  sins=[(eta**k-eta**(-k))/(2*ii) for k in ks]
  coef=128*eta**sum(ks)*z**sum(ks[j]*b[j] for j in range(3))
  val+=coef*eta**sum(al[1:])*sins[0]/prod(sins)/(8**6)*prod((1-z**(-al[j]))*z**(a[j-1]*al[j]) for j in range(1,6))
 expected=s8(b[0]-a[0])*s8(b[1]+a[1]-a[2])*s8(b[2]+a[3]-a[4])
 assert val==expected
 plane.append(dict(a=a,b=b,pairing=int(expected)))
changed=[]
for w,a in [((3,2,1,6,4,5),(2,1,3,7,0)),((7,7,7,7,7,7),(1,0,0,1,1)),((0,5,0,0,3,2),(0,7,4,2,3))]:
 changed.append(dict(w=w,a=a,period=str(raw_period(w,a))))
out=dict(schema='Theory437IndependentPhamExecution-v1',status='PASS',automatic_promotions=0,polynomial_terms=len(terms),pairing_matrix=[list(map(int,row)) for row in M.rows()],unit_determinant=int(M.det()),arithmetic_action={str(a):[list(map(int,row)) for row in G.rows()] for a,G in Gs.items()},invariant_integral_basis=[list(map(int,row)) for row in F.rows()],transfer_rank=int(N.rank()),transfer_indices=transfer,half_b000_integrality_hostile='pairing 1/2 with actual Psi000',plane_normalization_controls=plane,changed_phases=changed,scope='Exact algebra independently reconstructed from literal source-normalized Q. Actual integral Pham and Gamma/residue interpretation are separately reviewed in pham-review-v1.md.')
(D/'independent-pham-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','unit_minor':int(M.det()),'plane_controls':len(plane)}))
