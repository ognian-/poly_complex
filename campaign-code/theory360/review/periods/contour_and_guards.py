"""Independent direct contour integration and new literal ingress controls."""
import mpmath as mp
import json,copy
from pathlib import Path
import theory360_period_hodge as receiver
OUT=Path('campaign-code/theory360/review/periods')
mp.mp.dps=42
T=2*mp.pi*1j;logc=mp.log(mp.mpf('0.5'))
def contour(alpha,beta):
 total=0
 for seg in range(4):
  def integrand(s):
   tau=s if seg<2 else 1-s;e=mp.exp(T*tau)
   running=logc+T*tau;stationary=logc+mp.log(2-e)
   if seg==0:lt,lq=running,stationary;dt=T*e/2
   elif seg==1:lt,lq=stationary+T,running;dt=-T*e/2
   elif seg==2:lt,lq=running,stationary+T;dt=-T*e/2
   else:lt,lq=stationary,running;dt=T*e/2
   return mp.exp((alpha-1)*lt+(beta-1)*lq)*dt
  total+=mp.quad(integrand,[0,mp.mpf('0.25'),mp.mpf('0.5'),mp.mpf('0.75'),1])
 return total
def J(q):
 if q==int(q):
  if q>0:return mp.mpc(0)
  k=int(-q);return T*((-1)**k)/mp.factorial(k)
 return mp.expm1(T*q)*mp.gamma(q)
def exact_continuation(a,b):return -J(a)*J(b)*mp.rgamma(a+b)
fixtures=[('1/3','1/3'),('2/3','2/3'),('0','1/3'),('-1','1/3'),('1','1/3'),('1/3','-1/3'),('-2','2/3'),('0','0'),('1/3','2/3'),('-1/3','2/3')]
numerics=[]
for sa,sb in fixtures:
 a=mp.mpf(sa.split('/')[0])/mp.mpf(sa.split('/')[1])if '/'in sa else mp.mpf(sa)
 b=mp.mpf(sb.split('/')[0])/mp.mpf(sb.split('/')[1])if '/'in sb else mp.mpf(sb)
 got=contour(a,b);wanted=exact_continuation(a,b);err=abs(got-wanted)
 assert err<mp.mpf('1e-36')*max(1,abs(wanted)),(sa,sb,got,wanted,err)
 numerics.append(dict(alpha=sa,beta=sb,absolute_error=str(err),continuation_value=str(wanted),numerical_value=str(got)))
p=json.load(open(OUT/'second-snapshot/native-input-identity.json'))
good=receiver.receive_packet(copy.deepcopy(p));assert good['accepted']
bad=[]
for k,v in [('automatic_promotions',True),('automatic_promotions',1),('source_card_cast',True),('original_C4_added',True),('original_C4_added',1),('branch','monodromy-inverse'),('orientation','negative-first-loop'),('sheets',[True,0,0,0]),('sheets',[3,0,0,0]),('permutation',[0,1,2,3,True]),('permutation',[0,1,2,3,3])]:
 q=copy.deepcopy(p);q[k]=v;bad.append((k,str(v),q))
for field,value in [('segments',[True,0,0]),('segments',[4,0,0]),('parameters',['1.0','0','0']),('parameters',['-1/3','0','0']),('parameters',['1/121','0','0']),('parameters',['1/59','0','0']),('parameters',['1/0','0','0']),('parameters',['01','0','0']),('parameters',[0,'0','0'])]:
 q=copy.deepcopy(p);q['sample'][field]=value;bad.append(('sample.'+field,str(value),q))
bad.append(('output-cast','output',good))
rejections=[]
for field,value,q in bad:
 try:receiver.receive_packet(q)
 except ValueError as e:rejections.append(dict(field=field,value=value,rejection=str(e)))
 else:raise AssertionError(('guard accepted',field,value))
out={'schema':'Theory360IndependentContourAndIngressReview-v1','automatic_promotions':0,'direct_piecewise_contour_integrals':numerics,'numerical_authority':'supportive42digit integration only; analytic continuation proof supplies exact authority','strict_ingress_rejects':rejections,'new_actual_profile_accepted':True,'old_constructor_replays':0,'source_card_cast_accepted':False}
(OUT/'contour-and-guard-receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'direct_contour_fixtures':len(numerics),'strict_rejects':len(rejections),'maximum_absolute_error':str(max(mp.mpf(r['absolute_error'])for r in numerics))},indent=2))
