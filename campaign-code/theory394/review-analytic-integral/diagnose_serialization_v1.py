import json
from sage.all import ZZ,matrix
x=json.load(open('campaign-code/theory394/review-analytic-integral/sl2-actual-module-v1.json'))
for r in x['homology']:
 print(r['group'],'raw serialized kernel',not bool(matrix(ZZ,r['kernel_basis'])*matrix(ZZ,r['d1'])),flush=True)
