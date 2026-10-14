from pathlib import Path
import json,gzip,hashlib,itertools
import sympy as s
D=Path(__file__).parent;P=Path('campaign-code/theory408/integral-history');checks={}
p=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));mul=p['quotient_multiplication'];N=len(mul);e=next(i for i in range(N)if all(mul[i][j]==j for j in range(N)));qs=set(r['left']for r in p['actual_Q8_pair_words']);assert len(qs)==8 and all(mul[a][b]in qs for a in qs for b in qs)
cs=[];unused=set(range(N))
while unused:
 a=min(unused);c={mul[q][a]for q in qs};cs.append(c);unused-=c
index={a:i for i,c in enumerate(cs)for a in c};lifts=[[int(x)%5 for x in r]for r in p['actual_section_lifts']]
def perm(mat):
 a=lifts.index(mat);return[index[mul[min(c)][a]]for c in cs]
def cycles(p):
 seen=set();out=[]
 for a in range(len(p)):
  if a not in seen:
   n=0;b=a
   while b not in seen:seen.add(b);n+=1;b=p[b]
   out.append(n)
 return sorted(out)
S=perm([0,4,1,0]);R=perm([0,4,1,1]);ell=perm([1,4,2,4]);T=perm([1,1,0,1]);assert cycles(S)==[1]*3+[2]*6 and cycles(R)==[3]*5 and cycles(ell)==[1]*3+[2]*6
for gens in [[S,R],[ell,T]]:
 seen={0};todo=[0]
 while todo:
  a=todo.pop()
  for gen in gens:
   b=gen[a]
   if b not in seen:seen.add(b);todo.append(b)
 assert len(seen)==15
# Independent finite high-even common parity group has invariants C4+C2^2.
G=[a for a in itertools.product(range(4),repeat=3)if a[0]%2==a[1]%2==a[2]%2];assert len(G)==16 and sum(all((2*x)%4==0 for x in a)for a in G)==8
checks['Q8']={'actual_cosets':15,'vertex_cycle_types':[cycles(S),cycles(R)],'edge_elliptic_cycle_type':cycles(ell),'edge_reduction_transitive':True,'vertex_free_rank':15-9-5+1,'edge_free_rank':15-9+1,'high_even_vertex_group_order':16,'exponent_bound':8,'H4':'C8 + C2^4 noncanonically','guard':'Bass–Serre/Mayer–Vietoris argument and inherited exact LHS filtration; products, filtered representatives and H6 extension remain.'}
# Exact Green identities for arbitrary positive edge length and k.
x,t,l,k,va,vb=s.symbols('x t l k va vb',positive=True);left=s.cosh(k*x)*s.cosh(k*(l-t))/(k*s.sinh(k*l));right=s.cosh(k*t)*s.cosh(k*(l-x))/(k*s.sinh(k*l));jump=s.simplify(s.diff(right,x).subs(x,t)-s.diff(left,x).subs(x,t));assert s.simplify(s.expand_trig(jump)+1)==0
h=(va*s.cosh(k*l)-vb)*s.cosh(k*x)/(k*s.sinh(k*l))-va*s.sinh(k*x)/k;assert s.simplify(k*k*h-s.diff(h,x,2))==0;assert s.simplify(s.diff(h,x).subs(x,0)+va)==0;assert s.simplify(s.diff(h,x).subs(x,l)+vb)==0
checks['cable']={'Green_jump':-1,'homogeneous_equation':True,'endpoint_derivatives':[-1,-1],'scope':'All edge L2 forcing on fixed 324-edge, unit-vertex-mass domain, lambda>0; 70-digit samples are shadows, not intervals.'}
# Octic local equality via explicit polynomial identities and generic derivative.
A,q,X,Y,C,DD=s.symbols('A q X Y C D');r1=-X*A+C*C*q;r2=-Y*A+DD*DD*q;delta=X*DD*DD-Y*C*C;assert s.expand(X*r2-Y*r1-q*delta)==0;u=s.symbols('u');assert s.gcd(257*u**8-1,s.diff(257*u**8-1,u))==1
checks['octic']={'localized_generator_identity':True,'generic_squarefree_example':True,'boundary':'C^16+D^16=0 gives z^8=0; multiplicity eight.'}
# DPP index and long-exact-sequence quotient only; no altered receiver cast.
r=json.load(open(P/'transfer-cup-v1.json'));checks['DPP']=[]
for v in r['rows']:
 factors=v['new_H1_torsion_primary_factors'];assert s.prod(factors)==int(v['cochain_lattice_index']);checks['DPP'].append({'index':v['cochain_lattice_index'],'torsion_factors':factors})
# Reconstruct leading original weighted-force curl coefficient, not the saved formula.
y,tt=s.symbols('y tt');aa=s.Function('a')(X,tt);bb=s.Function('b')(X,tt);VV=s.Function('V')(X,tt);rho=1+X;ux=aa*y+bb;uy=VV-(s.diff(aa,X)+aa/rho)*y*y/2-(s.diff(bb,X)+bb/rho)*y;vel=s.Matrix([ux,uy]);force=rho*(vel.diff(tt)+vel.jacobian([X,y])*vel)-s.Matrix([s.diff(rho*s.diff(v,X),X)+s.diff(rho*s.diff(v,y),y)for v in vel])-s.Matrix([0,X]);lead=s.Poly(s.expand(s.diff(force[1],X)-s.diff(force[0],y)),y).coeff_monomial(y**3);CC=s.diff(aa,X)+aa/rho;assert s.simplify(lead-s.diff(rho*(CC**2-aa*s.diff(CC,X))/2,X))==0
amp=s.symbols('amp')
for exponent in [-1,s.Rational(1,2)]:assert s.simplify(lead.subs(aa,amp*rho**exponent).doit())==0

checks['physical_force']={'highest_y_power_coefficient_independently_reconstructed':True,'candidate_exponents':[-1,'1/2'],'construction_claim':False}
(D/'secondary-checks-v1.json').write_text(json.dumps({'schema':'Theory408IntegralIndependentSecondaryChecks-v1','checks':checks,'automatic_promotions':0},indent=2)+'\n');print('PASS Q8 actual vertex and edge cosets, cable Green, octic, DPP, physical force')
