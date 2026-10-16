"""Literal integral minus-character lattice of four octic augmentation factors."""
from sage.all import *
from itertools import product
from pathlib import Path
import json
D=Path(__file__).resolve().parent
indices=list(product(range(8),repeat=3));ix={a:i for i,a in enumerate(indices)}
rows=[]
for coord in range(3):
    other=[j for j in range(3)if j!=coord]
    for a,b in product(range(8),repeat=2):
        row=[0]*512
        for c in range(8):
            triple=[0]*3;triple[coord]=c;triple[other[0]]=a;triple[other[1]]=b;row[ix[tuple(triple)]]+=1
        rows.append(row)
for k,l in product(range(8),repeat=2):
    row=[0]*512
    for i in range(8):row[ix[(-i%8,(k-i)%8,(l-i)%8)]]+=(-1)**i
    rows.append(row)
C=matrix(ZZ,rows);K=C.right_kernel().basis_matrix();assert C.nrows()==256 and K.nrows()==300
assert C*K.transpose()==0
S=C.smith_form(transformation=False);sn=[int(abs(x))for x in S.diagonal()if x]
assert len(sn)==212
tests={str(p):int(C.change_ring(GF(p)).rank())for p in [2,3,5,7,11,13]}
assert all(tests[str(p)]==212 for p in [3,5,7,11,13])
# Exact first target action verification in orbit coordinates: all shifts act
# by -1 on reconstructed 4096 coefficients; check each generator basis row.
def coeff(row,i,j,k,l):return(-1)**i*row[ix[((j-i)%8,(k-i)%8,(l-i)%8)]]
for row in K.rows():
    for b,c,d in indices:
        assert coeff(row,7,(b-1)%8,(c-1)%8,(d-1)%8)==-coeff(row,0,b,c,d)
Q=2*(identity_matrix(ZZ,3)+ones_matrix(ZZ,3));assert Q.det()==32
qs=[int(abs(x))for x in Q.smith_form(transformation=False).diagonal()]
out=dict(schema='Theory425OcticIntegralTargetMinusCharacter-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,
    coefficient_ring='Z; odd-prime ranks independently computed',receiver='A7 tensor fourth power inside Z[(Z/8)^4], diagonal shift eigenvalue minus1',
    orbit_coefficients='f(i,j,k,l)=(-1)^i*x(j-i,k-i,l-i), residues modulo8',
    constraints=dict(rows=256,columns=512,rank=212,smith_factors=sn,sparse=[[int(i),int(j),int(v)]for(i,j),v in C.dict().items()]),
    kernel=dict(rank=300,basis_sparse=[[int(i),int(j),int(v)]for(i,j),v in K.dict().items()]),
    finite_field_constraint_ranks=tests,curve_graph_smith=qs,curve_graph_determinant=32,
    localized_fourfold_claim='Subject to the accompanying integral natural-comparison proof: image(T^8-I) is primitive over Z[1/2] and has rank900.',
    guards=['The 300-dimensional integral target eigenlattice is computed literally; original24/Pham comparison is absent.',
    'Graph Smith2,2,8 is not asserted to be the fourfold integral Smith form.',
    'Mod2 failure is an excluded-prime control, not the fourfold mod2 rank.'])
(D/'octic-target-integral-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',constraint_rank=212,eigenlattice_rank=300,smith_factors=sorted(set(sn)),finite_field_ranks=tests)),flush=True)
