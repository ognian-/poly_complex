"""Independent changed-fibre check of the repaired DGR vectorfield extension criterion."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
# Consume our independently source-transcribed definitions, not the producer implementation.
definition_path=D/'dgr_sections_review_v1.py';raw=definition_path.read_bytes();s=raw.decode().split('rows=[]')[0];exec(compile(s,str(definition_path),'exec'))
h,g=2,5;I=R.ideal(H-h,G-g);sections=prods+[P,psi,W04]
pairs=[(i,j)for i in range(24)for j in range(i,24)]
products=[I.reduce(sections[i]*sections[j])for i,j in pairs]
mons=sorted({m for f in products for m in f.monomials()},key=str);known=set(mons)
M=matrix(QQ,[[f.monomial_coefficient(m)for m in mons]for f in products]);rr=list(M.transpose().pivots());B=M.matrix_from_rows(rr);cols=list(B.pivots());inv=B.matrix_from_columns(cols).inverse();assert len(rr)==96
print('Independent changedfiber productrank96',M.dimensions(),flush=True)
receipts=[]
for Hamiltonian,name in [(H,'H'),(G,'G')]:
 d=[poisson(Hamiltonian,z)for z in sections]
 for i in range(24):
  for j in range(i+1,24):
   W=I.reduce(d[i]*sections[j]-d[j]*sections[i]);assert set(W.monomials())<=known
   v=vector(QQ,[W.monomial_coefficient(m)for m in mons]);coeff=vector(QQ,[v[k]for k in cols])*inv;assert coeff*B==v
   receipts.append(dict(Hamiltonian=name,pair=[i,j],basis_coefficients=[str(c)for c in coeff]))
 print(name,'verified',len(receipts),flush=True)
out=dict(schema='Theory430IndependentDGRWronskians-v1',status='PASS',independent_definition_pin=dict(path=str(definition_path.relative_to(D.parents[2])),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),fiber=dict(H=h,G=g,source_smoothness_discriminant=g*(3*h*h+2*g)),repaired_sections=24,quadratic_products=300,coefficient_matrix_shape=list(M.dimensions()),quadratic_product_rank=96,wronskian_checks=len(receipts),basis_product_pairs=[list(pairs[k])for k in rr],coefficient_receipts=receipts,interpretation='Every H/G chart-derivative numerator lies in the quadratic span of the repaired24sections on this actual changedfiber. Given the source section-membership and projectiveembedding inputs, the derivations extend to regular vectorfields on that projectiveimage; this is a fiber-specific algebraic extension certificate.',guards=['Only H2G5 independently reconstructed here; root H1G1 result is a separate input.','No all-parameter coefficient theorem, original DGR-to-CM3 marking, native Source/RDIC dynamics comparison, or general Hodge claim.','Sourcepoleorder/embedding and smoothness statements are consumed at source authority; this computation does not independently verify the full projectiveideal.'],automatic_promotions=0)
(D/'dgr-wronskian-review-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(receipts),'changedfiber wronskian identities',flush=True)
