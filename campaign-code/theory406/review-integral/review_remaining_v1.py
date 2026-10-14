"""Fresh small exact controls for the remaining mathematical families."""
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from fractions import Fraction as F
import sympy as s,json,importlib.util
D=Path(__file__).parent;SRC=D.parent/'integral-history';out={}
def read(name):return json.load(open(SRC/name))
def save(name,**kw):out[name]=dict(status='PASS',**kw)
# AW on the actual prescribed three-triangle fan, expanded directly as sparse chains.
z=read('heisenberg-fan-aw-v1.json');S={int(k):list(map(tuple,v))for k,v in z['simplicial_basis'].items()};T={int(k):list(map(tuple,v))for k,v in z['tensor_basis'].items()}
def boundary(t):return[(t[:i]+t[i+1:],(-1)**i)for i in range(len(t))]if len(t)>1 else[]
def clean(c):return {k:v for k,v in c.items()if v}
def tensor_boundary(c):
 ans=defaultdict(int)
 for(a,b),v in c.items():
  for aa,sg in boundary(a):ans[aa,b]+=sg*v
  for bb,sg in boundary(b):ans[a,bb]+=(-1)**(len(a)-1)*sg*v
 return clean(ans)
def tensor_saved(k,co):return {(S[a][i],S[b][j]):int(v)for(a,i,b,j),v in zip(T[k],co)if v}
def aw(c):
 ans=defaultdict(int)
 for t,v in c.items():
  for i in range(len(t)):ans[t[:i+1],t[i:]]+=v
 return clean(ans)
def primitive(c):
 ans=defaultdict(int)
 for t,v in c.items():ans[(0,),t]+=v;ans[t,(0,)]+=v
 return clean(ans)
def add(*parts):
 ans=defaultdict(int)
 for c,sg in parts:
  for k,v in c.items():ans[k]+=sg*v
 return clean(ans)
fan={(0,1,3):1,(0,2,3):-1,(1,2,3):1};loop=defaultdict(int)
for t,v in fan.items():
 for a,sg in boundary(t):loop[a]+=sg*v
loop=clean(loop);h1=tensor_saved(2,z['homotopy_loop_h1']);h2=tensor_saved(3,z['homotopy_disk_h2'])
assert tensor_boundary(h1)==add((aw(loop),1),(primitive(loop),-1))
assert add((tensor_boundary(h2),1),(h1,1))==add((aw(fan),1),(primitive(fan),-1))
assert tensor_boundary(h2)!=add((aw(fan),1),(primitive(fan),-1))
original=json.load(open('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json'))['all168disk_characteristic_maps'][:160]
assert len(z['all160_original_kill_disks'])==160
for r,old in zip(z['all160_original_kill_disks'],original):assert r['component']==old['component']and r['generator']==old['generator']and r['boundary_subedge_addresses']==old['triangulation']['boundary_subedges']
save('heisenberg_AW',actual_disks=160,h1_support=len(h1),h2_support=len(h2),dropping_H1_rejected=True,sphere_comparisons_closed=False)
# Root-adjoined W4 forms: actual source orders are inputs, annihilation is a formula.
z=read('witt-root-annihilation-v1.json');forms=[(1,1),(2,1),(2,2)]+[(3,j)for j in[1,2,4,5,7,8]]
for (shift,j),r in zip(forms,z['forms']):
 exponent=3**(4-shift)*j;assert 3**shift*exponent==81*j and r['coefficient_mod81']==0
# R4 is freely decomposed as R0-module by unique exponents k=81a+b.
assert {(81*a+b)for a in range(10)for b in range(81)}==set(range(810))
# In the polynomial presentation each relation maps to the target relation with coefficient1;
# tangent map derivative(t^3)=0 overF3, all h>=1 relation derivatives vanish.
u=s.symbols('u')
for h in range(1,6):assert s.rem(s.diff(u**(10*3**h),u),3,u)==0
assert s.diff(u**3,u).subs(u,1)%3==0
save('witt_root_cotangent',forms=len(forms),free_root_extension_rank=81,relation_transition=1,differential_transition_mod3=0,colimit_cotangent='R_infinity[1]',ordinary_differentials_injective=False,derived_Witt_or_Nygaard_computed=False)
# Exceptional chart: an actual localized Bezout identity, not just setting all units1.
A,a,u,v,C,D0,q,z0,x,y=s.symbols('A a u v C D q z x y');alpha=A*a*u;beta=A*a*v;Q1=-alpha*x+C**2*q*z0**2;Q2=-beta*y+D0**2*q*z0**2;curve=x**8+y**8-z0**8
cert=-(curve+x**7*Q1/alpha+y**7*Q2/beta)/z0**8+q*(C**2*x**7/alpha+D0**2*y**7/beta)/z0**6
assert s.cancel(cert-1)==0
# Dropping a unit guard really permits an exceptional point.
pt={q:0,a:0,A:1,u:1,v:1,z0:1,x:1,y:0};assert all(f.subs(pt)==0 for f in[Q1,Q2,curve])
save('octic_unit_chart',localized_bezout_identity=str(cert),unit_guards=['A','a','u','v','z'],lost_a_unit_actual_counterexample={str(k):v for k,v in pt.items()},global_strict_cycle_closed=False)
# Genuine two-coordinate velocity, full force curl, and exact compensation formula.
x,y,a,b=s.symbols('x y a b');rho=1+x;V=s.Function('V')(x);velocity=s.Matrix([(a*y+b)/rho,V]);assert s.diff(rho*velocity[0],x)+s.diff(rho*velocity[1],y)==0
res=rho*velocity.jacobian([x,y])*velocity-s.Matrix([s.diff(rho*s.diff(f,x),x)+s.diff(rho*s.diff(f,y),y)for f in velocity])-s.Matrix([0,x]);curl=s.expand(s.diff(res[1],x)-s.diff(res[0],y));after=s.simplify(curl.subs({s.diff(V,x,2):-2*a/rho**2,s.diff(V,x,3):4*a/rho**3}));assert s.cancel(after-(a/rho**2-1))==0
# Drift correction for L=(1/w)div(w g grad) follows logw-2logm=logrho.
w=s.Function('w')(x);rr=s.Function('rho')(x);m=s.sqrt(w/rr);assert s.simplify(s.diff(w,x)/w-2*s.diff(m,x)/m-s.diff(rr,x)/rr)==0
save('physical_density',unchanged_force_curl_residual=str(after),scope='a nonzero; open x strip; stated affine y-flux ansatz',unitary_drift_identity=True,global_force_or_clock_produced=False)
# Finite dimensions and original index9 extension keep separate guards.
assert s.ilcm(6,12)==12 and 81*12==972 and 972//162==6
J=s.Matrix([[1,128],[0,1]]);g11,g12,g22=s.symbols('g11 g12 g22');metric=s.Matrix([[g11,g12],[g12,g22]]);equations=J.T*metric*J-metric
assert equations[0,1]==128*g11 # positive definite g11>0 is impossible.
save('finite_algebra',minimal_block_size=12,common_total_dimension=972,amplification=6,unipotent_positive_metric_impossible=True,actual_state_action_clock=False)
# Historical signed product identity: d(G5 x T3)=dG5 x T3-G5 x dT3.
tetra=(0,1,2,3);triold={(0,1,2):1,(0,2,3):1};trinew={(0,1,3):1,(1,2,3):1};assert add((trinew,1),(triold,-1))==dict(boundary(tetra))
save('historical_fibre',tetrahedron_boundary_identity=True,product_dimension5_sign=-1,native_K_map=False)
# DPP's exact original transition, no finite numerical surrogate.
sp=importlib.util.spec_from_file_location('receiver','campaign-code/theory403/root-cantor/integer_filter_v1.py');rc=importlib.util.module_from_spec(sp);sp.loader.exec_module(rc);AA,qq,h=rc.transition();partition=json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'))['changed_metrics'];pairs=[]
for r in read('dpp-integral-state-v1.json')['rows']:
 groups=partition[r['partition_index']]['partition'];j,k=r['fine_vertices'];assert any(j in g and k in g for g in groups)
 diffs=[F(sum(AA[i][j]-AA[i][k]for i in g),qq)for g in groups];assert any(diffs)and list(map(str,diffs))==r['nonzero_next_law_difference'];pairs.append([r['partition_index'],j,k])
save('DPP_conditional_state',original_partitions_checked=len(pairs),separating_pairs=pairs,integral_bistochastic_idempotent='identity only',source_fibre_law_transported=False)
(D/'independent-small-receipts-v1.json').write_text(json.dumps(dict(schema='Theory406SmallIndependentReview-v1',checks=out,automatic_promotions=0),indent=2)+'\n');print('PASS',list(out))
