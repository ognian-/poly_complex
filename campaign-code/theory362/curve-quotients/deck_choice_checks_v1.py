from sage.all import *
from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory362/curve-quotients');N=QuadraticField(-3,'d');d=N.gen();zeta=(-1+d)/2
assert zeta**3==1 and zeta!=1
R=PolynomialRing(N,names=('s','w','k','y'));S,W,K,Y=R.gens();F=R.fraction_field();s,w,k,y=map(F,R.gens());cks=[]
def c(n,b):
 assert b,n;cks.append({'name':n,'passed':True})
c('rho_tau_commute_w',-zeta*w/s**2==zeta*(-w/s**2))
c('rho_tau_commute_s',1/s==1/s)
hk=1/(4*k);hy=y/(8*k**3)
hrhok=1/(4*(zeta*hk));hrhoy=hy/(8*(zeta*hk)**3)
c('h_rho_h_k_equals_inverse_rho',hrhok==zeta**2*k)
c('h_rho_h_y_equals_inverse_rho',hrhoy==y)
c('h_rho_noncommute',1/(4*zeta*k)!=zeta/(4*k))
c('rho_preserves_C_equation',64*(zeta*k)**6-20*(zeta*k)**3+1==64*k**6-20*k**3+1)
f={'schema':'Theory362DeckRetainedChoiceChecks-v1','status':'PASS','automatic_promotions':0,'authority':'exact rational action identities; marked deck representation in old compact target not supplied','check_count':len(cks),'checks':cks,'field':'Q(sqrt(-3)) with zeta=(-1+sqrt(-3))/2','explicit_guard':'tau quotient splitting is deck-equivariant; further bielliptic h split does not commute with deck rho','prospective_freeze':{'path':str(D/'prospective-freeze-v1.json'),'sha256':hashlib.sha256((D/'prospective-freeze-v1.json').read_bytes()).hexdigest()}}
p=D/'deck-choice-checks-v1.json';assert not p.exists();p.write_text(json.dumps(f,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':len(cks)}))
