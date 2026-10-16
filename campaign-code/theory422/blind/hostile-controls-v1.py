from fractions import Fraction as Q
from pathlib import Path
import datetime, hashlib, json, math
OUT=Path(__file__).resolve().parent

def put(name,data):
 with (OUT/name).open('x') as f: json.dump(data,f,indent=2,sort_keys=True);f.write('\n')

def mult(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
prospective=dict(schema='Theory422BlindHostileProspective-v1',frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),controls=[
 dict(id='classical-hodge',probe='Rank of a single rational generator in Q^2 is one, while the target rank is two.',scope='A rank-only guard witness; no claim that either abstract coordinate is a cycle or Hodge class.'),
 dict(id='categorical-kahler',probe='Compare I_2 and [[1,1/2],[1/2,1]]: both positive with identical diagonal and different off-diagonal response.',scope='Shows diagonal positivity cannot determine the full response; does not decide the named geometric receiver.'),
 dict(id='discrete-lie',probe='For zero differential and C2 action swapping two basis vectors, test T=diag(1,-1); chain compatibility holds, action compatibility fails.',scope='Exact stabilizer/equivariance guard example in degree zero, not a geometric building obstruction.'),
 dict(id='condensed-perfectoid',probe='Rational vectors (1/p) over the first five primes have least common denominator product(p); common denominators grow with stage.',scope='Finite arithmetic witness only; accompanying all-prime argument gives the ordinary product/tensor counterexample, not a solid-completed result.'),
 dict(id='orthogonal-jones',probe='Every proper leading principal block of diag(1,1,1,-1) is positive while the full matrix has negative determinant.',scope='Finite positivity does not certify all tower depths; not a constructed Markov trace or subfactor counterexample.')],automatic_promotions=0)
put('prospective-hostile-v1.json',prospective)
S=[[0,1],[1,0]];T=[[1,0],[0,-1]]
primes=[2,3,5,7,11];denoms=[];d=1
for p in primes:d=math.lcm(d,p);denoms.append(d)
results=[
 dict(probe_id='classical-hodge',input_columns=[[1,0]],rank=1,target_rank=2,missing_coordinate=[0,1],rejected_global_span=True),
 dict(probe_id='categorical-kahler',first_matrix=[['1','0'],['0','1']],second_matrix=[['1','1/2'],['1/2','1']],determinants=[str(Q(1)),str(Q(1)-Q(1,2)**2)],same_diagonal=True,different_off_diagonal=True),
 dict(probe_id='discrete-lie',action=S,map=T,ST=mult(S,T),TS=mult(T,S),equivariant=mult(S,T)==mult(T,S),chain_differential=0),
 dict(probe_id='condensed-perfectoid',prime_prefix=primes,least_common_denominators=denoms,finite_stages_only=True),
 dict(probe_id='orthogonal-jones',diagonal=[1,1,1,-1],leading_principal_determinants=[1,1,1,-1],full_positive_definite=False)]
assert results[1]['determinants']==['1','3/4'] and not results[2]['equivariant'] and denoms==[2,6,30,210,2310]
put('hostile-results-v1.json',dict(schema='Theory422BlindHostileResults-v1',results=results,automatic_promotions=0,authority='Exact elementary rational computations; no receiver-local benchmark theorem.'))
print(json.dumps(dict(controls=len(results),all_checks_passed=True,automatic_promotions=0)))
