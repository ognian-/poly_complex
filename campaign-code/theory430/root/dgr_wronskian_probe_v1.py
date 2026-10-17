"""Exact specialized quadratic closure; no generic or marking assertion."""
from pathlib import Path
import json, hashlib
from sage.all import *

D=Path(__file__).resolve().parent
source=D/'dgr_sections_probe_v2.py'
exec(compile(source.read_text().split('# Preserve')[0],str(source),'exec'))
W04=-bracket(H,phi[4])
psi=products+[P,extra[2],W04]
I=R.ideal(H-1,G-1)
prods=[I.reduce(psi[i]*psi[j])for i in range(24)for j in range(i,24)]
mon=sorted(set(m for f in prods for m in f.monomials()),key=str)
M=matrix(QQ,[[f.monomial_coefficient(m)for m in mon]for f in prods])
assert M.rank()==96
B=M.row_space();known=set(mon);rows=[]
for F,name in [(H,'H'),(G,'G')]:
    ds=[bracket(F,z)for z in psi]
    for i in range(24):
        for j in range(i+1,24):
            w=I.reduce(ds[i]*psi[j]-ds[j]*psi[i])
            assert set(w.monomials())<=known,(name,i,j,'outside monomials')
            assert vector(QQ,[w.monomial_coefficient(m)for m in mon])in B,(name,i,j,'outside quadratic span')
            rows.append(dict(flow=name,i=i,j=j,quadratic_span=True))
assert len(rows)==552
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(Path.cwd())),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory430DGRQuadraticWronskianClosure-v1',status='PASS',fiber=dict(h=1,g=1),section_count=24,quadratic_product_count=300,coefficient_matrix_shape=[int(z)for z in M.dimensions()],quadratic_product_rank=96,wronskians=rows,exact_coefficient_field='QQ',inputs=[pin(source)],implementation=pin(Path(__file__).resolve()),guards=['Only the specified smooth specialized fiber.','Rank96 is computed in the affine quotient, with section pole bounds supplied by the written source application.','No full-parameter exceptional locus, original marking, general flow-extension theorem, or native constructor is asserted.'],automatic_promotions=0)
(D/'dgr-wronskian-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: 300 quadratic products rank96; all552 H/G Wronskians lie in their span on h=g=1.')
