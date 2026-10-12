"""Rational subunit Gamma proposal on declared product bits; all stops unconditional."""
from common_v1 import *
def run(d):
 keys={'schema','shapes','rates','total','bits','cut_bits','min_sum','inner_attempts','attempts','prefixes','source_semantics'}
 if not isinstance(d,dict) or set(d)!=keys or d['schema']!='Theory386RationalGamma-v1':raise ValueError('schema')
 if d['source_semantics']!='disjoint-coordinate-product-fair-bits-external-premise':raise ValueError('product law premise')
 if not isinstance(d['shapes'],list) or not 2<=len(d['shapes'])<=4:raise ValueError('shapes array')
 aa=list(map(rational,d['shapes']));n=len(aa);A=sum(aa)
 if not all(0<a<=16 for a in aa):raise ValueError('positive rational shapes at most16')
 pieces=[];groups=[]
 for a in aa:
  k=a.numerator//a.denominator;part=[Q(1)]*k+([a-k] if a>k else [])
  groups.append(list(range(len(pieces),len(pieces)+len(part))));pieces+=part
 if len(pieces)>64 or min(pieces)<Q(1,32):raise ValueError('at most64 public atoms, each in[1/32,1]; smaller shapes remain in the exact law theorem')
 original_shapes=aa;aa=pieces;na=len(aa)
 if not isinstance(d['rates'],list) or len(d['rates'])!=n:raise ValueError('rates array')
 rates=list(map(rational,d['rates']));g=rational(d['total']);rho=rational(d['min_sum']);Bbits=integer(d['bits'],64,192);cut=integer(d['cut_bits'],8,40);J=integer(d['inner_attempts'],1,128);K=integer(d['attempts'],1,64)
 if not all(0<b<=64 for b in rates) or not 0<g<=16 or not Q(1,2**40)<=rho<=1 or Bbits<cut+24:raise ValueError('bounds')
 M=2**Bbits;eta=Q(1,2**cut);L=ri(cut)*R(2).log();env=[];lips=[];gammafail=R(0)
 for a in aa:
  c=R(0) if a==1 else (1-ri(a))*ri(a)**(ri(a)/(1-ri(a)))
  lip=L**(1/ri(a)-1)/(ri(a)*ri(eta));env.append(c);lips.append(lip)
  # Exact acceptance a Gamma(a) exp(-c); elementary lower bound exp(-1-c).
  p0=(-1-c).exp();gammafail+=ri(J)*(ri(eta+Q(1,M))+ri(Q(1,M))*(1/ri(eta)+lip)+ri(Q(1,2**130)))+(1-p0)**J
 dz=sum(lips)/ri(M);pd=2*dz/ri(rho)
 if dz.upper()>=ri(rho).lower():raise ValueError('insufficient normalization precision')
 rows=d['prefixes']
 if not isinstance(rows,list) or len(rows)!=K:raise ValueError('outer attempt rows')
 for row in rows:
  if not isinstance(row,list) or len(row)!=2*na*J+1:raise ValueError('coordinate count')
  for v in row:integer(v,0,M-1)
 cs=[g*(b-min(rates)) for b in rates];D=max(cs);history=[];out=[Q(1)]+[Q(0)]*(n-1);status='attempt-budget-stop'
 def ui(w):return R(ri(Q(w,M)).lower(),ri(Q(w+1,M)).upper())
 for row in rows:
  zs=[];events=[]
  for i,a in enumerate(aa):
   z=None
   for j in range(J):
    w,v=row[2*(i*J+j):2*(i*J+j)+2]
    if Q(w,M)<eta:events.append('log-endpoint-stop');continue
    y=-ui(w).log();x=y**(1/ri(a));acc=(y-x-env[i]).exp();vv=ui(v)
    if vv.upper()<acc.lower():z=x;events.append('gamma-accept');break
    if vv.lower()>=acc.upper():events.append('gamma-reject')
    else:events.append('gamma-ambiguity-stop')
   if z is None:events.append('gamma-budget-stop');break
   zs.append(z)
  if len(zs)<na:history.append(events);continue
  zs=[sum(zs[j] for j in group) for group in groups]
  s=sum(zs)
  if s.lower()<ri(rho).upper():events.append('small-total-stop');history.append(events);continue
  pp=[z/s for z in zs];acc=(-sum(ri(c)*p for c,p in zip(cs,pp))).exp();v=ui(row[-1])
  if v.upper()<acc.lower():
   mid=[Q(str(z.center().exact_rational())) for z in zs];out=[z/sum(mid) for z in mid];events.append('outer-accept');history.append(events);status='accepted';break
  events.append('outer-reject' if v.lower()>=acc.upper() else 'outer-ambiguity-stop');history.append(events)
 small=(2*ri(rho))**ri(A)/R(B(ri(A+1)).gamma());beta=ri(K)*(gammafail+small+ri(Q(1,M))+ri(D)*pd+ri(Q(1,2**130)))+(1-(-ri(D)).exp())**K
 beta=R(min(R(1).lower(),beta.lower()),min(R(1).upper(),beta.upper()))
 return dict(status=status,sample=list(map(str,out)),history=history,shape_family='all positive rational theorem; public shapes<=16, <=64 atoms, each atom>=1/32',original_shapes=list(map(str,original_shapes)),component_shapes=list(map(str,aa)),component_groups=groups,bits_bound=K*(2*na*J+1)*Bbits,coupling_bad_probability=enc(beta),good_simplex_l1_error=enc(pd),unshifted_fisher_quadratic_error=enc(4*ri(g*g)*(pd+beta)),envelope_constants=[enc(c) for c in env],all_stops_unconditional=True,source_premise=d['source_semantics'],physical_randomness_certified=False)
if __name__=='__main__':cli(run)
