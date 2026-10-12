"""Canonical Markov PB finite-form checker. Zeta theorem is in written proof."""
import json,sys,itertools,math
from sage.all import QQ,matrix,vector,zero_matrix
from joint_gamma_v1 import load

def run(d):
 if set(d)!={'schema','initial','transition','depth','spectrum_claim'} or d['schema']!='Theory391CanonicalPB-v1':raise ValueError('strict schema and fields')
 if type(d['depth'])is not int or not 2<=d['depth']<=4:raise ValueError('depth2..4')
 if d['spectrum_claim']!='canonical-PB':raise ValueError('ad hoc16^k eigenvalue cast is rejected')
 if not isinstance(d['initial'],list)or len(d['initial'])!=2 or not isinstance(d['transition'],list)or len(d['transition'])!=2 or any(not isinstance(r,list)or len(r)!=2 for r in d['transition']):raise ValueError('2x2 positive Markov matrix')
 if not all(isinstance(v,str)for v in d['initial']+sum(d['transition'],[])):raise ValueError('rational strings required')
 pi=list(map(QQ,d['initial']));P=[list(map(QQ,r))for r in d['transition']]
 if min(pi)<=0 or sum(pi)!=1 or any(min(r)<=0 or sum(r)!=1 for r in P):raise ValueError('strict positivity and normalized rows')
 def mass(w):return QQ(1)if not w else pi[w[0]]*math.prod(P[w[i-1]][w[i]]for i in range(1,len(w)))
 N=d['depth'];words=list(itertools.product(range(2),repeat=N));mu=[mass(w)for w in words];W=matrix.diagonal(mu);Q=zero_matrix(QQ,len(words));ev=[]
 for k in range(N):
  for w in itertools.product(range(2),repeat=k):
   ids=[[i for i,v in enumerate(words)if v[:k+1]==w+(b,)]for b in [0,1]];m=mass(w);ms=[mass(w+(b,))for b in[0,1]];weight=m**(-3)
   for i in ids[0]:
    for j in ids[1]:
     co=weight*mu[i]*mu[j]/(ms[0]*ms[1]);Q[i,i]+=co;Q[j,j]+=co;Q[i,j]-=co;Q[j,i]-=co
   v=vector(QQ,[ms[1]/m if i in ids[0] else -ms[0]/m if i in ids[1] else 0 for i in range(len(words))]);lam=weight*m/(ms[0]*ms[1])+sum(mass(w[:a])**(-3)/mass(w[:a+1])for a in range(k));ev.append((w,lam,v))
 A=W.inverse()*Q;assert A*vector(QQ,[1]*len(words))==0;assert all(A*v==lam*v for w,lam,v in ev);assert all((v*W*z.column())[0]==0 for i,(w,lam,v)in enumerate(ev)for ww,ll,z in ev[i+1:])
 return dict(status='checked-canonical-Markov-PB-finite-form',leaf_masses=list(map(str,mu)),eigenvalues=[{'word':''.join(map(str,w)),'diameter':str(mass(w)**2),'lambda':str(lam)}for w,lam,v in ev],eigenbasis_rank=matrix(QQ,[list(v)for w,lam,v in ev]+[[1]*len(words)]).rank(),canonical_zeta_state='mu by pinned Perron-residue written proof; checker establishes finite form/eigenvectors',uniform16k_claim=False,source_state='actual positive Markov law',native_composition=False,automatic_promotions=0)
if __name__=='__main__':
 try:print(json.dumps(run(load(sys.argv[1])),indent=2))
 except Exception as e:print(json.dumps(dict(status='rejected',error=str(e),automatic_promotions=0)));sys.exit(2)
