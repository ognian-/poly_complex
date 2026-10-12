"""Exact ordered-quadratic-field PB checker; no atlas mutation."""
import json,sys,itertools,math
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,zero_matrix

def field():
 x=PolynomialRing(QQ,'x').gen()
 return NumberField(x*x-1609,'r',embedding=AA(1609).sqrt())

def run(d):
 required={'schema','initial','transition','depth','state_label','event_label','spectrum_claim','coefficient_field'}
 if set(d)!=required or d['schema']!='Theory392QuadraticPB-v1':raise ValueError('strict fields/schema')
 if d['coefficient_field']!='Q(sqrt(1609)); positive embedding':raise ValueError('exact ordered field required; no rounding')
 if d['state_label'] not in ['bulk-QED-Q-process','endpoint-QSD-initial-Q-process']:raise ValueError('explicit supported state required')
 if d['event_label']!='soft-cemetery-survival; original-physical-event-unidentified':raise ValueError('event cast rejected')
 if d['spectrum_claim']!='canonical-PB':raise ValueError('uniform spectrum cast rejected')
 if type(d['depth'])is not int or not 2<=d['depth']<=4:raise ValueError('depth2..4')
 K=field()
 def q(v):
  if not isinstance(v,list)or len(v)!=2 or not all(isinstance(z,str)for z in v):raise ValueError('field value must be pair of rational strings')
  return K(QQ(v[0]))+QQ(v[1])*K.gen()
 if len(d['initial'])!=2 or len(d['transition'])!=2 or any(len(z)!=2 for z in d['transition']):raise ValueError('binary Markov dimensions')
 pi=list(map(q,d['initial']));P=matrix(K,[[q(z)for z in row]for row in d['transition']]);mu0=vector(K,pi)
 if min(AA(z)for z in pi)<=0 or sum(pi)!=1 or any(min(AA(z)for z in row)<=0 or sum(row)!=1 for row in P.rows()):raise ValueError('strict positivity/normalization')
 r=K.gen();bulk=vector(K,[K(1)/2+13*r/3218,K(1)/2-13*r/3218]);endpoint=vector(K,[(r-23)/30,(53-r)/30]);actual=matrix(K,[[K(67)/36-r/36,-K(31)/36+r/36],[-K(41)/160+3*r/160,K(201)/160-3*r/160]])
 if d['state_label']=='bulk-QED-Q-process' and (mu0!=bulk or P!=actual):raise ValueError('bulk state identity mismatch')
 if d['state_label']=='endpoint-QSD-initial-Q-process' and (mu0!=endpoint or P!=actual):raise ValueError('endpoint state identity mismatch')
 def mass(w):return K(1)if not w else pi[w[0]]*math.prod(P[w[i-1],w[i]]for i in range(1,len(w)))
 words=list(itertools.product(range(2),repeat=d['depth']));masses=[mass(w)for w in words];W=matrix.diagonal(masses);Q=zero_matrix(K,len(words));ev=[]
 for k in range(d['depth']):
  for w in itertools.product(range(2),repeat=k):
   ids=[[i for i,v in enumerate(words)if v[:k+1]==w+(b,)]for b in [0,1]];m=mass(w);ms=[mass(w+(b,))for b in[0,1]];weight=m**(-3)
   for i in ids[0]:
    for j in ids[1]:
     co=weight*masses[i]*masses[j]/(ms[0]*ms[1]);Q[i,i]+=co;Q[j,j]+=co;Q[i,j]-=co;Q[j,i]-=co
   v=vector(K,[ms[1]/m if i in ids[0]else -ms[0]/m if i in ids[1]else 0 for i in range(len(words))]);lam=weight*m/(ms[0]*ms[1])+sum(mass(w[:a])**(-3)/mass(w[:a+1])for a in range(k));ev.append((w,lam,v))
 A=W.inverse()*Q
 assert A*vector(K,[1]*len(words))==0 and all(A*v==lam*v for w,lam,v in ev)
 assert all((v*W*z.column())[0]==0 for i,(w,l,v)in enumerate(ev)for ww,ll,z in ev[i+1:])
 assert matrix(K,[list(v)for w,l,v in ev]+[[1]*len(words)]).rank()==len(words)
 assert all(AA(l)>0 for w,l,v in ev)
 return dict(status='exact-ordered-field-PB-checked',state_label=d['state_label'],event_label=d['event_label'],stationary=mu0*P==mu0,leaf_masses=list(map(str,masses)),eigenvalues=[{'word':''.join(map(str,w)),'diameter':str(mass(w)**2),'lambda':str(l)}for w,l,v in ev],eigenbasis_rank=len(words),field='Q(r),r^2=1609,r>0',state_zeta_dimension='1/2 by written Perron proof',canonical_trace_factor=2,source_form_trace_factor='1/2',closed_infinite_form='sum lambda_v |<f,h_v>|^2; cylinder core',native_composition=False,automatic_promotions=0)

if __name__=='__main__':
 try:print(json.dumps(run(json.load(open(sys.argv[1]))),indent=2))
 except Exception as e:print(json.dumps({'status':'rejected','error':str(e),'automatic_promotions':0}));sys.exit(2)
