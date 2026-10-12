from pathlib import Path
import json,subprocess,sys,hashlib,itertools
from fractions import Fraction
import sympy as s
P=Path(__file__).parent;G=P.parent/'geometry';rows=[]
def call(name,label,x,want):
 p=P/f'{name}-{label}-input-v1.json';p.write_text(x if isinstance(x,str)else json.dumps(x,indent=2)+'\n');r=subprocess.run(['python3',str(G/(name.replace('-','_')+'_v1.py')),'--input',str(p)],capture_output=True,text=True,timeout=60);assert r.returncode==want,(name,label,r.returncode,r.stdout,r.stderr);out=json.loads(r.stdout);assert out['status']==('checked'if want==0 else'guard-rejected');op=P/f'{name}-{label}-output-v1.json';op.write_text(r.stdout);rows.append(dict(service='t384-'+name,label=label,exit_code=r.returncode,input=str(p),output=str(op)));return out
for name in ['proper-rees','character-energy']:
 for label in ['positive','changed','hostile']:
  x=json.load(open(G/f'{name}-{label}-input-v1.json'));call(name,'review-'+label,x,2 if label=='hostile'else 0)
 base=json.load(open(G/f'{name}-positive-input-v1.json'))
 for label,x in [('nondict',[]),('extra',dict(base,extra=1)),('malformed','{'),('duplicate',json.dumps(base)[:-1]+',"schema":"bad"}'),('oversize',' '*100001)]:call(name,'fresh-'+label,x,2)
 if name=='proper-rees':
  for a,b in [(-2,3),(1,1),(0,2)]:
   x=dict(base,a=a,b=b);out=call(name,f'fresh-a{a}-b{b}',x,0);assert out['discriminant']==-16*(4*a**3+27*b*b);assert out['resolved_central_fibre_integral']is False
  for label,x in [('singular',dict(base,a=-3,b=2)),('bool',dict(base,a=True)),('integral-resolved',dict(base,claim_irreducible_resolved_fibre=True))]:call(name,label,x,2)
 else:
  x=dict(base,measure=['1/10','1/5','3/10','2/5'],energy_weights=['2','3','5','7']);out=call(name,'fresh-energy',x,0)
  z=(1+s.sqrt(3)*s.I)/2;chi=[z,1,-1,1];sigma=[1,0,0,0];u=[c-1 for c in chi];mu=list(map(s.Rational,x['measure']));w=list(map(s.Rational,x['energy_weights']));ac=s.simplify(sum(a*b for a,b in zip(mu,sigma))/(1-sum(a*b for a,b in zip(mu,chi))));den=sum(a*s.conjugate(b)*b for a,b in zip(w,u));ah=s.simplify(-sum(a*s.conjugate(b)*c for a,b,c in zip(w,u,sigma))/den)
  def value(v):return s.Rational(v[0])+s.Rational(v[1])*z
  assert s.simplify(value(out['centered_gauge'])-ac)==0 and s.simplify(value(out['harmonic_gauge'])-ah)==0
  assert s.simplify(s.Rational(out['harmonic_energy_hessian'])-2*den)==0
  for label,x in [('negative',dict(base,energy_weights=['-1','1','1','1'])),('unnormalized',dict(base,measure=['1','1','1','1'])),('metric-upcast',dict(base,requested_geometry='smooth-hyperbolic'))]:call(name,label,x,2)
# Proper map charts checked modulo the source elliptic local equation h=1+a*u^4*h^2+b*u^6*h^3.
a,b,u,r,v,t,h=s.symbols('a b u r v t h');eq=h-1-a*u**4*h**2-b*u**6*h**3
# Chart s=u*r, [X:Y:W]=[r^2:r^3:h].
res=s.expand(r**6*h-r**6-a*(u*r)**4*r**2*h**2-b*(u*r)**6*h**3);assert s.expand(res-r**6*eq)==0
# Chart u=s*v, [X:Y:W]=[v:1:v^3*h].
res=s.expand(v**3*h-v**3-a*t**4*v*(v**3*h)**2-b*t**6*(v**3*h)**3);assert s.expand(res-v**3*eq.subs(u,t*v))==0
# Independent universal Grassmann localization, with two non-generic collision-free sets and symbolic identity.
q=s.symbols('q0:4');g=sum(q);push=0;h4=0
for I in itertools.combinations(range(4),2):
 J=set(range(4))-set(I);den=s.prod(q[j]-q[i]for i in I for j in J);hh=-sum(q[i]for i in I);push+=(g+hh)**5/den;h4+=hh**4/den
assert s.factor(push-5*g)==0 and s.factor(h4)==2
out=dict(status='PASS',rows=rows,direct_call_count=len(rows),proper_charts_polynomial_equations_verified=True,fresh_character_gauge_independent_complex_symbolics=True,Grassmann_pushforward='5g',scope='Direct standalone CLI and exact finite/formula checks. Scheme geometry is supported by the independent written review, not a runtime algebraic-geometry constructor. Public dispatcher not yet tested.',automatic_promotions=0)
(P/'independent-services-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'fresh/direct calls; chart and Grassmann identities')
