"""Guarded actual octic selected-form multiplier transport, not full Gauss-Manin."""
from sage.all import *
from pathlib import Path
import json,sys,re
D=Path(__file__).parent;R=RealBallField(192);C=ComplexBallField(192)
def positive_rational(x):
 if type(x)is not str or len(x)>32 or re.fullmatch(r'(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x)is None:raise ValueError('canonical positive rational strings required')
 q=QQ(x)
 if str(q)!=x or not QQ(1)/8<=q<=2 or q.denominator()>256:raise ValueError('canonical rho in [1/8,2] with denominator<=256 required')
 return q
def evaluate(req):
 if type(req)is not dict or set(req)!={'schema','receiver','rho','base_rho','k'}or req['schema']!='Theory425OcticTransportRequest-v1'or req['receiver']!='actual-octic-selected-x2-form-two-sheet-cycle':raise ValueError('exact schema and receiver required')
 rho=positive_rational(req['rho']);base=positive_rational(req['base_rho']);k=req['k']
 if type(k)is not int or k not in [0,1,2]:raise ValueError('holomorphic numerator k=0,1,2 required')
 def symm(rr,h,analytic=False):
  b=C(rr)**4;a=(1+b*b).sqrt();vals=[a-b*h,a+b*h]
  if analytic and any(not z.real()>0 for z in vals):return C(NaN)
  return sum((-z.log(analytic=analytic)/4).exp()for z in vals)/2
 def data(v,analytic=False):
  x=1-(1-v)**2;S=sum(x**j for j in range(8))
  if analytic and not S.real()>0:return C(NaN),C(NaN),C(NaN)
  rt=(S.log(analytic=analytic)/2).exp();h=(1-v)*rt
  ma=symm(base,h,analytic);mb=symm(rho,h,analytic)
  f=2*x**k/rt*ma;return f,mb/ma,f*mb/ma
 def integ(fun,a,b):return C.integral(fun,C(a),C(b),rel_tol=R(2)**-115,abs_tol=R(2)**-115,eval_limit=100000)
 N=8;rows=[]
 for j in range(N):
  left=QQ(j)/N;right=QQ(j+1)/N
  f=integ(lambda v,analytic:data(v,analytic)[0],left,right)*N
  m=integ(lambda v,analytic:data(v,analytic)[1],left,right)*N
  m2=integ(lambda v,analytic:data(v,analytic)[1]**2,left,right)*N
  g=integ(lambda v,analytic:data(v,analytic)[2],left,right)*N
  rows.append((f.real(),m.real(),m2.real(),g.real()))
 comm=sum(g*g-2*g*f*m+f*f*m2 for f,m,m2,g in rows)/N
 periodI=sum(g for f,m,m2,g in rows)/N
 alpha=QQ(k+1)/8;a=(1+R(rho)**8).sqrt();z=R(rho)**8/(1+R(rho)**8)
 beta=R(alpha).gamma()*R(1/2).gamma()/R(alpha+1/2).gamma()/8
 hyper=C(z).hypergeometric([C(QQ(1)/8),C(QQ(5)/8)],[C(alpha+QQ(1)/2)])
 formula=C(a)**(-QQ(1)/4)*beta*hyper
 assert(C(periodI)-formula).contains_zero()
 phase=((C.gen(0)*R.pi()*QQ(3*(k+1))/8).exp()-(C.gen(0)*R.pi()*QQ(k+1)/8).exp())*2
 if rho!=base:assert comm.lower()>0
 else:assert comm.contains_zero()
 if k==0:assert(periodI-beta).contains_zero()
 return dict(schema='Theory425OcticTransportOutput-v1',status='PASS',request=req,radial_period_integral=str(periodI),hypergeometric_period_integral=str(formula),closed_period=str(phase*periodI),rho_zero_limit_radial_period=str(beta),period_change_from_limit=str(periodI-beta),haar_commutator_L2_squared=str(comm),cell_count=N,cell_moments=[dict(mean_f=str(f),mean_multiplier=str(m),mean_multiplier_squared=str(m2),mean_transported_f=str(g))for f,m,m2,g in rows],branch_lower=str((1+R(rho)**8).sqrt()-R(rho)**4),endpoint_values=[str(data(C(0))[2]),str(data(C(1))[2])],formula='a^(-1/4) B((k+1)/8,1/2)/8 * 2F1(1/8,5/8;(k+1)/8+1/2;rho^8/(1+rho^8))',authority='certified selected-form period and multiplier transport; no global Gauss-Manin matrix',automatic_promotions=0,native_composable=False)
def unique(pairs):
 out={}
 for k,v in pairs:
  if k in out:raise ValueError('duplicate key '+k)
  out[k]=v
 return out
if __name__=='__main__':
 if len(sys.argv)==2 and sys.argv[1]!='--batch':
  try:
   request_path=Path(sys.argv[1])
   if request_path.stat().st_size>4096:raise ValueError('request too large')
   print(json.dumps(evaluate(json.loads(request_path.read_text(),object_pairs_hook=unique)),indent=2))
  except(ValueError,TypeError,KeyError,ZeroDivisionError,OSError)as e:print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
 elif sys.argv[1:]==['--batch']:
  rows=[]
  for rho,k in [('1/2',0),('1/2',1),('1',1),('1',2),('1/4',1)]:
   req=dict(schema='Theory425OcticTransportRequest-v1',receiver='actual-octic-selected-x2-form-two-sheet-cycle',rho=rho,base_rho='1/4',k=k);r=evaluate(req);rows.append(r);print(rho,k,r['period_change_from_limit'],r['haar_commutator_L2_squared'],flush=True)
  out=dict(schema='Theory425OcticVaryingGeometricTransport-v1',rows=rows,generic_holomorphic_form='rho^(3-k) eta x² dx/z^(7-k), eta^4=-1, k=0,1,2',exact_pullback='(sqrt(1+rho^8)-rho^4 H)^(-1/4) Z^k dZ/H; actual fixed fourth-root branch',transport='On retained two-sheet radial integrands, multiplication by symmetric Mbar_rho/Mbar_base. This is supplied by actual holomorphic forms in the moving octic family; it is not the full flat Gauss-Manin map.',commutator='[E3,M_m]f=E3(mf)-mE3(f), norm² certified from the same four cell moments per cell for both orderings.',control='k=0 has exactly constant closed period although integrand transport and Haar commutator are nontrivial; identity parameter gives zero commutator.',remaining='Original24 integral/Pham and global Prym/K3/Work2 marking, full cohomological Gauss-Manin transport and geometric Gamma-Haar generator remain. No total-integral or quadrature speedup.',source='Euler hypergeometric integral DLMF15.6.E1, binomial expansion and actual424chart',automatic_promotions=0,root_adjudicated=False,native_composable=False)
  (D/'octic-transport-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')

 else:
  print(json.dumps(dict(status='REJECT',reason='expected one request path; --batch is explicit internal generation',automatic_promotions=0)));sys.exit(2)
