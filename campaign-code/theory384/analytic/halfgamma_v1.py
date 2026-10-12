"""Declared disjoint fair-bit half-integer Gamma proposals and conditional Fisher."""
from common_v1 import *
def run(d):
 keys={'schema','shapes','rates','total','bits','cut_bits','min_sum','attempts','prefixes','source_semantics'}
 if not isinstance(d,dict) or set(d)!=keys or d['schema']!='Theory384HalfGamma-v1':raise ValueError('schema')
 if d['source_semantics']!='disjoint-coordinate-product-fair-bits-external-premise':raise ValueError('product-source premise')
 if not isinstance(d['shapes'],list) or not 2<=len(d['shapes'])<=8:raise ValueError('shape count')
 aa=list(map(rational,d['shapes']));hh=[2*a for a in aa]
 if not all(h.denominator==1 and 1<=h<=16 for h in hh):raise ValueError('positive half-integer shapes only')
 hh=list(map(int,hh));J=sum(hh);A=sum(aa);n=len(aa)
 if J>48:raise ValueError('shape bound')
 if not isinstance(d['rates'],list) or len(d['rates'])!=n:raise ValueError('rates')
 rates=list(map(rational,d['rates']));g=rational(d['total']);rho=rational(d['min_sum']);bits=integer(d['bits'],64,192);cut=integer(d['cut_bits'],8,48);K=integer(d['attempts'],1,256)
 if bits<cut+16 or not all(0<b<=64 for b in rates) or not 0<g<=16 or not Q(1,2**32)<=rho<=1:raise ValueError('parameter bounds')
 M=2**bits;eta=Q(1,2**cut);L=ri(cut)*R(2).log();dz=ri(J)*(ri(Q(1,M)/eta)+4*R.pi()*L/ri(M));pd=2*dz/ri(rho)
 if dz.upper()>=ri(rho).lower():raise ValueError('normalization precision')
 rows=d['prefixes']
 if not isinstance(rows,list) or len(rows)!=K:raise ValueError('attempt rows')
 for row in rows:
  if not isinstance(row,list) or len(row)!=2*J+1:raise ValueError('disjoint coordinate count')
  for v in row:integer(v,0,M-1)
 cs=[g*(b-min(rates)) for b in rates];D=max(cs);hist=[];out=[Q(1)]+[Q(0)]*(n-1);status='attempt-budget-stop'
 for row in rows:
  if any(Q(row[2*j],M)<eta for j in range(J)):hist.append('log-endpoint-stop');continue
  zs=[];pos=0
  for h in hh:
   z=R(0)
   for k in range(h):
    u=R(ri(Q(row[2*pos],M)).lower(),ri(Q(row[2*pos]+1,M)).upper());v=R(ri(Q(row[2*pos+1],M)).lower(),ri(Q(row[2*pos+1]+1,M)).upper());z+=-u.log()*(2*R.pi()*v).cos()**2;pos+=1
   zs.append(z)
  s=sum(zs)
  if s.lower()<ri(rho).upper():hist.append('normalization-stop');continue
  ps=[z/s for z in zs];acc=(-sum(ri(c)*p for c,p in zip(cs,ps))).exp();u=R(ri(Q(row[-1],M)).lower(),ri(Q(row[-1]+1,M)).upper())
  if u.upper()<acc.lower():
   mid=[Q(str(z.center().exact_rational())) for z in zs];tot=sum(mid);out=[z/tot for z in mid];hist.append('accept');status='accepted';break
  if u.lower()>=acc.upper():hist.append('reject')
  else:hist.append('unresolved-enclosure-stop')
 small=(2*ri(rho))**ri(A)/R(B(ri(A+1)).gamma())
 beta=ri(K)*(ri(J*eta+Q(1,M))+small+ri(D)*pd+ri(Q(1,2**140)))+(1-(-ri(D)).exp())**K
 beta=R(min(R(1).lower(),beta.lower()),min(R(1).upper(),beta.upper()))
 return dict(status=status,sample=list(map(str,out)),history=hist,half_normal_components=J,total_shape=str(A),bits_bound=K*(2*J+1)*bits,coupling_bad_probability=enc(beta),good_simplex_l1_error=enc(pd),fisher_quadratic_error=enc(4*ri(g*g)*(pd+beta)),unshifted_fisher='g^2 Var(v.P), |v_i|<=1',all_stopped_unresolved_and_attempt_events_unconditional=True,physical_bit_source_certified=False,general_non_half_integer_shapes=False)
if __name__=='__main__':cli(run)
