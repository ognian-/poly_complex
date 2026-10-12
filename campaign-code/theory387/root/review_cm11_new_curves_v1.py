"""Independent regular-representation check of the reviewer's new actual curves.

The 50-dimensional left regular representation has five times Tate trace.
No primary/reviewer computational implementation is imported.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

P=Path(__file__).parent
K=CyclotomicField(11); z=K.gen()
sigma=K.hom([z**3])
alpha=-12+3*sum(kronecker(k,11)*z**k for k in range(1,11))
def reg(f):
    return matrix(QQ, [list(f(z**i)) for i in range(10)]).transpose()
Z=block_diagonal_matrix([reg(lambda a:z*a)]*5)
Pi=zero_matrix(QQ,50)
for j in range(5):
    Pi.set_block(10*((j+1)%5),10*j,reg(lambda a:sigma(a)*(alpha if j==4 else 1)))
assert Pi*Z==Z**3*Pi
assert Pi**5==block_diagonal_matrix([reg(lambda a:alpha*a)]*5)
assert Pi.charpoly()==(polygen(QQ)**10+24*polygen(QQ)**5+243)**5
I=identity_matrix(QQ,50)
D=[I]+[Z**k+Z**(-k) for k in range(1,5)]
for j in [1,2]:
    for k in range(10):
        D.append(Z**k*Pi**j+3**j*Pi**(-j)*Z**(-k))
G=matrix(QQ,25,25,lambda i,j:(D[i]*D[j]).trace()/10)
old=json.loads((P.parent/'geometry/CM11-special-orbits-v1.json').read_text())
new=json.loads((P.parent/'review-geometry/curve-span-completion-v1.json').read_text())
assert G==matrix(QQ,old['rosati_gram'])
rows=[]
for k in range(11):
    f=I+Z**k+Pi**2
    fd=I+Z**(-k)+9*Pi**(-2)
    N=f*fd
    q=vector(QQ,new['norm_divisor_recipe_vectors'][k])
    assert N==sum((q[i]*D[i] for i in range(25)),zero_matrix(QQ,50))
    rows.append([(a*N).trace()/10 for a in D])
assert matrix(QQ,rows)==matrix(QQ,new['new_pairing_functionals'])
prior=json.loads((P.parent/'geometry/CM11-enlarged-curve-lattice-v1.json').read_text())
A=matrix(ZZ,prior['pairing_matrix']+[[ZZ(x) for x in r] for r in rows])
L=A.row_module().basis_matrix()
T=matrix(QQ,old['galois_matrix'])
F=L*T.inverse().transpose()*L.inverse()
assert F.denominator()==1 and F**5==1
fixed=(F-1).change_ring(ZZ).left_kernel().basis_matrix()*L
assert A.rank()==25 and fixed.nrows()==5 and gcd(fixed.column(0))==5
def pin(path):
    b=path.read_bytes(); return dict(path=str(path.relative_to(P.parents[2])),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(status='PASS',method='50-dimensional rational regular representation; trace normalized by10',
    checked_curves=11,functional_rank=25,fixed_rank=5,fixed_theta_degree_gcd=5,
    theta_degrees=[str(r[0]) for r in rows],reviewer_input=pin(P.parent/'review-geometry/curve-span-completion-v1.json'),
    retained_guards=['Actual endomorphism pushforwards of the Abel-Jacobi curve over F243.',
    'Finite recipe lattice only; full integral numerical curve saturation and Chow descent are not proved.',
    'No characteristic-zero cycle lift or rational H1 map is inferred.'],automatic_promotions=0)
(P/'review-cm11-new-curves-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
