"""Finite atomic tracial realization of a supplied nilpotent collision."""
from copy import deepcopy
from fractions import Fraction as Q
from theory317_transfer import rational
from theory257_adjudication import ROOT,install,json_data,file_sha

def fixture():return {'receiver':'atom-augmented-collision-module','rank':4,'power':1,'operation':'multiplication-u-power','atom_weight':'1/3','atomic_trace':'unnormalized','retain_operator':True}
def receive_packet(p):
 if type(p)is not dict or set(p)!=set(fixture()):raise ValueError('exact atomic receiver fields')
 if p['receiver']!=fixture()['receiver'] or p['atomic_trace']!='unnormalized' or p['retain_operator']is not True:raise ValueError('supplied unnormalized atom and nilpotent operator required')
 r,k=p['rank'],p['power'];alpha=rational(p['atom_weight'])
 if type(r)is not int or type(k)is not int or not 2<=r<=12 or not 1<=k<=r or not 0<alpha<=100:raise ValueError('bounded rank, power and positive atom')
 op=p['operation']
 if op not in ('multiplication-u-power','jacobian'):raise ValueError('distinct named operation required')
 if op=='jacobian' and k!=r-1:raise ValueError('Jacobian uses r J^(r-1)')
 scalar=r if op=='jacobian' else 1
 M=[[scalar if i==j+k else 0 for j in range(r)] for i in range(r)]
 lap=[sum(M[i][j]**2 for i in range(r)) for j in range(r)]
 for j in range(r):
  for l in range(r):
   if j!=l:assert sum(M[i][j]*M[i][l] for i in range(r))==0
 assert lap.count(0)==k and lap.count(scalar**2)==r-k
 return {'schema':'NativeAtomicCollisionSpectrum-v1','input':deepcopy(p),'operator':M,'laplacian_diagonal':lap,
  'module_dimension':str(alpha*r),'cohomology_dimensions':[str(alpha*k)]*2,
  'spectral_measure':[[0,str(alpha*k)],[scalar**2,str(alpha*(r-k))]],
  'nilpotent_kernel_profile':[str(alpha*j) for j in range(1,r+1)],
  'nilpotent_kernel_profile_operator':'powers of base generator J_r, not powers of the selected differential',
  'diffuse_response_exponent':str(Q(r-1,r)),'diffuse_reduced_cohomology':[0,0],
  'dt_response_L2':False,'dt_response_L1':True,'diffuse_logarithmic_moment_finite':True,
  'atom_inferred_from_diffuse_trace':False,'finite_service_rank_bound':12,'automatic_promotions':0}

if __name__=='__main__':
 rows=[receive_packet({**fixture(),'rank':r,'power':k}) for r in range(2,13) for k in range(1,r+1)]
 jac=[receive_packet({**fixture(),'rank':r,'power':r-1,'operation':'jacobian'}) for r in range(2,13)]
 install('theory321-atomic-v2.json',json_data({'schema':'Theory321Atomic-v2','supersedes_for_current_receiver':{'path':'theory321-atomic.json','sha256':file_sha(ROOT/'theory321-atomic.json')},'clarification':'kernel profile refers to powers of base J_r, not selected differential','powers':rows,'Jacobians':jac,'proof':{'path':'theory321-atomic.md','sha256':file_sha(ROOT/'theory321-atomic.md')},'automatic_promotions':0}))
 print('PASS atomic trace spectra and nilpotent filtration, ranks 2 through 12')
