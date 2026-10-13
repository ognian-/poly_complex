import json
from sage.all import ZZ,QQ,matrix
x=json.load(open('campaign-code/theory394/integral-history/sl2-actual-module-v1.json'))
for r in x['homology']:
 d1=matrix(ZZ,r['d1']);d2=matrix(ZZ,r['d2']);Z=d1.transpose().right_kernel_matrix().row_module().basis_matrix();oldZ=matrix(ZZ,r['kernel_basis']);Q=matrix(ZZ,[Z.row_module().coordinate_vector(v)for v in d2.rows()]).transpose();S,U,V=Q.smith_form()
 print(r['group'],'d1rank',d1.rank(),'oldZboundaryzero',not bool(oldZ*d1),'oldZrank',oldZ.rank(),'newZrank',Z.rank(),'oldSmith',[v for v in oldZ.smith_form()[0].diagonal()],flush=True)
 if not bool(oldZ*d1):
  T=matrix(ZZ,[Z.row_module().coordinate_vector(v)for v in oldZ.rows()]);print('old in new det',T.det(),'old d2?',all(v in oldZ.row_module()for v in d2.rows()),'newSmithdiag',list(S.diagonal()),flush=True)
 print('savedQSmith',list(matrix(ZZ,r['relation_coordinates']).smith_form()[0].diagonal()), 'savedS',matrix(ZZ,r['smith']).diagonal(),flush=True)
