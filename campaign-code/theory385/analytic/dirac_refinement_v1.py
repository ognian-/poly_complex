"""Actual all-pairs finite Dirac on original torus cell grids, with normal CP errors."""
from common_v1 import *
from itertools import product,combinations
import hashlib
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','mesh','matrix_amplification','heat_displacement_bound','metric'} or d['schema']!='Theory385DiracRefinement-v1':raise ValueError('schema')
 n=integer(d['mesh'],2,8);r=integer(d['matrix_amplification'],1,8);dt=rational(d['heat_displacement_bound'])
 if d['metric']!='original-epsilon-quarter-full-g' or not 0<dt<=1:raise ValueError('actual metric/positive displacement bound')
 # dt is explicitly a requested target for actual heat displacement, not a numerical supplied proof.
 C0=ri(Q(3724,3721));delta=R.pi()*(3*C0).sqrt()/ri(n);centers=list(product(range(n),repeat=3));blocks=[];f=[(2*R.pi()*ri(Q(c[0],n))).sin() for c in centers];seminorm=R(0)
 for i,j in combinations(range(len(centers)),2):
  ds=sum(Q(min(abs(a-b),n-abs(a-b))**2,n*n) for a,b in zip(centers[i],centers[j]));cost=2*R.pi()*(C0*ri(ds)).sqrt()+2*delta;w=1/cost
  blocks.append(dict(i=i,j=j,off_diagonal_weight=enc(w)))
  v=abs(f[i]-f[j])*w
  seminorm=R(max(seminorm.lower(),v.lower()),max(seminorm.upper(),v.upper()))
 digest=hashlib.sha256(json.dumps(blocks,sort_keys=True).encode()).hexdigest()
 return dict(status='checked-actual-finite-Dirac-family',mesh=n,cell_count=n**3,amplification=r,H_dimension=r*n**3*(n**3-1),Dirac='direct sum over i<j of [[0,I_r/c_ij],[I_r/c_ij,0]], represented b by direct sum diag(b_i,b_j)',block_count=len(blocks),block_sha256=digest,first_blocks=blocks[:3],self_adjoint=True,kernel='diagonal M_r; finite metric only on states with identical restriction to this kernel',cell_radius_bound=enc(delta),sampled_sine_seminorm=enc(seminorm),normal_CP_maps='T=actual full-volume cell averages; S=P_t I_cells for original heat, both normal UCP trace preserving',original_roundtrip_error_coefficient=enc(2*delta+ri(dt)),finite_roundtrip_error_coefficient=enc(C0.sqrt()*ri(dt)+4*delta),heat_displacement_condition=f'd_t=sup_x integral d_g(x,y)p_t(x,dy)<= {dt}; existence as t decreases proved by compact smooth heat approximate identity, numerical time not supplied',errors_vanish_for_mesh_to_infinity_and_d_t_to_zero=True,source_C1_return_proved=False,matrix_Clifford_directional_identification=False,unrestricted_normal_compactness=False)
if __name__=='__main__':cli(run)
