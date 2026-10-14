from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,math,gzip,importlib.util,re,sys
import mpmath as mp
import sympy as sp
D=Path('campaign-code/theory410/review-breadth');mp.mp.dps=45;checks={}
def read(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def ball(s):
 s=s.strip('[]');a,b=s.split(' +/- ');return mp.mpf(a),mp.mpf(b)
def inside(x,s):a,e=ball(s);return abs(x-a)<=e
# Independent closed transform identity against the defining exponential expectation.
def psi(s):
 z=mp.sqrt(mp.mpf(3)/4*s);return mp.log(z)+mp.euler-mp.cos(z)*mp.ci(z)-mp.sin(z)*(mp.si(z)-mp.pi/2)
rows=[]
for s in [mp.mpc(mp.mpf(1)/8,-mp.mpf(2)/5),mp.mpc(mp.mpf(1)/3,-mp.mpf(7)/5)]:
 direct=mp.quad(lambda y:mp.exp(-y)*mp.log(1+mp.mpf(3)/4*s/y**2)/2,[0,mp.mpf(1)/10,1,5,mp.inf]);err=abs(direct-psi(s));assert err<mp.mpf('1e-38');rows.append({'s':str(s),'error':str(err)})
# A fresh inverse transform comparison; numerical agreement remains separate from Arb authority.
r=read('campaign-code/theory410/analytic/density-positive-output-v1.json');u=mp.mpf(r['request']['u']);x=mp.mpf(r['request']['x']);density=mp.invertlaplace(lambda s:mp.exp(-u*psi(s)),x,method='dehoog');assert inside(density,r['value_ball'])
checks['inverse_density']={'defining_transform_checks':rows,'independent_dehoog_density':str(density),'inside_frozen_Arb_ball':True,'authority':'floating independent corroboration; rigorous inversion is the finite-measure Fourier proof plus Arb/tail receipt','tail_formula':'exp(ax)*2^(j/2)*(4/3)^(u/2)*exp(-u gamma)*T^(j+1-u/2)/(pi*(u/2-j-1))'}
# Evaluate third derivative envelope exactly up to exp(-1); supports the declared 100000 bound.
z=sp.symbols('z');low=sp.Poly(((z+2)**3+9*(z+2)+4)*(2+3*z),z);lowbound=12*sum(v*sp.factorial(k[0])/sp.Rational(9,10)**(k[0]+1)for k,v in low.terms());high=sp.Poly((z+2)**3+9*(z+2)+4,z);highbound=24*sum(v*sp.factorial(k[0])*sum(sp.Rational(1,sp.factorial(j))for j in range(k[0]+1))for k,v in high.terms())/sp.E;total=lowbound+highbound;assert total<100000
# Verify interval scalar bound with all displayed upper bounds, conservatively including decimal radii.
chart=read('campaign-code/theory410/analytic/thorin-box-output-v1.json');K,ke=ball(chart['preconditioned_linear_bound']);N,ne=ball(chart['inverse_center_norm']);rho=mp.mpf(1)/400000;defect=(K+ke)*rho+32*(N+ne)*100000*rho*rho;assert defect<mp.mpf('.085351') and (N+ne)/(1-defect)<4648
checks['observer']={'exact_small_tail_envelope_integral':str(lowbound),'large_tail_envelope_integral':str(highbound),'total_bound_approx':str(total.evalf(25)),'third_bound_valid':True,'fresh_upper_defect':str(defect),'inverse_log_upper':str((N+ne)/(1-defect)),'scope':'convex sheared cube only; bounded observer L inverse also uses saved strictly positive lower bound'}
# Exact AF positive-cone witness under three changed strictly positive test functions.
afs=[{'minimum':str(e),'forced_minimum':str(e-F(1,24))}for e in [F(1,200),F(1,80),F(1,36)]];assert all(F(z['forced_minimum'])<0 for z in afs);checks['AF']={'changed_positive_witnesses':afs,'required_cone':'strict order on C(X,Q)','fixed_embedding_only':True}
# Actual Q8 characters, cocycles and cup double-fillers recomputed from the retained quotient table.
a=read('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz');G=sorted({r['left']for r in a['actual_Q8_pair_words']});mul=a['quotient_multiplication'];stored=read('campaign-code/theory410/integral-history/q8-cup-lifts-v1.json');characters=[dict(zip(G,r['character']))for r in stored['degree2_rows']];betas=[]
for ch in characters:
 assert all(ch[mul[g][h]]==(ch[g]+ch[h])%2 for g,h in product(G,repeat=2));b=lambda g,h:(ch[g]+ch[h]-ch[mul[g][h]])//2;bs={(g,h):b(g,h)for g,h in product(G,repeat=2)};assert all(bs[h,k]-bs[mul[g][h],k]+bs[g,mul[h][k]]-bs[g,h]==0 for g,h,k in product(G,repeat=3));betas.append(bs)
for i,j in product(range(2),repeat=2):
 fill=lambda g,h,k:characters[i][g]*betas[j][h,k]
 for g,h,k,l in product(G,repeat=4):assert fill(h,k,l)-fill(mul[g][h],k,l)+fill(g,mul[h][k],l)-fill(g,h,mul[k][l])+fill(g,h,k)==2*betas[i][g,h]*betas[j][k,l]
checks['Q8']={'triple_cocycle_checks':2*8**3,'cup_double_checks':4*8**4,'degree6':'conditional formula using actual periodicity cocycle u; its numerical table remains absent','filtration':'inflation kernel, not quotient lifts'}
# New uniform dispatcher: same exact program and cardinalities, new counts/history/partition.
p=Path('campaign-code/theory410/integral-history/uniform_dispatcher_v1.py');spec=importlib.util.spec_from_file_location('review_uniform',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);runs=[]
for pi,hist in [(2,[0,1,0]),(3,[1,0])]:
 req={'schema':'Theory410UniformRecorderRequest-v1','mode':'history','partition_index':pi,'counts':[1+(i*13+7)%17 for i in range(81)],'history':hist,'conditioned_vertices':[]};r=m.execute(req);pairs=[F(int(a),int(b))for a,b in r['canonical_pairs']];assert sum(pairs[1:82])==1 and pairs[-1]==sum(v*v for v in pairs[1:82]);runs.append({'partition':pi,'history':hist,'steps':r['execution']['steps'],'cardinality_hash':__import__('hashlib').sha256(str(r['execution']['source_initialization']['finite_state_count']).encode()).hexdigest(),'collision':str(pairs[-1]),'likelihood':str(pairs[0])})
assert runs[0]['cardinality_hash']==runs[1]['cardinality_hash'];checks['uniform']={'changed_runs':runs,'domain':'4 retained partitions, histories<=8, integer counts<=1e6','bound_reason':'total filtered count <=81e6*Q^7, nextcount <=81e6*Q^8=M; every pair coordinate <=M^2','authority':'finite intensional transition table and explicit encoding; separately callable, not native grammar'}
# Genuine force and potential identities, evaluated independently symbolically.
x,y,t=sp.symbols('x y t');rho=x+1;A=sp.symbols('A');a=sp.Function('a')(t);b=sp.Function('b')(t);B=sp.Function('B')(t);u=sp.Matrix([a*rho+b/rho,-2*a*y+A*rho*rho+B]);pressure=-a*a*rho**3-(sp.diff(b,t)-a)*rho-(b*b+b)/rho-y;force=rho*(u.diff(t)+u.jacobian([x,y])*u)-sp.Matrix([sp.diff(rho*sp.diff(v,x),x)+sp.diff(rho*sp.diff(v,y),y)for v in u])+sp.Matrix([sp.diff(pressure,x),sp.diff(pressure,y)])-sp.Matrix([0,x]);subs={sp.diff(a,t):2*a*a,sp.diff(B,t):1-2*A*b+2*a*B+4*A};assert all(sp.simplify(v.subs(subs))==0 for v in force);assert sp.simplify(sp.diff(rho*u[0],x)+sp.diff(rho*u[1],y))==0
f=sp.Function('f')(x);g=sp.sqrt(rho)*f;assert sp.simplify((-sp.diff(g,x,2)-g/(4*rho*rho))/sp.sqrt(rho)+sp.diff(rho*sp.diff(f,x),x)/rho)==0
checks['physical_cable']={'original_force_and_weighted_divergence_zero':True,'half_density_identity':True,'resolvent_tail_lambda1_N20':str(F(1,3*4**20)),'nonclaim':'no full original physical generator or common-clock solution'}
# Global octic generators, both directions; polynomial identities give entire affine patch.
x,y,C,DD,q,A=sp.symbols('x y C D q A');o=x**8+y**8-1;delta=x*DD**2-y*C**2;F0=x**7*C**2+y**7*DD**2;h=A-q*F0;g1=x*A-q*C*C;g2=y*A-q*DD*DD
assert sp.expand(x*h-g1+q*y**7*delta+q*C*C*o)==0
assert sp.expand(y*h-g2-q*x**7*delta+q*DD*DD*o)==0
assert sp.expand(x**7*g1+y**7*g2-h-A*o)==0
assert sp.expand(y*g1-x*g2-q*delta)==0
checks['octic']={'ideal_equality_both_directions':True,'zero_chart_thickness':'q*C^2 or q*D^2, multiplicity two along those components away from intersections','regular_sequence':'q,Delta in smooth integral affine ambient; Delta nonzero after q quotient','global_projective_nonclaim':True}
(D/'independent-analytic-output-v1.json').write_text(json.dumps({'schema':'Theory410BreadthIndependentAnalytic-v1','checks':checks,'automatic_promotions':0},indent=2)+'\n');print('PASS independent inversion/observer/AF/Q8/uniform/force/cable/octic')
