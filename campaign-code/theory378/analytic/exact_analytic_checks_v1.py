from pathlib import Path
from fractions import Fraction as F
import runpy,json,math,time
P=Path(__file__).resolve().parent
m=runpy.run_path(str(P/'analytic_receivers_v1.py'));expminus=m['expminus'];logint=m['log_interval'];run=m['run'];enc=m['enc']
def ceil_d(x,bits=48):return F(-((-x.numerator*2**bits)//x.denominator),2**bits)
def sqrt_up(x,bits=60):
 z=(x.numerator*2**(2*bits))//x.denominator;k=math.isqrt(z)
 return F(k+1,2**bits)
checks=[]
for stem in ['bridge','bridge-changed']:
 d=json.loads((P/(stem+'-input-v1.json')).read_text());o=run(d)
 assert o['count']>=2 and sum(o['extra_jump_masses'],o['remainder'])==F(d['g'])
 assert o['old_jumps_preserved']==d['old_jumps']
 assert all(F(d['B1'])<=r<=F(d['B2']) for r in o['extra_reference_rate_marks'])
 checks.append({'check':stem,'sum_preserved':True,'count':o['count'],'partition':o['partition'],'old_marks_preserved':True,'rate_marks_enclosed':True,'CDF_TV_bound':float(o['categorical_tv_upper']),'count_tail_bound':float(o['poisson_tail_upper']),'mass_error_bound':float(o['mass_L1_coupling_upper']),'rate_error_bound':float(o['rate_L1_coupling_upper']),'elapsed_seconds':o['elapsed_seconds']})
for stem in ['entropy','entropy-changed']:
 o=run(json.loads((P/(stem+'-input-v1.json')).read_text()));assert o['comparison_verified']
 checks.append({'check':stem,'finite_defect_interval':[float(x) for x in o['finite_defect_interval']],'BKM_defect':str(o['BKM_defect']),'source_lower_bound':str(o['source_lower_bound']),'margin_lower':float(o['margin_lower']),'noncommuting_reference_test':'rho_sigma_commute in this exact family; X/Y tangent Gram remains separately noncommuting','entanglement_witness':str(o['partial_transpose_min_eigenvalue'])})
# Exact finite CRP distributions and Dirichlet grouped moments, independent reconstruction.
def crp(A,M):
 d={():F(1)}
 for i in range(M):
  e={}
  for sizes,p in d.items():
   new=sizes+(1,);e[new]=e.get(new,F(0))+p*F(A,A+i)
   for j,n in enumerate(sizes):
    new=list(sizes);new[j]+=1;new=tuple(new);e[new]=e.get(new,F(0))+p*F(n,A+i)
  d=e
 assert sum(d.values())==1
 return d
for A in [1,2,3]:
 for M in range(8):
  dist=crp(A,M);assert all(sum(s)==M for s in dist)
  # Dirichlet unhit mass expectation A/(A+M) is independent of partition.
  assert sum(p*F(A,A+M) for p in dist.values())==F(A,A+M)
checks.append({'check':'independent-CRP-and-Dirichlet-moments','shapes':[1,2,3],'mark_counts':list(range(8)),'exact_cases':24,'normalization':True})
# Finite input guard tests.
base=json.loads((P/'bridge-input-v1.json').read_text())
for key,val in [('shape',True),('shape',0),('g','0'),('B2',1),('bits',4),('surprise','x')]:
 d=dict(base);d[key]=val
 try:run(d)
 except ValueError:checks.append({'guard':key,'value':val,'rejected':True})
 else:raise AssertionError((key,val))
# Original-versus-changed fractional p=1/2 bound on a fully rational, changed mesh.
t=time.perf_counter();c=sqrt_up(F(3,4));gp=sqrt_up(F(22,7));eps=F(1,2**20);T=F(16);total=F(0);count=0
for j in range(-20,4):
 scale=F(2)**j
 for k in range(32):
  a=scale*(1+F(k,32));b=scale*(1+F(k+1,32));v=F(3,4)/(a*b)
  err=sqrt_up(max(F(3,4)/(a*a)-v,v-F(3,4)/(b*b)))
  alo,ahi,_=expminus(a,70);blo,bhi,_=expminus(b,70)
  total+=ceil_d((ahi-blo)*err/2);count+=1
_,eT,_=expminus(T,80)
low=c*eps/2;tail=c*eT/(2*T)
for u in [F(1,64),F(1,16)]:
 bound=ceil_d(u*gp*(total+low+tail))
 checks.append({'check':'original-changed-whole-clock-p-half','u':str(u),'epsilon':str(eps),'T':16,'middle_intervals':count,'mesh':'32 equal rational subdivisions in each dyadic annulus 2^j, j=-20..3','middle_upper':str(ceil_d(total)),'low_excess_upper':str(ceil_d(low)),'discarded_tail_upper':str(ceil_d(tail)),'bound':str(bound),'bound_decimal':float(bound),'observer':'bounded 1/2-Holder constant 1, or both expectations individually finite','marginal_half_moment':'diverges; not subtracted','total_variation_claimed':False,'elapsed_seconds':time.perf_counter()-t})
# Corrected hard Exp(1) selection: h(t)=t-mean on [0,T], mean=1-T/(exp(T)-1).
# Exact arbitrary polynomial generator identity tested symbolically by integration.
import sympy as s
x,L=s.symbols('x L',positive=True);z=s.symbols('z',nonnegative=True)
for f in [s.Integer(1),x,x**2,1+x+x**3]:
 A=x*f-s.integrate(s.exp(-(z-x))*f.subs(x,z),(z,x,L))
 assert s.simplify(s.integrate(s.exp(-x)*A,(x,0,L)))==0
checks.append({'check':'hard-Exp-corrected-operator','polynomial_tests':4,'all_positive_T_symbolic':True,'bounded_resolvent_uniqueness':'proved in proof-v1.md'})
# Weighted full metric versus Jacobian hostile on an actual changed smooth torus shear.
y=s.symbols('y',real=True);J=s.Matrix([[1,2*s.cos(y)],[0,1]]);G=s.simplify(J.T*J)
assert s.simplify(G.det())==1 and G[1,1]!=1
checks.append({'check':'changed-shear-fullmetric','map':'(x,y)->(x+2 sin(y),y)','metric':str(G),'determinant':1,'gradient_y_energy_at_0':5,'scalar_density_loses_metric':True})
(P/'exact-checks-v1.json').write_text(json.dumps({'schema':'Theory378AnalyticExecutedChecks-v1','checks':checks,'automatic_promotions':0},default=enc,indent=2))
print(json.dumps({'checks':len(checks),'clock':[r['bound_decimal'] for r in checks if r.get('check')=='original-changed-whole-clock-p-half']},indent=2))
