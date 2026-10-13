"""Candidate callable exact threshold guard. No atlas admission or law sampling."""
from fractions import Fraction as Q
import json,re,sys

def need(p,s):
 if not p:raise ValueError(s)
def rational(v):
 need(type(v)is str and len(v)<=64 and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',v),'canonical bounded rational string required')
 q=Q(v);need(str(q)==v,'reduced canonical rational required');return q
def unique_object(pairs):
 z={}
 for k,v in pairs:
  need(k not in z,'duplicate JSON field');z[k]=v
 return z
def execute(z):
 need(type(z)is dict and set(z)=={'schema','receiver','a','p','theta_interval','derivative_order','legs','claim'},'exact request fields required')
 need(z['schema']=='Theory397DampingRequest-v1' and z['receiver']=='literal-time5-Thorin-law','literal receiver required')
 a,p=rational(z['a']),rational(z['p']);need(0<a<=8 and 0<p<=128,'bounded positive a,p required')
 th=z['theta_interval'];need(type(th)is list and len(th)==2,'theta interval required');lo,hi=map(rational,th);need(Q(1,8)<=lo<=hi<=8,'positive compact damping interval required')
 r=z['derivative_order'];need(type(r)is int and 0<=r<=4,'derivative order0..4 required')
 legs=z['legs'];need(type(legs)is list and len(legs)==2 and all(type(x)is str and len(x)<=32 and x for x in legs),'two dependency labels required')
 need(z['claim']in['same-copy-trace','independent-two-leg','uniform-derivative-envelope'],'named claim required')
 need(z['claim']!='independent-two-leg' or legs[0]!=legs[1],'independent legs require distinct primitive labels plus independently supplied product law')
 threshold=1+Q(3,2)*a;uniform=1+2*a
 need(p>threshold,'trace diverges at or below p=1+3a/2')
 if z['claim']=='uniform-derivative-envelope':need(p>uniform,'this pointwise derivative envelope requires p>1+2a')
 return {'schema':'Theory397DampingWitness-v1','trace_threshold':str(threshold),'uniform_sufficient_threshold':str(uniform),'derivative_order':r,'theta_interval':list(map(str,[lo,hi])),'source_kernel':'h_n(theta,x)=(n+1)^(-p/2) exp(-theta*c_n*x)(x-kappa(theta*c_n)); c_n=(n+1)^(-a)','derivative_envelope':'Every fixed theta derivative orderr<=4 is bounded by C(r,lo,hi)*(n+1)^a. For a derivatives add(log(n+1))^r; same strict summability inequalities apply.','dependency': 'same-copy expectation retained'if legs[0]==legs[1]else 'distinct labels checked; product-law evidence remains a receiver input, not inferred from strings','scope':'finite Thorin mass5/2; actual low-c second moment exponent3/2; original undamped first moment excluded','automatic_promotions':0,'native_composition':False}
def main():
 try:
  raw=sys.stdin.read(65537);need(len(raw)<=65536,'input cap');z=json.loads(raw,object_pairs_hook=unique_object);print(json.dumps(execute(z),sort_keys=True));return0=0
 except (ValueError,TypeError,KeyError,ZeroDivisionError)as e:print(json.dumps({'status':'REJECTED','reason':str(e),'automatic_promotions':0}));return0=2
 return return0
if __name__=='__main__':sys.exit(main())
