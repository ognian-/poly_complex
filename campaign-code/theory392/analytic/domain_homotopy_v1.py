import json
from pathlib import Path
from sage.all import QQ,matrix,identity_matrix,block_matrix,zero_matrix
D=Path(__file__).parent
rows=[]
for N in [3,5]:
 T=matrix(QQ,N,N,lambda i,j:3**(3-i%2)if j==i+1 else 0);H=(identity_matrix(QQ,N)-T).inverse();unbounded=matrix.diagonal([QQ(3)**(-j)for j in range(N)]);RH=H.tensor_product(identity_matrix(QQ,N));SD=identity_matrix(QQ,N).tensor_product(unbounded)
 assert RH*SD==SD*RH
 rows.append({'truncation':N,'tensor_commutator_zero':True,'max_3adic_operator_norm':'3^'+str(N-1)})
out=dict(rows=rows,closed_domain='DomD={x in c0(Q3):(3^-j*x_j) in c0(Q3)} with graphnorm',infinite_argument='H shifts row coordinate only and has uniform3adic coefficients, so preservesD graphnorm and commutes withD; horizontal contraction totalizes through finiteRoos width2',hostile={'x_j':'3^j','x_in_c0':True,'Dx_j':'1','Dx_in_c0':False},coefficient_guard='Q3 closed-operator companion is separate from integralZ3 nonzero-differential complex',original_Ainf_topology_repaired=False,automatic_promotions=0,native_composition=False)
(D/'domain-homotopy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
