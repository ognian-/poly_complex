"""Prospective arithmetic diagnostic; classification proof in companion derivation."""
import json
from pathlib import Path

def chi(n,p):
 v=pow(n%p,(p-1)//2,p);return 0 if v==0 else 1 if v==1 else -1

def calc(p,a):
 a%=p;D=(a*a-1)%p
 assert p>3 and a not in(0,1,p-1)
 di=pow(D,-1,p)
 ep=lambda x:(x**3+9*x*x-24*x*di+16*di*di)%p
 em=lambda x:(1-x**3)%p
 te=-sum(chi(ep(x),p) for x in range(p));t0=-sum(chi(em(x),p) for x in range(p))
 ntwo=(1+sum(ep(x)==0 for x in range(p)))*(1+sum(em(x)==0 for x in range(p)))
 out={'p':p,'a':a,'Eplus_trace':te,'Eminus_trace':t0,'Aminus_2torsion':ntwo,'Kummer_points':1+p*p+2*p+te*t0+p*ntwo}
 for name,c in [('Y',-1),('Ytw',di*di)]:
  e0=1+a*a
  S=sum(chi(x**3+c*(u*u-4*a*a)**3*(u-e0)**2,p) for u in range(p) for x in range(p))
  d4=[]
  for r in (2*a,-2*a):
   b3=c*(2*r)**3*(r-e0)**2
   roots=sum((x**3+b3)%p==0 for x in range(p));d4.append(1+roots)
  split=chi(c,p)==1
  ns=2+sum(d4)+(2 if split else 0)+(6 if split else 2)
  out[name]={'sum':S,'root_traces_D4':d4,'split_IV_IVstar':split,'NS18_trace_div_p':ns,'points':1+p*p+p*ns+S}
 return out
r=[calc(p,a) for p in (5,7,11,13,17,19,23,29,31,37,41,43) for a in (2,3) if a%p not in(0,1,p-1)]
Path(__file__).with_name('finite-probe-v1.json').write_text(json.dumps({'status':'diagnostic-pending-independent-review','results':r},indent=2)+'\n')
for x in r:print(x['p'],x['a'],x['Eplus_trace']*x['Eminus_trace'],x['Y']['sum'],x['Ytw']['sum'], x['Kummer_points'],x['Y']['points'],x['Ytw']['points'])
