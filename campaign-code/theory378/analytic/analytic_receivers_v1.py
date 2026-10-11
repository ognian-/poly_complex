"""Exact rational checked instances for retained Gamma charts and finite entropy.
No atlas/native dispatch. CLI: python THIS --input INPUT.json
Randomness is a supplied seeded bit generator; probability contracts assume fair bits.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,random,time,math
SCHEMA='Theory378AnalyticReceiverInput-v1'
def rat(x):
 if isinstance(x,bool) or not isinstance(x,(int,str)):raise ValueError('rational must be an integer or string')
 if len(str(x))>200:raise ValueError('rational length')
 y=F(x)
 if max(abs(y.numerator).bit_length(),y.denominator.bit_length())>512:raise ValueError('rational bits')
 return y
def integer(x,lo,hi):
 if isinstance(x,bool) or not isinstance(x,int) or not lo<=x<=hi:raise ValueError('integer range')
 return x
def enc(x):return str(x) if isinstance(x,F) else x
def expminus(x,bits=100):
 if x<0 or x>128:raise ValueError('expminus range')
 nscale=0;z=x
 while z>1:z/=2;nscale+=1
 term=F(1);partial=F(1);n=0;tol=F(1,2**(bits+nscale+5))
 while True:
  n+=1;term*=z/n;partial+=(-1 if n%2 else 1)*term
  if term<tol and n%2==1:
   lo=partial;hi=partial+term*z/(n+1);break
 for _ in range(nscale):lo*=lo;hi*=hi
 return lo,hi,n

def log_interval(x,n=100):
 if x<=0:raise ValueError('log positivity')
 # Range reduction makes the rational tail fast and keeps positivity explicit.
 shift=0
 while x>2:x/=2;shift+=1
 while x<F(1,2):x*=2;shift-=1
 def core(y):
  z=(y-1)/(y+1);v=z;s=F(0)
  for k in range(n):s+=v/(2*k+1);v*=z*z
  err=2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z))
  return 2*s-err,2*s+err
 lo,hi=core(x);a,b=core(F(2))
 return (lo+shift*a,hi+shift*b) if shift>=0 else (lo+shift*b,hi+shift*a)

def weighted_log_sum(items,n):
 lo=hi=F(0)
 for w,x in items:
  a,b=log_interval(x,n)
  lo+=w*(a if w>=0 else b);hi+=w*(b if w>=0 else a)
 return lo,hi

class Bits:
 def __init__(self,seed):self.r=random.Random(seed);self.used=0;self.draws=0
 def bits(self,b):self.used+=b;self.draws+=1;return self.r.getrandbits(b)
 def below(self,n):
  b=n.bit_length()
  while True:
   z=self.bits(b)
   if z<n:return z

def rate_quantile(y,B1,B2,q,bits):
 delta=B2-B1
 if y==0:return B1+delta*q,F(0)
 dl,dh,_=expminus(y*delta,bits+100)
 denlo=1-dh;denhi=1-dl
 if denlo<=0:raise ValueError('rate CDF precision needs refinement')
 left=F(0);right=delta
 for _ in range(bits+4):
  mid=(left+right)/2;el,eh,_=expminus(y*mid,bits+100)
  fl=(1-eh)/denhi;fh=(1-el)/denlo
  if q<fl:right=mid
  elif q>fh:left=mid
  else:break
 return B1+(left+right)/2,(right-left)/2

def sqrt_bounds(x,bits):
 k=math.isqrt((x.numerator*2**(2*bits))//x.denominator)
 return F(k,2**bits),F(k+1,2**bits)
def cusp_submark_table(bits):
 # Actual Theory375/376 U, not a fitted finite measure.
 precision=bits+96;low=high=F(2)
 for _ in range(6):low=sqrt_bounds(low,precision)[0];high=sqrt_bounds(high,precision)[1]
 def point(j):
  e=-20+F(3*j,64);n=e.numerator//e.denominator;m=int((e-n)*64)
  a=F(2)**n*low**m;b=F(2)**n*high**m
  return F((a*2**precision).__floor__(),2**precision),F((b*2**precision).__ceil__(),2**precision)
 eps=F(1,2**20);el,eh,_=expminus(eps,precision);tl,th,_=expminus(F(16),precision)
 denlo=eps+el-th;denhi=eps+eh-tl;bounds=[(eps/denhi,eps/denlo)]
 for j in range(512):
  l,h=point(j+1);vl=expminus(h,precision)[0];vh=expminus(l,precision)[1]
  bounds.append(((eps+el-vh)/denhi,(eps+eh-vl)/denlo))
 table=[];err=F(0)
 for l,h in bounds:
  mid=(l+h)/2;v=int(mid*2**bits);v=max(table[-1] if table else 0,min(2**bits,v));table.append(v)
  err=max(err,abs(F(v,2**bits)-l),abs(F(v,2**bits)-h))
 table[-1]=2**bits
 return table,F((513*err*2**(bits+8)).__ceil__(),2**(bits+8))

def conditional_refine(d):
 allowed={'schema','mode','shape','g','B1','B2','bits','cutoff','seed','old_jumps'}
 if set(d)-allowed:raise ValueError('unknown fields')
 A=integer(d['shape'],1,32);g=rat(d['g']);B1=rat(d['B1']);B2=rat(d['B2'])
 bits=integer(d['bits'],12,128);K=integer(d['cutoff'],1,256);seed=integer(d['seed'],0,2**64-1)
 if g<=0 or not 0<B1<B2:raise ValueError('positive g and increasing reference rates required')
 lam=(B2-B1)*g
 if B1<F(1024,3):raise ValueError('cusp chart reference needs B1>=1024/3 (sufficient support bound)')
 if lam>64:raise ValueError('declared lambda resource cap 64')
 old=d.get('old_jumps',[])
 if not isinstance(old,list) or len(old)>256:raise ValueError('old jumps bound')
 for row in old:
  if not isinstance(row,dict) or not {'label','value'}<=set(row) or set(row)-{'label','value','marks'} or not isinstance(row['label'],str) or len(row['label'])>100 or rat(row['value'])<=0:raise ValueError('old mark schema')
 lo,hi,terms=expminus(lam,bits+24);s=F(1);term=F(1);table=[];cdferr=F(0)
 for n in range(K+1):
  if n:term*=lam/n;s+=term
  l=max(F(0),lo*s);h=min(F(1),hi*s);mid=(l+h)/2
  v=(mid*2**bits).numerator//(mid*2**bits).denominator
  v=max(table[-1] if table else 0,min(2**bits,v));table.append(v)
  cdferr=max(cdferr,abs(F(v,2**bits)-l),abs(F(v,2**bits)-h))
 tail=max(F(0),1-lo*s);count_tv=(K+1)*cdferr
 rng=Bits(seed);z=rng.bits(bits);M=next((i for i,v in enumerate(table) if z<v),K+1)
 base={'schema':'Theory378AnalyticReceiverOutput-v1','mode':'conditional-refine','shape':A,'g':g,'lambda':lam,'B1':B1,'B2':B2,'bits':bits,'cutoff':K,'poisson_tail_upper':tail,'categorical_tv_upper':count_tv,'exp_terms':terms,'automatic_promotions':0,'native_ports':0,'old_jumps_preserved':old,'exact_continuous_sampling_claimed':False}
 if M>K:return dict(base,status='declared-count-overflow',count=M,bits_consumed=rng.used)
 sizes=[]
 for i in range(M):
  z=rng.below(A+i)
  if z<A:sizes.append(1)
  else:
   z-=A
   for j,n in enumerate(sizes):
    if z<n:sizes[j]+=1;break
    z-=n
 # Dirichlet(integer parameters) via grouped ordered-uniform spacings.
 n=A+M;cuts=sorted(rng.bits(bits) for _ in range(n-1));edges=[0]+cuts+[2**bits];sp=[edges[i+1]-edges[i] for i in range(n)]
 params=[A]+sizes;parts=[];pos=0
 for a in params:parts.append(g*F(sum(sp[pos:pos+a]),2**bits));pos+=a
 assert sum(parts)==g
 # Comparing labelled mass vector on common count/partition (rate marks remain separate).
 mass_error=2*g*(len(sizes)+1)*F(1,2**bits)
 fullsum=g+sum((rat(x['value']) for x in old),F(0))
 rates=[];rate_errors=[];source_marks=[]
 source_table,source_tv=cusp_submark_table(bits) if sizes else ([],F(0))
 for y in parts[1:]:
  q=F(2*rng.bits(bits)+1,2**(bits+1))
  rate,err=rate_quantile(y,B1,B2,q,bits)
  rates.append(rate);rate_errors.append(err)
  qmark=rng.bits(bits);mark=next(i for i,v in enumerate(source_table) if qmark<v)
  if mark==0:
   tlow=F(1,2**20)*F(2*rng.bits(bits)+1,2**(bits+1));source_marks.append({'kind':'continuous-low','rounded_t':tlow,'t_error_upper':F(1,2**(20+bits)),'rounded_b':F(4,3)*tlow*tlow})
  else:source_marks.append({'kind':'atom','index':mark-1,'exact_rate_expression':f'(4/3)*2^(-40+3*{2*(mark-1)+1}/64)'})
 exp_lambda_upper=1/lo
 deltaB=B2-B1
 rate_coupling=(deltaB**2*exp_lambda_upper**2*mass_error
                +len(sizes)*deltaB*exp_lambda_upper*F(1,2**bits)+sum(rate_errors,F(0)))
 return dict(base,status='rounded-conditional-mass-bridge',count=M,partition=sizes,remainder=parts[0],extra_jump_masses=parts[1:],physical_total=fullsum,coarsened_base=sum(parts),mass_L1_coupling_upper=mass_error,worst_mass_L1_upper=2*g*(K+1)*F(1,2**bits),bits_consumed=rng.used,bit_draws=rng.draws,extra_reference_rate_marks=rates,rate_quantile_radius_bounds=rate_errors,rate_L1_coupling_upper=rate_coupling,full_rate_marks_executed=True,source_Thorin_submarks_executed=True,extra_Thorin_submarks=source_marks,submark_joint_TV_upper=len(sizes)*source_tv,source_clock_u_expression=f'{A}/theta_375',source_reference_guard='B1>=actual maximum b511 required for cusp-chart use',rate_mark_remaining='rounded mass/rate and low-t values have explicit coupling error; source atom rates retained symbolically',cost_model='K+1 rational CDF entries; M exact CRP steps; sort A+M-1 dyadic uniforms')

def entropy_defect(d):
 if set(d)-{'schema','mode','delta','r','terms','reference'}:raise ValueError('unknown fields')
 delta=rat(d['delta']);r=rat(d['r']);n=integer(d['terms'],8,256)
 if not 0<delta<1 or not 0<=r<=1:raise ValueError('faithful delta and UCP convex coefficient required')
 if d['reference']!='original-E81-restricted-M3-tensor-M3':raise ValueError('wrong reference')
 s=3-2*delta;a=9-8*delta;ar=s+6*r*(1-delta);cr=s-3*r*(1-delta)
 D=weighted_log_sum([(a/F(9),a),(2*delta/F(9),delta),(-s/F(3),s)],n)
 Dr=weighted_log_sum([(ar/F(9),ar),(2*cr/F(9),cr),(-s/F(3),s)],n)
 defect=(D[0]-Dr[1],D[1]-Dr[0]);bkm=6*(1-delta)**2/s;bd=(1-r*r)*bkm;bound=bd/6
 return {'schema':'Theory378AnalyticReceiverOutput-v1','mode':'entropy-defect','delta':delta,'r':r,'reference':d['reference'],'rho_lower':delta,'pinching_order_C':3,'D_interval':D,'D_after_interval':Dr,'finite_defect_interval':defect,'BKM_defect':bd,'source_lower_bound':bound,'comparison_verified':defect[0]>=bound,'margin_lower':defect[0]-bound,'partial_transpose_min_eigenvalue':4*delta-3,'reset_rate_time':'r=exp(-t) for generator I-E; actual Gamma heat only on separately verified invariant receivers','terms':n,'native_ports':0,'automatic_promotions':0}

def mm(A,B):return [[sum((A[i][k]*B[k][j] for k in range(3)),F(0)) for j in range(3)] for i in range(3)]
def inv(A):
 a=[list(row)+[F(int(i==j)) for j in range(3)] for i,row in enumerate(A)]
 for i in range(3):
  j=next(j for j in range(i,3) if a[j][i]);a[i],a[j]=a[j],a[i];v=a[i][i];a[i]=[x/v for x in a[i]]
  for j in range(3):
   if i!=j:
    v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
 return [r[3:] for r in a]
def trace_log_interval(A,n):
 low=min(A[i][i]-sum(abs(A[i][j]) for j in range(3) if j!=i) for i in range(3))
 high=max(A[i][i]+sum(abs(A[i][j]) for j in range(3) if j!=i) for i in range(3))
 if low<=0:raise ValueError('strict Gershgorin positive receiver required')
 Z=mm([[A[i][j]-int(i==j) for j in range(3)] for i in range(3)],inv([[A[i][j]+int(i==j) for j in range(3)] for i in range(3)]))
 ZZ=mm(Z,Z);power=Z;S=[[F(0) for j in range(3)] for i in range(3)]
 for k in range(n):
  for i in range(3):
   for j in range(3):S[i][j]+=2*power[i][j]/(2*k+1)
  power=mm(power,ZZ)
 value=sum(mm(A,S)[i][i] for i in range(3))/9
 radius=max(abs((low-1)/(low+1)),abs((high-1)/(high+1)))
 err=sum(A[i][i] for i in range(3))/9*2*radius**(2*n+1)/((2*n+1)*(1-radius*radius))
 return value-err,value+err,low,high

def matrix_entropy_defect(d):
 if set(d)-{'schema','mode','matrix','r','terms','reference'}:raise ValueError('unknown fields')
 if d['reference']!='original-E81-restricted-M3-tensor-M3':raise ValueError('wrong reference')
 n=integer(d['terms'],8,64);r=rat(d['r']);raw=d['matrix']
 if not isinstance(raw,list) or len(raw)!=3 or any(not isinstance(row,list) or len(row)!=3 for row in raw):raise ValueError('3 by 3 block required')
 A=[[rat(v) for v in row] for row in raw]
 if not 0<=r<=1 or any(A[i][j]!=A[j][i] for i in range(3) for j in range(3)):raise ValueError('UCP coefficient and real symmetric block required')
 outside=(9-sum(A[i][i] for i in range(3)))/6
 if outside<=0:raise ValueError('positive normalized outside block')
 T=[[A[i][j] if i==j else r*A[i][j] for j in range(3)] for i in range(3)]
 a,b,lo,hi=trace_log_interval(A,n);c,e,_,_=trace_log_interval(T,n)
 bl=bh=F(0)
 for i in range(3):
  for j in range(i+1,3):
   x,y=A[i][i],A[j][j]
   if x==y:l=h=1/x
   else:
    x,y=max(x,y),min(x,y);ll,lh=log_interval(x/y,n);l,h=ll/(x-y),lh/(x-y)
   w=F(2,9)*A[i][j]**2*(1-r*r);bl+=w*l;bh+=w*h
 defect=(a-e,b-c);bound=(bl/6,bh/6)
 return {'schema':'Theory378AnalyticReceiverOutput-v1','mode':'matrix-entropy-defect','matrix':A,'r':r,'outside_density':outside,'receiver':'actual original M3 tensor M3; correlated |ii> block plus six diagonal coordinates','reference':d['reference'],'rho_lower':min(lo,outside),'rho_upper':max(hi,outside),'noncommuting_reference':any(A[i][j]*(A[i][i]-A[j][j])!=0 for i in range(3) for j in range(3)),'finite_defect_interval':defect,'BKM_defect_interval':(bl,bh),'source_lower_bound_interval':bound,'comparison_verified':defect[0]>=bound[1],'margin_lower':defect[0]-bound[1],'pinching_order_C':3,'native_ports':0,'automatic_promotions':0,'generator_action':'T=r Id+(1-r) E81 restriction; not the full angular Gamma heat'}

def run(d):
 if not isinstance(d,dict) or d.get('schema')!=SCHEMA:raise ValueError('schema')
 t=time.perf_counter();mode=d.get('mode')
 if mode=='conditional-refine':o=conditional_refine(d)
 elif mode=='entropy-defect':o=entropy_defect(d)
 elif mode=='matrix-entropy-defect':o=matrix_entropy_defect(d)
 else:raise ValueError('mode')
 o['elapsed_seconds']=time.perf_counter()-t;return o
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args();b=Path(a.input).read_bytes()
 try:
  if len(b)>100000:raise ValueError('input size')
  o=run(json.loads(b))
 except (ValueError,KeyError,ZeroDivisionError) as e:
  print(json.dumps({'schema':'Theory378AnalyticReceiverOutput-v1','status':'guard-rejected','reason':str(e),'automatic_promotions':0,'native_ports':0}));raise SystemExit(2)
 print(json.dumps(o,default=enc,indent=2))
