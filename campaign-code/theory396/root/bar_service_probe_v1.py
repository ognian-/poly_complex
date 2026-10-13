from concurrent_bar_service_v1 import *
from itertools import product
from copy import deepcopy
D=Path(__file__).parent

def request(weights,word):
 return dict(schema='Theory396ConcurrentBarRequest-v1',receiver='actual-recorder-two-adjacent-squares-2-by-1',weights=weights,word=word,state='declared-faithful-first-path-state',sign_convention='suspension-degree-minus-one')

def main():
 A=Rectangle([Q(1,6),Q(1,3),Q(1,2)]);selectors=[dict(degree=k,basis_index=i)for k in range(3)for i in range(len(A.basis[k]))];bs=[A.basis_form(x['degree'],x['basis_index'])for x in selectors]
 for a in bs:
  k=A.deg(a)
  assert A.d(A.d(a))==A.zero(k+2)
  assert A.combine(k,[(A.d(A.h(a)),1),(A.h(A.d(a)),1)])==A.combine(k,[(a,1),(A.P(a),-1)])
  assert A.P(A.P(a))==A.P(a) and A.h(A.h(a))==A.zero(k-2)
  assert A.P(A.h(a))==A.h(A.P(a))==A.zero(k-1)
 checks=[]
 for n in [2,3]:
  for aa in product(bs,repeat=n):assert A.equation(aa)[0]
  checks.append(dict(arity=n,equations=len(bs)**n,scope='all homogeneous basis words'))
 # Changed retained-Y output probes: all length4 words over six selected
 # generators, including the Y-edge and a genuine2cell.
 inds=[0,1,2,6,9,13];small=[bs[i]for i in inds];nonzero=[];positive_degree=[]
 for idx in product(range(6),repeat=4):
  aa=tuple(small[i]for i in idx);assert A.equation(aa)[0];f=A.F(aa)
  if any(A.forms[f][1]):
   row=dict(word=[selectors[inds[i]]for i in idx],value=A.encoded(f));nonzero.append(row)
   if A.deg(f)==1:positive_degree.append(row)
 assert nonzero and positive_degree
 checks.append(dict(arity=4,equations=6**4,scope='all words in six declared vertex/edge/face generators',nonzero_F4=len(nonzero),positive_degree_F4=len(positive_degree)))
 positives=[]
 for weights,row in [(['1/6','1/3','1/2'],positive_degree[0]),(['1/7','2/7','4/7'],nonzero[-1])]:
  p=request(weights,row['word']);positives.append(dict(input=p,output=execute(p)))
 hostile=[]
 for field,value in [('state','original-physical-PF'),('sign_convention','unsigned'),('weights',['0','1/2','1/2']),('receiver','primitive-single-recorder-face')]:
  p=deepcopy(positives[0]['input']);p[field]=value
  try:execute(p)
  except ValueError as e:hostile.append(dict(input=p,reason=str(e)))
  else:raise AssertionError('hostileaccepted')
 w=[Q(1,6),Q(1,3),Q(1,2)];push=[Q(0),w[0],w[1]+w[2]];assert w!=push
 out=dict(schema='Theory396ConcurrentBarServiceProbe-v1',checks=checks,positive=positives,hostile=hostile,retained_Y_positive_degree_F4_examples=positive_degree[:4],declared_weights=list(map(str,w)),literal_successor_absorbing_endpoint_push=list(map(str,push)),literal_state_guard='On every finite terminated directed path, stationarity for deterministic successor with absorbing endpoint forces endpointdelta. No faithful triangular weight is a stationary physical/PF law for this chain.',automatic_promotions=0,native_composable=False)
 (D/'concurrent-bar-service-probe-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS',checks,'4hostiles,declaredphysicalstateguard')
if __name__=='__main__':main()
