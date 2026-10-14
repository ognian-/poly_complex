from sage.all import *
from pathlib import Path
import json,itertools
D=Path(__file__).parent;p=json.load(open(D/'Hermitian-all2-output-v1.json'));F=GF(2);J=matrix(F,6,6,lambda i,j:0 if i==j else 1);JE=matrix(F,[[0,1],[1,0]]);T=matrix(F,next(t['matrix']for t in p['selected_triples']if t['shifts']==[0,1,2]));blocks=[T[2*i:2*i+2,:]for i in range(3)];delta=vector(F,[1,0,0,0,0,0]);rows=[]
for co in itertools.product([0,1],repeat=3):
 m=sum((co[i]*blocks[i]for i in range(3)),zero_matrix(F,2,6));norm=m*J.inverse()*m.transpose();assert norm in [zero_matrix(F,2),JE]
 rows.append({'coefficients':list(co),'delta_killed':(m*delta).is_zero(),'norm_odd':norm==JE,'rank':int(m.rank())})
print(rows)
(D/'Hermitian-retract-output-v1.json').write_text(json.dumps({'schema':'Theory406HermitianDeltaRetract-v1','input':'actualMhalf deck triple; branchWeilpairing δiδj=−1 fori≠j','rows':rows,'authority':'Parity of actual Rosati scalar from complete etale2torsion; does not compute exact norm or normmod5','automatic_promotions':0},indent=2)+'\n')
