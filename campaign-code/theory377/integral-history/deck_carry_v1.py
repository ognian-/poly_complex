from itertools import product
from pathlib import Path
import json
P=Path(__file__).resolve().parent
G=list(product(range(3),repeat=4))
As=[[[1,0,0,0]]*4,[[2,-4,0,2],[-1,2,0,-1],[1,-2,0,1],[0,0,0,0]],[[1,2,0,0],[0,1,0,0],[0,0,-1,0],[0,0,0,3]]]
def mat(A,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def rem(a):return tuple(x%3 for x in a)
def quo(a):return tuple(x//3 for x in a)
results=[]
for A in As:
 n=0
 for a in G:
  for b in G:
   lhs=add(quo(mat(A,rem(add(a,b)))),mat(A,quo(add(a,b))))
   rhs=add(add(quo(mat(A,a)),quo(mat(A,b))),quo(add(rem(mat(A,a)),rem(mat(A,b)))))
   assert lhs==rhs;n+=1
 results.append(dict(A=A,all_pairs=n))
x=(2,0,0,0);A=As[1];assert quo(mat(A,x))!=(0,0,0,0)
r=dict(all_pairs=sum(x['all_pairs']for x in results),examples=results,seam_hostile=dict(A=A,vertex=x,actual_carry=quo(mat(A,x))),coefficient_rule='restriction/semilinearity, no ordinary tensor exactness',automatic_promotions=0)
(P/'deck-carry-receipt-v1.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))
