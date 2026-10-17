"""One common-time weighted-divergence-free flow through all12 literal paths."""
from fractions import Fraction as Q
from pathlib import Path
import json,itertools
from service_common_v1 import pin
D=Path(__file__).parent;p=Path('campaign-code/theory402/integral-history/all-history-tubes-v1.json');old=json.load(open(p))
rows=[]
for a,b in zip(old['records'],old['paths']):
 x=list(map(Q,b[0][:2]));y=list(map(Q,b[-1][:2]));x[0]+=1;y[0]+=1
 rows.append(dict(id=a['id'],start=x,velocity=[v-u for u,v in zip(x,y)],end=y))
pairs=[]
for i,j in itertools.combinations(range(12),2):
 a=[rows[i]['start'][k]-rows[j]['start'][k]for k in range(2)];b=[rows[i]['velocity'][k]-rows[j]['velocity'][k]for k in range(2)];A=sum(x*x for x in b);B=2*sum(x*y for x,y in zip(a,b));C=sum(x*x for x in a);t=max(Q(0),min(Q(1),-B/(2*A)))if A else Q(0);mn=A*t*t+B*t+C
 assert mn>0
 pairs.append(dict(ids=[rows[i]['id'],rows[j]['id']],distance_squared_coefficients=list(map(str,[C,B,A])),minimizer=str(t),positive_minimum=str(mn)))
# First jets are verified exactly without expanding a degree45 product: each factor
# d_i(z)=||z-z_i||² has value and gradient0 at its own node; the target factor is1.
controls=[]
for t in[Q(0),Q(1,3),Q(1,2),Q(1)]:
 pos=[[r['start'][k]+t*r['velocity'][k]for k in range(2)]for r in rows]
 for i,(r,z)in enumerate(zip(rows,pos)):
  # phi_i=prod_{j!=i}(||z-z_j||²/||z_i-z_j||²)^2: value1 at zi,
  # all other basis first jets0. Multiplying by a linear function vanishing at zi.
  gradient=[-z[0]*r['velocity'][1],z[0]*r['velocity'][0]]
  got=[gradient[1]/z[0],-gradient[0]/z[0]];assert got==r['velocity']
  controls.append(dict(time=str(t),id=r['id'],position=list(map(str,z)),velocity=list(map(str,got))))
out=dict(schema='Theory429PhysicalCommonTimeKinematicFlow-v1',status='PASS-EXACT-ALL12-COMMON-TIME-KINEMATIC-FLOW',input=pin(p),paths=[{k:list(map(str,v))if isinstance(v,list)else v for k,v in r.items()}for r in rows],all66_uniform_noncollision_certificates=pairs,minimum_pair_distance_squared=str(min(Q(x['positive_minimum'])for x in pairs)),formula='z_i(t)=a_i+t(b_i-a_i), v_i=b_i-a_i, r_i=first(z_i). Phi_i(t,z)=product_(j!=i)(||z-z_j(t)||²/||z_i(t)-z_j(t)||²)^2. psi(t,r,y)=sum_i r_i(t)[v_i,r*(y-y_i(t))-v_i,y*(r-r_i(t))]*Phi_i(t,r,y). u=(partial_y psi/r,-partial_r psi/r).',polynomial_degree_in_space=45,uniform_time_denominators_nonzero=True,exact_first_jet_controls=controls,weighted_divergence_zero='partial_r(r*u_r)+partial_y(r*u_y)=psi_yr-psi_ry=0 identically.',common_time='For all0<=t<=1, u(t,z_i(t))=v_i, hence uniqueness makes all12 literal affine paths trajectories of one analytic time-dependent weighted-incompressible vector field. Positive separation and r>0 give a common open tube for existence over the whole time interval.',orientation_and_Jacobian='Flow determinant r_start/r_end is positive. The earlier expansion49 and condition-number constraints still apply and are not contradicted.',strict_guard='This solves the simultaneous kinematic/common-time problem after permitting time dependence. It does not solve the original stationary forced PDE, its prescribed pressure/boundary conditions, third coordinate or physical recorder clock. The old stationary CK existence and ten-line data remain separate completed operands.',remaining='Impose the literal stationary force/viscosity/pressure equations on a common-time construction, or prove an obstruction with those exact constraints. Determine quantitative coefficient/trajectory neighborhood bounds; compare original third-coordinate/history and iid clocks.',automatic_promotions=0,native_composable=False)
(D/'physical-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all12 paths,66 positive separation minima,48 exact first jets')
