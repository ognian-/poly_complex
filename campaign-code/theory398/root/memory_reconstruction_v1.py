from sage.all import QQ,matrix,vector
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;R=D.parents[2]
p=R/'campaign-code/theory398/root/marked-flux-metric-v1.json';raw=p.read_bytes();L=matrix(QQ,json.loads(raw)['boundary_capacitance']);I=matrix.identity(QQ,81)
checks=[]
for i,j in [(0,1),(0,3),(1,2)]:
 rest=[k for k in range(81)if k!=j];J=matrix(QQ,81,80)
 for k,v in enumerate(rest):J[v,k]=1
 J[j,rest.index(i)]=1
 d=vector(QQ,81);d[i]=1;d[j]=-1
 Q=matrix(QQ,81,1,list(d))*matrix(QQ,1,81,list(d))/2;E=I-Q
 G=J.T*J;P=G.inverse()*J.T
 A=P*L*J;u=P*L*d;v=d*L*J/2;lam=d*L*d/2;C=matrix(QQ,80,1,list(u))*matrix(QQ,1,80,list(v))
 # Alternate ordering: merged coordinate is kept at its original index.
 assert P*J==matrix.identity(QQ,80) and J*P==E
 assert C==P*L**2*J-A**2 and C.rank()==1 and lam>0
 assert P*L**3*J==A**3+A*C+C*A+lam*C
 z=QQ(3);response=P*(z*I+L).inverse()*J
 assert (z*matrix.identity(QQ,80)+A-C/(z+lam))*response==matrix.identity(QQ,80)
 assert(z*matrix.identity(QQ,80)+A-C/lam)*response!=matrix.identity(QQ,80)
 assert G*C==(G*matrix(QQ,80,1,list(u)))*(G*matrix(QQ,80,1,list(u))).T/2
 T=I-L/(QQ(66)/5);F=P*T*J
 assert P*T**2*J-F**2==C/(QQ(66)/5)**2 and C!=0
 checks.append(dict(pair=[i,j],lambda_value=str(lam),memory_trace=str(C.trace()),rank=1,third_derivative_block_identity=True,z3_resolvent=True,static_hostile=True,stationary_Markov_defect=True,initial_detail_coupling_nonzero=bool(u)))
out=dict(schema='Theory398RootIndependentMemoryReview-v1',automatic_promotions=0,input=dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),cases=checks,scope='Exact rational alternative coarse-coordinate ordering, new z=3 resolvent and third-derivative identity; written finite selfadjoint proof separately reviewed. No original physical clock, integral lattice or chain-cup map inferred.')
(D/'memory-reconstruction-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS three independent changed memory reconstructions')
