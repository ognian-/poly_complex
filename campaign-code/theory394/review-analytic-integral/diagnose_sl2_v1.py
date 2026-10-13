import json
from sage.all import ZZ,matrix
x=json.load(open('campaign-code/theory394/integral-history/sl2-actual-module-v1.json'))
for r in x['homology']:
 d1=matrix(ZZ,r['d1']);d2=matrix(ZZ,r['d2']);Z=d1.transpose().right_kernel_matrix().row_module().basis_matrix();Q=matrix(ZZ,[Z.row_module().coordinate_vector(v)for v in d2.rows()]).transpose();S,U,V=Q.smith_form()
 print(r['group'],'reported',r['H1_torsion'],'computed',[abs(v)for v in S.diagonal()if abs(v)>1], 'Zeq',Z==matrix(ZZ,r['kernel_basis']),'Qeq',Q==matrix(ZZ,r['relation_coordinates']),flush=True)
