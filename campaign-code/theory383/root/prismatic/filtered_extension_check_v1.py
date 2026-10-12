"""Exact Laurent coefficient reconstruction of the filtered-extension hostile."""
from sage.all import LaurentPolynomialRing, QQ, matrix
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
ROOT=D.parents[3]
T=LaurentPolynomialRing(QQ,'t');t=T.gen();rows=[]
for m in [0,1,2,3,7]:
    M=matrix(T,[[1,t**(-m)],[0,1]])
    assert M.det()==1
    for j in range(-m-2,m+3):
        # Only these coefficients can reach nonpositive t powers. All tails
        # map to strictly positive powers and vanish in the residue.
        terms=list(range(0,max(0,-j,m-j)+2))
        eq_exps=list(range(min(j,j-m),0))
        equations=[]
        for coord in range(2):
            for k in eq_exps:
                equations.append([int(coord==0 and j+n==k) for n in terms]+
                    [int((j-m+n if coord==0 else j+n)==k) for n in terms])
        constraints=matrix(QQ,equations) if equations else matrix(QQ,0,2*len(terms))
        ker=constraints.right_kernel().basis_matrix()
        residue=matrix(QQ,[[int(j+n==0) for n in terms]+[int(j-m+n==0) for n in terms],
                           [0 for n in terms]+[int(j+n==0) for n in terms]])
        image=(residue*ker.transpose()).column_space();dim=image.dimension()
        expected=2 if j<=-m else (1 if j<=m else 0)
        if m==0:expected=2 if j<=0 else 0
        assert dim==expected
        if dim==1:assert image==matrix(QQ,[[1,0]]).row_space()
        rows.append(dict(pole_order=m,j=j,filtration_dimension=int(dim)))
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory383FilteredExtensionIndependentControl-v1',status='PASS',automatic_promotions=0,
    rows=rows,proof=pin(D/'filtered-extension-reconstruction-v1.md'),source=pin(D/'sources/bkf-cm-erratum.pdf'),
    scope='exact residue-relevant Laurent coefficient systems; BKF realization remains a source import',native_ports=0)
p=D/'filtered-extension-control-v1.json';b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('PASS',len(rows))
