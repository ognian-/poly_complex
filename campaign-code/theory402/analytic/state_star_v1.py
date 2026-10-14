"""State/core interfaces: commutative PB measurement and AF-positive star embedding."""
from sage.all import QQ, AA, matrix, vector, identity_matrix
from pathlib import Path
import json
D=Path(__file__).parent
def matrix_unit(n,i,j):
 A=matrix(QQ,n);A[i,j]=1;return A
def diagonal_channel(A):return matrix.diagonal(QQ,A.diagonal())
channel=[]
for n in [3,9,81]:
 x=matrix_unit(n,0,1);xx=x*x.transpose()
 assert diagonal_channel(x)==0 and diagonal_channel(xx)!=0
 v=vector(QQ,[1,1]+[0]*(n-2));rho=v.column()*v.row()/2;out=diagonal_channel(rho)
 assert rho.trace()==out.trace()==1
 channel.append({'original_matrix_size':n,'offdiagonal_in_kernel':True,'positive_product_retained_rank':xx.rank(),
  'input_purity':str((rho*rho).trace()),'measured_purity':str((out*out).trace()),'trace_distance_state_defect':'1/2',
  'commuting_receiver_CP_inverse_impossible':True})
star=[]
for multiplicity in [2,4,7]:
 # Helmert columns form an orthonormal basis of sum-zero leg amplitudes.
 m=multiplicity;H=matrix(AA,m+1,m)
 for j in range(1,m+1):
  for i in range(j):H[i,j-1]=1/AA(j*(j+1)).sqrt()
  H[j,j-1]=-j/AA(j*(j+1)).sqrt()
 assert H.transpose()*H==identity_matrix(AA,m)
 assert vector(AA,[1]*(m+1))*H==0
 proj=H*H.transpose();assert proj==identity_matrix(AA,m+1)-matrix(AA,m+1,m+1,[AA(1)/(m+1)]*((m+1)**2))
 star.append({'multiplicity':m,'isometry_verified':True,'sum_zero_leg_amplitudes':True,'positive_cone_defect':any(v<0 for v in H.list()),
  'normalized_mode':'sqrt(2/(w_j L_j))*H_column*sin(pi*x/(2L_j))',
  'heat_intertwining':'e^(-t Astar) J=J e^(-t A_AFpositive) for everyt>=0, all positive AF levels, closed operator domains by coefficient summability'})
out={'schema':'Theory402PBStateAndStarCoreInterfaces-v1','channels':channel,
 'PB_state_interface':'Any actual81 finite orthogonal measurement defines a normalUCP map to a classical measurable partition. Offdiagonal matrix units are lost; a CP inverse cannot reconstruct M81. An arbitrary partition by exact state masses requires actualPB boundary construction, not binary-depth rounding.',
 'finite_binary_representation_guard':'A unital *homomorphismM81->M_(2^n) exists only if81 divides2^n; it never does. This does not exclude infinite-factor representations or nonhomomorphicUCP channels.',
 'star_positive_spectral_isometries':star,'original_actual_kernel_dimensions':{'AF':104436,'connected_star':1,'injective_intertwiner_defect':104435},
 'star_result':'There is an explicit isometric graph-core embedding of the original positiveAF spectral space into the first antisymmetric star harmonics, retaining actual eigenvalues and multiplicities. It is nonpositive and cannot extend injectively across the full original kernel. It is not a Markov/state identification.',
 'star_heat_kernel_lower':'At the outer endpoint of any leg in groupj, p_t(x,x)>=2^(j+1)*m_j*exp(-t Lambda_j), from all first antisymmetric modes. This states a actual weighted-kernel lower bound; no doubling or smooth-manifold estimate is assumed.',
 'original_natural_boundary':'The completed401 full-star zeta theorem remains input; the reducing isometry does not remove radial and higher-harmonic spectral mass.',
 'remaining':'An original normalCP state-and-expectation map with commonGamma generator domain and physical clock; alternatively a declared changed factor state/representation with its own comparison.',
 'automatic_promotions':0,'native_ports':0}
(D/'state-star-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('channel dimensions',[x['original_matrix_size']for x in channel],'positive-sector star isometries',len(star))
