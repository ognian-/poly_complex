"""Prospective exact Fourier evaluation; normalization is proved separately."""
from sage.all import QQ,ZZ,CyclotomicField,matrix,prod
from itertools import product
from pathlib import Path
import json

K=CyclotomicField(16,'eta');eta=K.gen();z=eta**2;ii=eta**4;s=z-z**3
labels=list(product(range(2),repeat=3))
characters=[]
for second in [False,True]:
 for left,right in product(range(2),repeat=2):
  alpha=[1,1,6,1,1,6] if not second else [3,3,2,3,3,2]
  alpha[left]+=4;alpha[3+right]+=4
  characters.append((tuple(alpha),(-1)**(left+right)))
assert len(set(a for a,sign in characters))==8

def marks(w,a):
 value=sum(sign*z**sum(alpha[j]*(w[j]+a[j-1]) for j in range(1,6))
           for alpha,sign in characters)/8
 return QQ(value)

phases=[(0,u,0,0,v,w)for u,v,w in labels]
duals=[(1-u,0,0,1-v,1-w)for u,v,w in labels]
M=matrix(QQ,[[marks(w,a)for a in duals]for w in phases])
assert M==matrix.identity(QQ,8)
# Audit the complete Gamma-reduced source formula against the short Fourier one.
for w in phases:
 for a in duals:
  value=K.zero()
  for alpha,sign in characters:
   first=alpha[2]==6
   C=4*s if first else 2*s  # product Gamma(alpha_j/8) / pi^3
   sin0=(eta**alpha[0]-eta**(-alpha[0]))/(2*ii)
   affine_factor=eta**(24-alpha[0])*C*sin0/(8**6)
   affine_factor*=prod(1-z**(-alpha[j])for j in range(1,6))
   signed_model_factor=eta**(-alpha[2]-alpha[5])
   Qco=(-2048*s if first else 4096*s)*sign
   phase=z**sum(alpha[j]*(w[j]+a[j-1])for j in range(1,6))
   value+=Qco*signed_model_factor*affine_factor*phase
  assert value==marks(w,a)

# Independent known linear-cycle normalization: source Jacobian for the planes
# z1=eta*z0,z3=eta*z2,z5=eta*z4 against the same oriented Pham translates.
def plane_period(a,b=(0,0,0)):
 value=K.zero()
 for k in product(range(1,8),repeat=3):
  alpha=(k[0],8-k[0],k[1],8-k[1],k[2],8-k[2])
  sins=[(eta**q-eta**(-q))/(2*ii)for q in k]
  C=1/prod(sins)  # reflection identity, product Gamma(alpha_j/8)/pi^3
  Qco=128*eta**sum(k)*z**sum(k[j]*b[j]for j in range(3))
  # A phased plane z_(2j+1)=eta*z^b_j*z_(2j) has the displayed Q coefficient.
  value+=Qco*eta**(24-alpha[0])*C*sins[0]/8**6*prod(
   (1-z**(-alpha[j]))*z**(alpha[j]*a[j-1])for j in range(1,6))
 return QQ(value)

def s8(k):
 return 1 if k%8==0 else -1 if k%8==7 else 0

plane_cases=[]
for a,b in [((0,0,0,0,0),(0,0,0)),((1,0,0,0,0),(0,0,0)),
            ((0,1,0,0,0),(0,0,0)),((2,0,0,0,0),(0,0,0)),
            ((2,1,3,1,4),(2,2,3)),((6,6,6,6,6),(6,0,0))]:
 actual=plane_period(a,b)
 expected=s8(b[0]-a[0])*s8(b[1]+a[1]-a[2])*s8(b[2]+a[3]-a[4])
 assert actual==expected,(a,b,actual,expected)
 plane_cases.append({'a':a,'b':b,'period':int(actual),'DS_intersection':expected})

out={'schema':'Theory437OcticPhamProbe-v1','basis_labels':labels,'characters':characters,
 'basis_phases':phases,'dual_Pham_indices':duals,'pairing_matrix':[list(map(int,r))for r in M.rows()],
 'determinant':int(M.det()),'normalization_controls':plane_cases,
 'authority':'Exact computation conditional on the displayed geometric period derivation; root review required.',
 'automatic_promotions':0}
Path(__file__).with_name('pham-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'unit_pairing_minor':True,'determinant':int(M.det()),'DS_controls':len(plane_cases)}),flush=True)
