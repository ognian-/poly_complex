"""Actual Fermat volume finite cylinders by exact Laurent expansion and Cauchy tail."""
import json,sys,itertools
from sage.all import QQ,LaurentPolynomialRing,PowerSeriesRing,RealIntervalField,RealBallField,ComplexBallField
R=RealIntervalField(192);B=RealBallField(192);C=ComplexBallField(192)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def run(d):
 if set(d)!={'schema','cut','order','event','conditional_cut'} or d['schema']!='Theory390GeometricCylinder-v1':raise ValueError('strict geometric cylinder schema')
 p=QQ(d['cut']);pc=QQ(d['conditional_cut']);N=d['order']
 if not isinstance(d['cut'],str) or not isinstance(d['conditional_cut'],str) or type(N)is not int or not 8<=N<=14 or p!=QQ(4)/9 or not 0<pc<1 or d['event']!='bit0=1,bit2=0':raise ValueError('actual geometric cylinder/event guard')
 A=LaurentPolynomialRing(QQ,3,'z');zs=A.gens();P=PowerSeriesRing(A,'h',default_prec=N+1);h=P.gen();Z=sum(zs);Zb=sum(1/z for z in zs);Z2=sum(z*z for z in zs);Z2b=sum(1/(z*z)for z in zs);D=(1+h*Z)*(1+h*Zb);v=3*h*h/D+h**4*(9-Z2*Z2b)/(4*D**2);w=P(1);power=P(1);coef=QQ(1)
 for j in range(1,N//2+1):coef*=QQ(3-2*j)/(2*j);power*=v;w+=coef*power
 poly=sum(w[k]*(QQ(1)/64)**k for k in range(N+1));tail=(QQ(11)/10)*(QQ(1)/8)**(N+1)/(1-(QQ(1)/8))
 # At |h|=1/8, |D|>=25/64, |v|<=3/25+18/(4*625)<.128; |sqrt(1+v)|<11/10.
 assert (QQ(3)/25)+(QQ(18)/2500)<(QQ(21)/100)
 memo={}
 def integral1(e,a,b):
  key=e,a,b
  if key not in memo:
   memo[key]=C(b-a)if e==0 else ((C(0,2*B.pi()*B(e*b))).exp()-(C(0,2*B.pi()*B(e*a))).exp())/C(0,2*B.pi()*B(e))
  return memo[key]
 def box(bounds):
  val=C(0)
  for ex,co in poly.dict().items():
   term=C(co)
   for e,(a,b)in zip(ex,bounds):term*=integral1(e,a,b)
   val+=term
  volume=QQ(1)
  for a,b in bounds:volume*=b-a
  err=R(tail*volume);return R(val.real())+R(-err.upper(),err.upper())
 full=[(QQ(0),QQ(1))]*3;norm=box(full);weights={}
 for bits in itertools.product(range(2),repeat=3):
  bounds=[(QQ(0),p)if b else(p,QQ(1))for b in bits];weights[''.join(map(str,bits))]=box(bounds)/norm
 marg=[sum(v for b,v in weights.items()if b[i]=='1')for i in range(3)];pair=sum(v for b,v in weights.items()if b[0:2]=='11');cov=pair-marg[0]*marg[1]
 event=sum(v for b,v in weights.items()if b[0]=='1' and b[2]=='0');conditional=weights['110']/event
 cond_cdf=box([(QQ(0),p),(QQ(0),pc),(p,QQ(1))])/(event*norm)
 xor=sum(v for b,v in weights.items()if b[0]!=b[1]);carry=pair;zero=1-xor;car_given_zero=carry/zero
 entropy=lambda x: -x*x.log()-(1-x)*(1-x).log();debt=zero*entropy(car_given_zero)
 assert cov.lower()>0 or cov.upper()<0
 assert event.lower()>QQ(20)/81 or event.upper()<QQ(20)/81
 # Exact symmetry under coordinate swap makes accepted01/10 equal unconditionally.
 return {'status':'certified-actual-geometric-joint-cylinder','volume_density':'sqrt(1+3/D+(9-|sum z_j²|²)/(4D²)),D=|64+sum z_j|²','coordinate':'s_i=theta_i/(2pi) mod1; u_i=3theta_i mod2pi=6pi*s_i mod2pi; bit_i=1 iff u_i/(2pi)<cut','cut':str(p),'order':N,'uniform_density_remainder':str(tail),'normalizer':enc(norm),'joint_weights':{k:enc(v)for k,v in weights.items()},'marginals':[enc(v)for v in marg],'covariance_bits01':enc(cov),'event_mass':enc(event),'iid_event_mass':'20/81 only for iid4/9 carrier','conditional_unused_bit1':enc(conditional),'conditional_cdf_at_cut':{'cut':str(pc),'F_event':enc(cond_cdf)},'unconditional_pair_extractor_fair_by_swap_symmetry':True,'repeated_output_independence_supplied':False,'conditional_extractor_using_event_fixed_bit':'rejected: bit0=1 is fixed, so accepted pair(bit0,bit1) is10 and emits a deterministic symbol','carry_probability':enc(carry),'conditional_carry_given_XOR0':enc(car_given_zero),'carry_conditional_entropy':enc(debt),'conditional_uniform_map':'F_event(t1) is strictly increasing from0 to1 because density is bounded positive. Conditional probability integral transform yields Uniform[0,1] and iid fair binary digits, while retaining event flag. Requires access to actual continuously distributed geometric coordinate.','original_itinerary_access_or_force_map':False,'automatic_promotions':0,'native_composition':False}
if __name__=='__main__':
 try:print(json.dumps(run(__import__('checks_v1').load_json(sys.argv[1])),indent=2))
 except Exception as e:print(json.dumps({'status':'rejected','error':str(e),'automatic_promotions':0}));sys.exit(2)
