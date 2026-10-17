from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;P=PolynomialRing(QQ,'a');K=NumberField(P.gen()**4+2,'a');a=K.gen();P=PolynomialRing(K,'z');E=K.extension(P.gen()**2-a*a*P.gen()-1,'z');z=E.gen()
raw=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'));p=[{tuple(e):E(c)for e,c in x['full_primitive_polynomial']}for x in raw['cycle_equations']];mons=sorted(set(e for q in p for e in q))
def co(c):
 out=[]
 for k in(list(c)+[K(0)]*2)[:2]:out.extend((list(k)+[QQ(0)]*4)[:4])
 return out
M=matrix(QQ,[[co(q.get(e,E(0)))[j]for q in p]for e in mons for j in range(8)])
rows=json.load(open(D/'octic-moving-planes-output-v1.json'))['basis'];C=matrix(QQ,[[QQ(c)for c in r['original64_weights']]for r in rows]).T;B=M*C;ix=B.transpose().pivots();assert len(ix)==6;inverse=B.matrix_from_rows(ix).inverse()
pins=[]
for name in ['octic-moving-planes-output-v1.json','octic-normalization-qualification-v1.json']:
 b=(D/name).read_bytes();pins.append(dict(path=str(D/name),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
out=dict(schema='Theory429PlaneInverseMatrices-v1',source_matrix=list(map(lambda row:list(map(str,row)),M)),basis_matrix=list(map(lambda row:list(map(str,row)),B)),pivot_rows=list(ix),pivot_inverse=list(map(lambda row:list(map(str,row)),inverse)),root_order='lex(a,b,c)inrange8^3',dependencies=pins,automatic_promotions=0)
(D/'plane-inverse-matrices-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',M.dimensions(),B.dimensions(),ix)
