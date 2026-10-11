"""Outward positive Volterra CDF on actual 512-atom plus low-continuum clock.
Integer shape A=1 only, u=1/theta; mpfi interval exp/log plus fixed-point sums.
Low continuum is enclosed positively, never discarded from the law.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,time,math
import mpmath
from mpmath import iv

def q(x):
 if isinstance(x,bool) or not isinstance(x,(str,int)) or len(str(x))>100:raise ValueError('rational input')
 return F(x)
def frac_mpf(t):
 sign,man,e,bc=t
 return (-1 if sign else 1)*F(man)*F(2)**e
def limits(x):return tuple(frac_mpf(t) for t in x._mpi_)
def I(x):x=F(x);return iv.mpf(x.numerator)/x.denominator
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def run(d):
 t0=time.perf_counter()
 if not isinstance(d,dict) or d.get('schema')!='Theory378CuspCDFInput-v1' or set(d)-{'schema','R','mesh_cells','cutoff','bits','precision','tolerance','sample_bits','seed','sample_bins'}:raise ValueError('schema/fields')
 R=q(d['R']);N=d['mesh_cells'];K=d['cutoff'];bits=d['bits'];precision=d['precision'];tol=q(d['tolerance']);sb=d['sample_bits'];seed=d['seed'];bins=d.get('sample_bins',N)
 for x,lo,hi in [(N,4,512),(K,1,64),(bits,32,128),(precision,30,150),(sb,12,128),(seed,0,2**64-1)]:
  if isinstance(x,bool) or not isinstance(x,int) or not lo<=x<=hi:raise ValueError('integer resource range')
 if isinstance(bins,bool) or not isinstance(bins,int) or not 1<=bins<=N or N%bins:raise ValueError('sample_bins must divide mesh_cells')
 if R<=0 or R>1 or not 0<tol<1:raise ValueError('CDF radius/tolerance bounds')
 iv.dps=precision;scale=2**bits;dx=R/N;B=I(512);eps=I(F(1,2**20));theta=(eps+iv.exp(-eps)-iv.exp(-16))/2;u=1/theta
 ts=[iv.power(2,I(-20+F(3*j,64))) for j in range(513)]
 atoms=[((iv.exp(-ts[j])-iv.exp(-ts[j+1]))/2,iv.mpf(4)*ts[j]*ts[j+1]/3) for j in range(512)]
 lowlambda=eps*(iv.log(B*I(F(3,4))/(eps*eps))+2)/2
 lam=u*(lowlambda+sum((w*iv.log(B/b) for w,b in atoms),iv.mpf(0)))
 p0=iv.exp(-lam);weights=[p0];pj=p0
 for j in range(1,K+1):pj=pj*lam/j;weights.append(pj)
 totalp=sum(weights,iv.mpf(0));tail=max(F(0),1-limits(totalp)[0]);weight_bounds=[limits(x) for x in weights]
 # h is completely monotone. Isolate the tiny positive low continuum with
 # 0<=h_low(y)<= (u/lambda)*eps*B/2; use exact value at y=0.
 hs=[]
 for j in range(N+1):
  y=I(dx*j)
  if j==0:h=u/lam*(sum((w*(B-b) for w,b in atoms),iv.mpf(0))+eps*B/2-iv.power(eps,3)*I(F(2,9)))
  else:
   atom=sum((w*(iv.exp(-b*y)-iv.exp(-B*y))/y for w,b in atoms),iv.mpf(0))
   hlo=u/lam*atom;hhi=u/lam*(atom+eps*B/2);l=limits(hlo)[0];h=None
   low=max(F(0),limits(hlo)[0]);high=limits(hhi)[1];hs.append((floor(low*scale),ceil(high*scale)));continue
  low,high=limits(h);hs.append((floor(max(F(0),low)*scale),ceil(high*scale)))
 # Gamma shape1 CDF and exact fixed-point monotone rectangle recursion.
 flo=[];fhi=[]
 for j in range(N+1):
  l,h=limits(1-iv.exp(-B*I(dx*j)));flo.append(floor(max(F(0),l)*scale));fhi.append(ceil(min(F(1),h)*scale))
 boundslo=[F(x,scale)*weight_bounds[0][0] for x in flo];boundshi=[F(x,scale)*weight_bounds[0][1] for x in fhi]
 ops=0
 for n in range(1,K+1):
  low=[0]*(N+1);high=[0]*(N+1)
  for i in range(1,N+1):
   sl=sum(flo[i-j-1]*hs[j+1][0] for j in range(i));sh=sum(fhi[i-j]*hs[j][1] for j in range(i));ops+=2*i
   low[i]=max(0,floor(F(sl,scale)*dx));high[i]=min(scale,ceil(F(sh,scale)*dx))
  flo,fhi=low,high;wl,wh=weight_bounds[n]
  for i in range(N+1):boundslo[i]+=F(low[i],scale)*wl;boundshi[i]+=F(high[i],scale)*wh
 cdf=[]
 for i,(l,h) in enumerate(zip(boundslo,boundshi)):
  # Every positive-law CDF is zero at zero; Poisson tail only for x>0.
  if i==0:l=h=F(0)
  else:h+=tail
  l=max(F(0),l);h=min(F(1),h);l=F(floor(l*scale),scale);h=F(ceil(h*scale),scale)
  cdf.append((l,h))
 width=max(h-l for l,h in cdf);eta=width/2
 # Rounded/clipped law Q(x)=dx min(N,floor(x/dx)); last bin contains tail.
 cuts=[0];cdferr=F(0)
 for i in range(N//bins,N+1,N//bins):
  l,h=cdf[i];mid=(l+h)/2;v=floor(mid*2**sb);v=max(cuts[-1],min(2**sb,v));cuts.append(v);cdferr=max(cdferr,abs(F(v,2**sb)-l),abs(F(v,2**sb)-h))
 cuts.append(2**sb)
 import random
 z=random.Random(seed).getrandbits(sb);cat=next(j for j in range(bins+1) if z<cuts[j+1]);value=R/bins*cat
 tv=min(F(1),bins*cdferr)
 # A compact table can be accurate in CDF yet have a weak full-table TV bound.
 return {'schema':'Theory378CuspCDFOutput-v1','status':'tolerance-met' if width<=tol else 'budget-stop-valid-enclosures','receiver':'actual Theory375/376 low-continuum+512-atom CHANGED clock','shape':1,'u_expression':'1/theta_375','B':512,'R':str(R),'mesh_cells':N,'mesh':str(dx),'cutoff':K,'bits':bits,'sample_bits':sb,'sample_bins':bins,'output_mesh':str(R/bins),'precision_decimal':precision,'mpmath_version':mpmath.__version__,'Lambda_interval':[str(x) for x in limits(lam)],'poisson_tail_upper':str(tail),'CDF_max_width':str(width),'CDF_max_width_decimal':float(width),'requested_tolerance':str(tol),'cdf_table':[[str(dx*i),str(l),str(h)] for i,(l,h) in enumerate(cdf)],'draw_category':cat,'draw_value':str(value),'rounded_law_TV_upper':str(tv),'rounded_law_TV_upper_decimal':float(tv),'continuous_law_TV':1,'physical_tail_at_R_interval':[str(1-cdf[-1][1]),str(1-cdf[-1][0])],'randomness':'reproducible seeded bitstream; probability contract assumes independent fair bits','continuous_observer_error_claimed':False,'rectangle_multiply_adds':ops,'kernel_interval_exp_evaluations':N*512,'elapsed_seconds':time.perf_counter()-t0,'source_native_composition':False,'native_ports':0,'automatic_promotions':0}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:o=run(json.loads(Path(a.input).read_text()))
 except (ValueError,KeyError,ZeroDivisionError) as e:
  print(json.dumps({'schema':'Theory378CuspCDFOutput-v1','status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(o,indent=2))
