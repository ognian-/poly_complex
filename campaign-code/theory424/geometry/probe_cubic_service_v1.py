from sage.all import *
from pathlib import Path
import json
from cubic_inverse_v1 import inverse,forward
D=Path(__file__).parent;rows=[]
for b,U in [([2,1,-3,2,1,3,4,2],matrix(QQ,[[1,2,0,0],[0,1,3,0],[0,0,1,4],[0,0,0,1]])),([-1,2,3,-2,2,1,-3,4],matrix(QQ,[[0,1,0,0],[1,0,0,0],[0,0,2,1],[0,0,0,1]]))]:
 M=U*forward(b);r=inverse(M);assert r['status']=='PASS' and list(map(QQ,r['parameters']))==b;r['changed_basis']=list(map(list,U));rows.append(r);print('pass',b,r['macaulay_multiplier_degree'],flush=True)
reject=[]
for kwargs in [dict(coefficient_basis=zero_matrix(QQ,4,21)),dict(coefficient_basis=identity_matrix(QQ,4)),dict(coefficient_basis=forward([0]*8),receiver='unmarked-equations')]:
 try:inverse(**kwargs);raise AssertionError('hostile accepted')
 except ValueError as e:reject.append(str(e))
(D/'cubic-service-output-v1.json').write_text(json.dumps(dict(schema='Theory424CubicInverseValidation-v1',status='PASS',changed_valid=rows,hostile_rejections=reject,standalone_callable=True,native_composable=False,automatic_promotions=0),indent=2,default=str)+'\n')
