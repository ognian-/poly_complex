"""New exact b1,b3 character connections on the unchanged literal root path."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
F=CyclotomicField(5); zeta=F.gen(); T=PolynomialRing(F,'tau'); tau=T.gen(); Q=T.fraction_field();R=PolynomialRing(Q,'x');x=R.gen()
a=[Q((1-tau)*j+tau*zeta**j) for j in range(5)]
f=prod(x-b for b in a);fx=f.derivative();ft=R([c.derivative() for c in f.list()])
inv=sum(prod((x-a[k]) for k in range(5) if k!=i)/(prod(a[i]-a[k] for k in range(5) if k!=i)**2) for i in range(5))
assert (inv*fx)%f==1
out=[]
for b in [1,3]:
 alpha=QQ(b-2)/6; rows=[]
 for j in range(4):
  r=(x**j*ft*inv)%f
  p,rem=(alpha*(x**j*ft-r*fx)-r.derivative()*f).quo_rem(f)
  assert rem==0 and p.degree()<=3
  rows.append([str(p[k]) for k in range(4)])
 out.append(dict(b=b,alpha=str(alpha),matrix=rows))
o=dict(schema='Theory406OriginalCharacterConnections-v1',automatic_promotions=0,root_path=list(map(str,a)),characters=out,exact_four_polynomial_identities_per_character=True,old_b0_transport_reused=False)
(D/'original-character-connections-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print('PASS new exact b1,b3 Gauss-Manin connections',flush=True)
