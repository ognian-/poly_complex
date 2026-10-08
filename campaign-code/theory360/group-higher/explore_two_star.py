from fractions import Fraction as Q
import json
import numpy as np
from scipy.optimize import linprog
import theory359_work2 as w
import theory348_integral as n
import theory349_integral as p
from pathlib import Path
roots=(0,1)
b0,b1=map(w.star,roots)
common=set(b0)&set(b1)
print('roots',[(v,n.VERTICES[v]) for v in roots],'shared',common)
a0=sorted(set(b0)-common);a1=sorted(set(b1)-common)
print(a0,a1)
cycles=list(n.top_basis().values())
A=np.array([[c.get(a,0) for a in range(324)] for c in cycles],dtype=float)
U=np.zeros((648,325)); U[:324,:324]=np.eye(324);U[324:,:324]=-np.eye(324);U[:,-1]=-1
records=[]
for i,j in [(a0[0],a1[0]),(a0[1],a1[1]),(a0[0],a1[-1]),(a0[-1],a1[-1])]:
 f={i:Q(b0[i]),j:Q(b1[j])}
 rhs=np.array([n.evaluate(f,c) for c in cycles],dtype=float)
 res=linprog(np.r_[np.zeros(324),1],A_ub=U,b_ub=np.zeros(648),A_eq=np.c_[A,np.zeros(84)],b_eq=rhs,bounds=[(None,None)]*324+[(0,None)],method='highs')
 print('pair',i,j,'status',res.status,'norm',res.fun,'cut',Q(1,7),flush=True)
 if res.success:
  g={a:Q(float(x)).limit_denominator(1000000) for a,x in enumerate(res.x[:324]) if abs(x)>1e-9}
  if p.periods(g)==p.periods(f):
   h=p.arithmetic_dual_contraction(3,n.add((g,1),(f,-1)))
   assert p.arithmetic_delta(2,h)==n.add((g,1),(f,-1))
   records.append({'edges':[i,j],'f':w.old_flow.encode(f),'g':w.old_flow.encode(g),'h':w.old_flow.encode(h),'norm':str(n.inf_norm(g))})
  else:print('exactFAIL')
Path('campaign-code/theory360/group-higher/exploration.json').write_text(json.dumps(records,indent=2)+'\n')
