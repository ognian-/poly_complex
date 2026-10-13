import json
from sage.all import ZZ,matrix
x=json.load(open('campaign-code/theory394/integral-history/sl2-actual-module-v1.json'));b,g=x['homology'];F=matrix(ZZ,x['chain1_inclusion']);print('inclusiond1',F*matrix(ZZ,g['d1'])==matrix(ZZ,b['d1']))
for r in [b,g]:
 a=matrix(ZZ,r['kernel_basis'])*matrix(ZZ,r['d1']);print(r['group'],'kernel_residual_rank',a.rank(),'nonzero_entries',[(i,j,int(a[i,j]))for i in range(a.nrows())for j in range(a.ncols())if a[i,j]][:15])
