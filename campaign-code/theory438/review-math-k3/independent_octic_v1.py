"""Independent exact octic reconstruction in a larger analytic-branch field.

No campaign producer imports: evaluate unsimplified eta/sine period constants,
the literal determinant, stored integral basis transformations and duals.
"""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import CyclotomicField,PolynomialRing,QQ,ZZ,matrix,vector,prod

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
OD=ROOT/'campaign-code/theory438/octic'
f=json.loads((OD/'full-pham-output-v2.json').read_text())
g=json.loads((OD/'galois-marking-output-v1.json').read_text())
old=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())['Aoki']
K=CyclotomicField(16,'eta');eta0=K.gen();R0=PolynomialRing(K,'r')
L=K.extension(R0.gen()**2-(eta0**2-eta0**6),'r');r=L.gen();eta=L(eta0);z=eta**2;c=z*r;ii=z*z
R=PolynomialRing(L,6,'x');x=R.gens();x0,x1,x2,x3,x4,x5=x
F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
fs=[x2*x2-c*x0*x1,x5*x5-c*x3*x4,x0**4+x1**4-ii*(x3**4+x4**4)]
gs=[-sum(x2**(6-2*j)*(c*x0*x1)**j for j in range(4)),-sum(x5**(6-2*j)*(c*x3*x4)**j for j in range(4)),x0**4+x1**4+ii*(x3**4+x4**4)]
assert sum(fq*gq for fq,gq in zip(fs,gs))==F
H=[q for pair in zip(fs,gs)for q in pair]
P=matrix(R,[[q.derivative(t)for t in x]for q in H]).det()
exponents=sorted(P.dict());chars=[tuple(int(j+1)for j in e)for e in exponents]
assert chars==[tuple(q)for q in f['characters']]
k={6:5,4:2,2:3}
weights=[]
for e,alpha in zip(exponents,chars):
 # Use the unsimplified inherited simplex formula, Q=-P/4, literal signed
 # coordinate factor and exact sine; do not use the producer's i*8^7 kernel.
 sine=(eta**alpha[0]-eta**(-alpha[0]))/(2*ii)
 q=-P.dict()[e]/4
 w=q*eta**(-(alpha[2]+alpha[5]))*eta**(24-alpha[0])*r**(k[alpha[2]]+k[alpha[5]])*sine*prod(1-z**(-aj)for aj in alpha[1:])/8**6
 weights.append(w)
phases=[tuple(q)for q in f['Pham_phases']]
seed=[QQ(sum(w*z**sum(a*b for a,b in zip(alpha[1:],phase))for w,alpha in zip(weights,chars)))for phase in phases]
assert seed==list(map(QQ,f['seed_periods']))
key=lambda phase:tuple(sum(a*b for a,b in zip(alpha[1:],phase))%8 for alpha in chars)
keys=[key(w)for w in phases];lookup=dict(zip(keys,seed))
P128=matrix(ZZ,[[lookup[tuple((q+t)%8 for q,t in zip(ki,kj))]for kj in keys]for ki in keys])
B=matrix(ZZ,old['integral_basis_in_orbit_generators'])*P128
assert B==matrix(ZZ,f['integral_basis_Pham_period_matrix'])
dual=matrix(ZZ,f['integral_dual_cycles_in_Pham_plus_plane'])
assert B.augment(matrix(ZZ,36,1))*dual.transpose()==matrix.identity(ZZ,36)
assert B.elementary_divisors()==[1]*36
G=matrix(ZZ,old['Gram']);assert G.det()==2**276
assert G.elementary_divisors()==[32]*4+[128]*16+[512]*16

# Reconstruct the literal arithmetic phase identities and all integral matrices.
HA=matrix(QQ,old['integral_basis_coefficients'])
def unpack(row,zz,cc):
 return vector(L,[sum(row[8*j+4*l+k]*cc**l*zz**k for l in range(2)for k in range(4))for j in range(36)])
basis=matrix(L,[unpack(row,z,c)for row in HA.rows()])
actions=[]
for emb in g['field_embeddings']:
 a=int(emb['zeta_image_power']);sign=1 if emb['label'].endswith('+1')else -1
 cp=sign*c*(1 if a in (1,3)else ii);ip=(z**a)**2
 w=emb['literal_seed_phase'];subs=R.hom([z**e*q for e,q in zip(w,x)],R)
 conj=[x2*x2-cp*x0*x1,x5*x5-cp*x3*x4,x0**4+x1**4-ip*(x3**4+x4**4)]
 assert subs(F)==F and subs(fs[0])==z**(2*w[2])*conj[0] and subs(fs[1])==z**(2*w[5])*conj[1] and subs(fs[2])==conj[2]
 T=matrix(ZZ,emb['Aoki_basis_action']);actions.append(T)
 assert T*basis==matrix(L,[unpack(row,z**a,cp)for row in HA.rows()])
 assert T*G*T.transpose()==G
fixed=matrix.block([[T-matrix.identity(ZZ,36)for T in actions]]).left_kernel().basis_matrix()
N=sum(actions,matrix(ZZ,36,36));NC=matrix(ZZ,[fixed.row_module().coordinate_vector(v)for v in N.rows()])
assert fixed.nrows()==6
assert [q for q in NC.elementary_divisors()if q]==[1,1,2,2,8,8]
Mark=matrix(QQ,g['Aoki_to_original_marked'])
pre=json.loads((OD/'marked-preimages-v1.json').read_text())
assert matrix(ZZ,pre['Aoki_coordinate_rows'])*Mark==matrix.identity(QQ,4)
assert all(q in ZZ for q in Mark.list())
assert matrix(QQ,g['old_marked_Gram']).det()!=0

# A wrong primitive-class normalization changes the explicit integral dual
# pairings to half units, and a wrong orientation changes them to minus units.
assert (B/2).augment(matrix(QQ,36,1))*dual.transpose()==matrix.identity(QQ,36)/2
assert (-B).augment(matrix(ZZ,36,1))*dual.transpose()==-matrix.identity(ZZ,36)
inputs=[OD/'full36-proof-v1.md',OD/'full-pham-output-v2.json',OD/'galois-marking-output-v1.json',ROOT/'campaign-code/theory437/octic/ambient-pham-and-descent-proof-v1.md']
out=dict(schema='Theory438FreshOcticReviewArithmetic-v1',status='PASS',automatic_promotions=0,
 checks=['literal complete-intersection determinant','all36 unsimplified eta/sine simplex coefficients','all128 actual phase periods','full36 period matrix and integer duals','Gram determinant and Smith factors','eight literal arithmetic conjugations','all36 coefficient matrices and Gram isometries','rank6 invariant lattice and norm Smith1,1,2,2,8,8','four integral marked preimages'],
 hostile_controls=['half-normalization produces half-unit dual pairings','orientation reversal produces negative-unit dual pairings'],
 independent_field='Q(zeta16,r), r^2=zeta16^2-zeta16^6, positive analytic branch',
 source_scope='Analytic Gamma/pole reduction and source cycle normalization reviewed as written mathematics; no formal proof.',
 inputs=[dict(path=str(p.relative_to(ROOT)),sha256=sha256(p.read_bytes()).hexdigest())for p in inputs])
(HERE/'independent-octic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
