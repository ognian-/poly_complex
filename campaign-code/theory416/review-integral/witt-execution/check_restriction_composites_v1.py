from pathlib import Path
import json,hashlib
D=Path(__file__).parent;P=D.parent.parent/'witt-execution';path=P/'finite-module-and-matrices-v1.json';data=json.load(open(path));recs={(r['source_level'],r['operator']):r for r in data['induced_operator_matrices']['cokernel']}
def multiply(A,B):return[[sum(x*y for x,y in zip(row,col))%3 for col in zip(*B)]for row in A]
def rank_mod3(A):
 # Column-space elimination independent of the producer's row elimination.
 pivots={}
 for col in zip(*A):
  v=[x%3 for x in col]
  for i,u in sorted(pivots.items()):
   if v[i]:c=v[i];v=[(x-c*y)%3 for x,y in zip(v,u)]
  idx=next((i for i,x in enumerate(v)if x),None)
  if idx is not None:
   c=pow(v[idx],-1,3);pivots[idx]=[(c*x)%3 for x in v]
 return len(pivots)
R4=recs[4,'R']['matrix'];R3=recs[3,'R']['matrix'];R2=recs[2,'R']['matrix'];M2=multiply(R3,R4);M3=multiply(R2,M2);assert rank_mod3(M2)==3 and rank_mod3(M3)==1
pairs=lambda M:[[i+1,j+1,c]for i,row in enumerate(M)for j,c in enumerate(row)if c]
assert pairs(M2)==[[1,9,1],[2,18,1],[3,27,1]]and pairs(M3)==[[1,27,1]]
out={'schema':'Theory416WittFiniteRestrictionCompositesReview-v1','status':'PASS','input':{'path':str(path.resolve()),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()},'coefficient_field':'F3','receiver':'Cokernel of selected source q1 module into chosen27-weight target envelope','R_squared_4_to_2':{'rank':3,'nonzero_entries_one_based':pairs(M2)},'R_cubed_4_to_1':{'rank':1,'nonzero_entries_one_based':pairs(M3)},'scope':'Actual lengths1..4 only; no infinite tower, inverse limit or solid assertion','protected_execution_review_credit':0,'automatic_promotions':0}
(D/'restriction-composites-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual finite cokernel R^2 rank3; R^3 rank1')
