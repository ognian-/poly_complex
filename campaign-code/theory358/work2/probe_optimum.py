from pathlib import Path
from fractions import Fraction as Q
import json, sys
import numpy as np
from scipy.optimize import linprog
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
import theory348_integral as native
import theory349_integral as period
root=79
cycles=[native.boundary(4,{v:1},native.COMPLETED) for v in range(81) if v!=root]
cycles+=[native.coordinate_inclusion(3,{a:1},native.RETAINED) for a in native.AXIS_SETS[3]]
A=np.array([[z.get(e,0) for e in range(324)] for z in cycles],dtype=float)
f={period.edge_address(0,(0,0,0,0)):Q(1,10)}
b=np.array([float(native.evaluate(f,z)) for z in cycles])
Ae=np.column_stack([A,np.zeros(84)])
Ai=np.zeros((648,325));Ai[:324,:324]=np.eye(324);Ai[324:,:324]=-np.eye(324);Ai[:,-1]=-1
c=np.zeros(325);c[-1]=1
res=linprog(c,A_ub=Ai,b_ub=np.zeros(648),A_eq=Ae,b_eq=b,bounds=[(None,None)]*324+[(0,None)],method='highs')
assert res.success,res.message
r=Q(float(res.x[-1])).limit_denominator(10**6)
g={e:Q(float(v)).limit_denominator(10**6) for e,v in enumerate(res.x[:324]) if abs(v)>1e-10}
y=[Q(float(v)).limit_denominator(10**6) for v in res.eqlin.marginals]
check=[native.evaluate(g,z)==native.evaluate(f,z) for z in cycles]
w=[sum(y[i]*Q(int(A[i,e])) for i in range(84)) for e in range(324)]
low=sum(y[i]*native.evaluate(f,z) for i,z in enumerate(cycles))
out={'schema':'Theory358FixedBranchLPProposal-v1','authority':'numericalproposal thenexactrationalchecks; globalmodularbranch notyetproved','automatic_promotions':0,'rational_radius':str(r),'input':[[e,str(v)] for e,v in f.items()],'output':[[e,str(v)] for e,v in g.items()],'dual_y':[str(v) for v in y],'dual_l1':str(sum(abs(v) for v in w)),'dual_lower':str(low),'all84_equalities':all(check),'actualnorm':str(native.inf_norm(g)),'scipy_message':res.message}
(R/'campaign-code/theory358/work2/fixed-branch-proposal.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('input','output','dual_y')}))
