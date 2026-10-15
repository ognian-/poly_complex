"""Exact linear compilation of the reviewed24 section recipes with old90.

This exports arithmetic data; root mathematical admission is separate.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
oldp=Path('campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json')
pairp=D/'pair-relation-span-v4.json'; cof=D/'cofactor-catalog24-v1.json'
old=json.loads(oldp.read_bytes());new=json.loads(pairp.read_bytes())
A=matrix(ZZ,old['relation_basis']);B=matrix(ZZ,[r['vector']for r in new['selected']]);H=A.stack(B)
C=matrix(ZZ,old['NS_class_matrix'])
assert H.nrows()==H.rank()==114 and H*C==0 and H.row_module().index_in(H.row_module().saturation())==1
piv=H.pivots();P=H.matrix_from_columns(piv);inv=P.inverse()
E=matrix(ZZ,old['relation_function_exponents']);F=matrix(ZZ,old['function_divisors'])
assert E*F==A
def rows(M):return [[int(x) for x in row] for row in M]
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory416Principal114Compilation-v1',status='EXACT_LINEAR_COMPILATION_PENDING_ROOT_ADMISSION',automatic_promotions=0,pins=[pin(x)for x in [oldp,pairp,cof,Path(__file__)]],relation_basis=rows(H),pivot_columns=list(map(int,piv)),pivot_matrix_inverse=[[str(x)for x in row]for row in inv],NS_class_matrix=rows(C),old_relation_function_exponents=rows(E),old_function_divisors=rows(F),old_homogeneous_weights=old['homogeneous_weights'],old_generator_functions=old['generator_functions'],new_function_divisors=rows(B),cofactor_recipe_source=pin(cof),new_relations=[dict(index=i,positive=x['positive'],negative=x['negative'],effective_support=x['effective_support'])for i,x in enumerate(new['selected'])],rank=114,full_relation_rank=174,free_residual_rank=60,full_subcatalog132_domain=True,guards=['Actual retained192divisor receiver and places only.','Cofactor nonvanishing plus the separate K3 geometric divisor proof is required, not this matrix compilation alone.','No full192 construction, original312 comparison or native grammar composition.'])
(D/'principal114-compilation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact114 basis and rational coordinate inverse',flush=True)
