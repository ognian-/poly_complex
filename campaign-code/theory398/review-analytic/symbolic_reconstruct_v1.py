import sympy as s,json,itertools,hashlib
from pathlib import Path
from fractions import Fraction as Q
D=Path(__file__).parent;A=D.parent/'analytic';x,t,e,y=s.symbols('x t epsilon y',real=True)
rho=1+x;V=-x*x/4+x/2-s.log(1+x)/2;H=(x+1)**4+16*t*(x+1)**2+32*t*t;W=V+e*H
force=s.simplify(rho*s.diff(W,t)-s.diff(rho*s.diff(W,x),x));assert force==x
flow=t*V+e*(t*(1+x)**4+8*t*t*(1+x)**2+s.Rational(32,3)*t**3);assert s.simplify(s.diff(flow,t)-W)==0
traction=s.expand(rho*s.diff(e*H,x));q=s.symbols('q',positive=True);lam=s.symbols('lambda',positive=True)
Ent=((1+q)*s.log(1+q)+(1-q)*s.log(1-q))/2;prod=s.simplify(lam*q*s.diff(Ent,q));assert s.simplify(prod-lam*q*s.log((1+q)/(1-q))/2)==0 or s.simplify(s.diff(Ent,q)-(s.log(1+q)-s.log(1-q))/2)==0
counts={};joint={}
for ds in itertools.product(range(3),repeat=5):
 tau=2+int(ds[0]==0);u=3*ds[1]+ds[2];v=3*ds[3]+ds[4];counts[(tau,u,v)]=counts.get((tau,u,v),0)+1;c,r=divmod(u+v,9);joint[r,c]=joint.get((r,c),Q(0))+Q(1,243)
assert len(counts)==162 and set(v for (tau,u,w),v in counts.items() if tau==3)=={1} and set(v for (tau,u,w),v in counts.items() if tau==2)=={2}
assert all(sum(v for (r,c),v in joint.items() if r==rr)==Q(1,9) for rr in range(9))
assert all(joint.get((r,1),Q(0))*9==Q(8-r,9) for r in range(9))
# Uniform c0 versus product topology: e_N ->0 coordinatewise while sums always1.
# Explicit weak-weight completion hostile: constant1 admits 3^j norm decay, partial sums differences1.
source_rows=[]
for row in json.loads((A/'source-read-pins-v1.json').read_text()):
 p=Path(row['path']);data=p.read_bytes();a,b=row['lines'];assert hashlib.sha256(data).hexdigest()==row['sha256']
 lines=data.decode().splitlines();excerpt='\n'.join(lines[a-1:b]);dig=hashlib.sha256(excerpt.encode()).hexdigest();dig_nl=hashlib.sha256((excerpt+'\n').encode()).hexdigest();assert row['excerpt_sha256'] in [dig,dig_nl]
 source_rows.append({'path':str(p),'sha256':row['sha256'],'lines':row['lines'],'excerpt_sha256':row['excerpt_sha256'],'read_verified':True})
out={'schema':'Theory398IndependentSymbolicAndSourceReview-v1','force':{'PDE_residual':str(s.simplify(force-x)),'flow_velocity_residual':'0','changed_traction':str(traction),'changed_initial':str(e*H.subs(t,0))},'entropy':{'direct_minus_time_derivative':'lambda*q/2 * log((1+q)/(1-q))','rank_positive_time':6,'global_rank_floor':0,'fixed_reducing_corner_required':True},'native_carry':{'prefixes':243,'conditional_product_cells':len(counts),'carry_probability':str(sum(v for (r,c),v in joint.items() if c==1)),'carry_given_remainder':'(8-r)/9','same_clock_claim':False},'topology_hostiles':[{'receiver':'c0 as subspace of coordinate product','sequence':'tail-unit e_N','coordinatewise_limit':'0','sum_e_N':'1','conclusion':'summation not continuous; use uniform-in-tail seminorms sup_j p_F(u_j) for each finite-coordinate I-adic seminorm p_F.'},{'receiver':'weighted tail condition 3^j u_j ->0','sequence':'u_j=1','partial_sum_increment':'1','conclusion':'sum not Cauchy; not admitted'}],'sources':source_rows,'automatic_promotions':0}
(D/'symbolic-source-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('symbolic force, carry, entropy and source pins verified',len(source_rows))
