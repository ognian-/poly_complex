"""Exact finite cosine-chart metric and arcsine/Gamma spectral receiver."""
from fractions import Fraction as F
from math import comb
SCHEMA='Theory358ChebyshevMetricReceiver-v1'
def fixture():return {'schema':SCHEMA,'order':8,'time':'1/3','metric_point':'3/5','automatic_promotions':0,'source_card_cast':False}
def add(a,b):
 c=dict(a)
 for k,v in b.items():c[k]=c.get(k,F(0))+v
 return {k:v for k,v in c.items() if v}
def scale(a,k):return {i:v*k for i,v in a.items() if v*k}
def mul(a,b):
 out={}
 for i,x in a.items():
  for j,y in b.items():out[i+j]=out.get(i+j,F(0))+x*y
 return {i:v for i,v in out.items() if v}
def diff(a):return {i-1:i*v for i,v in a.items() if i}
def moment(n):return F(0) if n%2 else F(comb(n,n//2),4**(n//2))
def integrate(a):return sum((v*moment(i) for i,v in a.items()),F(0))
def generator(a):return add(mul({0:F(1),2:F(-1)},diff(diff(a))),scale(mul({1:F(1)},diff(a)),F(-1)))
def basis(order):
 out=[{0:F(1)}]
 if order:out.append({1:F(1)})
 for n in range(1,order):out.append(add(scale(mul({1:F(1)},out[-1]),F(2)),scale(out[-2],F(-1))))
 return out

def receive_packet(packet):
 if not isinstance(packet,dict) or set(packet)!={'schema','order','time','metric_point','automatic_promotions','source_card_cast'}:raise ValueError('literalChebyshevreceiver fields required')
 if packet['schema']!=SCHEMA or type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0 or packet['source_card_cast'] is not False:raise ValueError('literalnativeauthority guard')
 order=packet['order']
 if type(order) is not int or not 0<=order<=32:raise ValueError('finite order0..32 required')
 if any(type(packet[k]) not in (str,int) for k in ('time','metric_point')):raise ValueError('literalexactrationaltime/metricpoint required')
 t,u=F(packet['time']),F(packet['metric_point'])
 if t<0:raise ValueError('nonnegativeheat time required')
 if not -1<u<1:raise ValueError('strictrealcosine metricchart required')
 polynomials=basis(order);rows=[]
 for n,p in enumerate(polynomials):
  if generator(p)!=scale(p,F(-n*n)):raise AssertionError('nativeeigenvalueidentity failed')
  gram=[];energy=[]
  for m,q in enumerate(polynomials):
   g=integrate(mul(p,q));d=integrate(mul({0:F(1),2:F(-1)},mul(diff(p),diff(q))))
   expected=F(1) if n==m==0 else F(1,2) if n==m else F(0)
   if g!=expected or d!=m*m*g:raise AssertionError('nativeGram/energyidentity failed')
   gram.append(str(g));energy.append(str(d))
  rows.append({'degree':n,'polynomial':{str(k):str(v) for k,v in sorted(p.items())},'eigenvalue':n*n,'heat_multiplier':'exp('+str(-n*n*t)+')','Gram_row':gram,'Dirichlet_row':energy,'even_moment':str(moment(2*n))})
 return {'accepted':True,'input_sort':'Theory358ChebyshevMetricReceiverInput','output_sort':'Theory358ChebyshevMetricReceiverConstruction','mode':'cosine-Gamma-finite-spectral','order':order,'time':str(t),'metric_point':str(u),'inverse_chart_metric':str(1/(1-u*u)),'forward_diffusion_coefficient':str(1-u*u),'probability_density':'1/[pi sqrt(1-u^2)]','even_moment_Gamma_formula':'Gamma(m+1/2)/[sqrt(pi)Gamma(m+1)]','zero_sector':'span{T0=1}; retained','basis':rows,'positive_heat_kernel_proof':'campaign-code/theory358/search/cosine-metric-proof.md','finitebasis_allmodeauthority':'finitearithmeticonly; fullFourier/domainproof writtenseparately','native_originalpoly_adapter':False,'native_diffuse_A_adapter':False,'entropy_claim':False,'automatic_promotions':0,'source_card_cast':False}
