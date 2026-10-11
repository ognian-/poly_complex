from pathlib import Path
import json,copy,itertools
import lattice_flag_homotopy_v1 as m
R=Path(__file__).resolve().parent

def freeze(name,obj):
 p=R/name;assert not p.exists();p.write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
def base():
 return dict(schema=m.SCHEMA,prime=2,retained_exponent=1,source_dimensions=[2,2],target_dimensions=[2,2],source_differentials=[[[2,0],[0,2]]],target_differentials=[[[2,0],[0,2]]],map=[[[2,0],[0,2]],[[2,0],[0,2]]],lower_homotopy=[[[1,0],[0,1]]],source_flags=[[[[1,1],[0,2]],[[1,1],[0,2]]],[[[2,1],[0,2]],[[2,1],[0,2]]]],target_flags=[[[[1,1],[0,2]],[[1,1],[0,2]]],[[[2,1],[0,2]],[[2,1],[0,2]]]],source_operator=None,target_operator=None)
x=base();freeze('flags-positive-input-v1.json',x);o=m.check(x);assert o['solution_exists'] and o['affine_Zp_rank']==0;freeze('flags-positive-output-v1.json',o)
x=base();x.update(prime=3,retained_exponent=2,source_differentials=[[[3,0],[0,3]]],target_differentials=[[[3,0],[0,3]]],map=[[[6,0],[0,6]],[[6,0],[0,6]]],lower_homotopy=[[[2,0],[0,2]]]);freeze('flags-changed-input-v1.json',x);o=m.check(x);assert o['solution_exists'];freeze('flags-changed-output-v1.json',o)
# Nested flags whose individually admissible retained lifts conflict jointly.
x=base();x.update(source_differentials=[[[0,0],[0,0]]],target_differentials=[[[0,0],[0,0]]],map=[[[0,0],[0,0]],[[0,0],[0,0]]],source_flags=[[[[1,0],[0,1]],[[4,0],[0,1]]],[[[1,0],[0,1]],[[8,0],[0,2]]]],target_flags=[[[[4,0],[0,1]],[[1,0],[0,1]]],[[[8,4],[0,2]],[[1,0],[0,1]]]])
freeze('flags-joint-obstruction-input-v1.json',x);o=m.check(x);assert not o['solution_exists'];freeze('flags-joint-obstruction-output-v1.json',o)
for j in range(2):
 y=copy.deepcopy(x);y['source_flags']=[x['source_flags'][j]];y['target_flags']=[x['target_flags'][j]]
 o=m.check(y);assert o['solution_exists'];freeze(f'flags-single-stage-{j}-input-v1.json',y);freeze(f'flags-single-stage-{j}-output-v1.json',o)
# Exhaustive modulus16 reconstruction on this 4-coefficient hostile family.
counts=[]
for stage in [0,1,'both']:
 count=0
 for a,b,c,d in itertools.product(range(16),repeat=4):
  if (a%2,b%2,c%2,d%2)!=(1,0,0,1):continue
  one=(b%4==0)
  two=((b-2*d)%4==0 and (a-2*c)%1==0)
  # SourceB2=(8e1,2e2), targetB2=(8e1,4e1+2e2):
  # first column imposes no extra condition; second gives b-2d divisible4.
  if (one if stage==0 else two if stage==1 else one and two):count+=1
 counts.append(count)
assert counts[0]>0 and counts[1]>0 and counts[2]==0
hostiles=[]
for label,mut in [('composite-prime',lambda z:z.update(prime=4)),('singular-lattice',lambda z:z['source_flags'][0].__setitem__(0,[[0,0],[0,0]])),('non-descending-flags',lambda z:z['source_flags'][1].__setitem__(0,[[1,0],[0,1]])),('lost-cochain-map',lambda z:z['map'][1].__setitem__(0,[3,0])),('boolean-prime',lambda z:z.update(prime=True))]:
 z=base();mut(z);freeze('flags-hostile-'+label+'-input-v1.json',z)
 try:m.check(z)
 except ValueError as e:hostiles.append(dict(label=label,rejected=True,reason=str(e)))
 else:raise AssertionError(label)
freeze('flags-tests-v1.json',dict(status='PASS',positive_instances=4,joint_flag_obstructions=1,independent_modulus16_counts=counts,hostile_checks=hostiles,automatic_promotions=0,scope='Finite checks plus displayed exact Smith certificates; written theorem separately reviewed.'))
print('PASS',counts)
