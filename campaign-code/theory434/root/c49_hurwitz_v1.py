"""Exact pure-Hurwitz action on the full retained C49 inner Nielsen set."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];srcpath=R/'campaign-code/theory433/root/branch_nielsen_v1.py';src=srcpath.read_text();ns={'__file__':str(srcpath)}
# Necessary new input: group law and complete enumeration; stop before historical artifact write.
exec(src[:src.index('out=dict(')],ns)
G,mul,inv,conj,one,valid,classes,orbits=[ns[k]for k in ['G','mul','inv','conj','one','valid','classes','orbits']]
def canon(t):return min(tuple(conj(g,a)for a in t)for g in G)
reps=sorted({canon(t)for t in valid});index={t:i for i,t in enumerate(reps)};assert len(reps)==6

def hurwitz(t,i,sign=1):
 t=list(t);a,b=t[i:i+2]
 t[i:i+2]=[mul(mul(a,b),inv[a]),a] if sign==1 else [b,mul(mul(inv[b],a),b)]
 return tuple(t)
def product(t):
 p=one
 for a in t:p=mul(p,a)
 return p
perms=[]
for i in range(3):
 action=[]
 for t in reps:
  tt=hurwitz(hurwitz(t,i),i)
  assert product(tt)==one and all(a in c for a,c in zip(tt,classes)) and tt in valid
  assert hurwitz(hurwitz(tt,i,-1),i,-1)==t
  action.append(index[canon(tt)])
 assert sorted(action)==list(range(6));perms.append(action)
# All braid relators on the full literal tuples, including reordered classes.
for t in valid:
 for i in range(2):
  left=hurwitz(hurwitz(hurwitz(t,i),i+1),i)
  right=hurwitz(hurwitz(hurwitz(t,i+1),i),i+1)
  assert left==right
 assert hurwitz(hurwitz(t,0),2)==hurwitz(hurwitz(t,2),0)
 assert all(product(hurwitz(t,i))==one for i in range(3))
unseen=set(range(6));oo=[]
while unseen:
 seed=min(unseen);seen={seed};todo=[seed]
 while todo:
  a=todo.pop()
  for perm in perms:
   b=perm[a]
   if b not in seen:seen.add(b);todo.append(b)
 oo.append(sorted(seen));unseen-=seen
# Full purebraid generators A_ij = sigma_(j-1)...sigma_(i+1) sigma_i² sigma_(i+1)^-1...sigma_(j-1)^-1.
pure=[]
for i in range(3):
 for j in range(i+1,4):
  actions=[]
  for t in reps:
   tt=t
   for k in range(j-1,i,-1):tt=hurwitz(tt,k)
   tt=hurwitz(hurwitz(tt,i),i)
   for k in range(i+1,j):tt=hurwitz(tt,k,-1)
   assert all(a in c for a,c in zip(tt,classes)) and product(tt)==one
   actions.append(index[canon(tt)])
  assert sorted(actions)==list(range(6));pure.append(dict(i=i,j=j,permutation=actions))
seen={0};todo=[0]
while todo:
 a=todo.pop()
 for item in pure:
  b=item['permutation'][a]
  if b not in seen:seen.add(b);todo.append(b)
out=dict(schema='Theory434C49PureHurwitz-v1',status='PASS-EXACT-FULL-TUPLE-ACTION',source_input={'path':str(srcpath.relative_to(R)),'sha256':hashlib.sha256(srcpath.read_bytes()).hexdigest()},inner_representatives=reps,adjacent_squares=perms,adjacent_square_orbits=oo,full_pure_generators=pure,full_pure_orbit_from_zero=sorted(seen),literal_tuples_checked=len(valid),braid_relators=True,conjugacyclasses_preserved=True,product_preserved=True,actual_fixed_branch_tuple_identified=False,original98_marking=False,guards=['Inner conjugacy only; no Aut(G) quotient','Pure braid motion changes basedloops and movesbranchpoints during path','One Hurwitzcomponent is not one originalmarking or an explicit chainmap','Conditional98polarization remains conditional despite monodromyorbit'],automatic_promotions=0)
(D/'c49-hurwitz-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('pure',len(seen),'of6; adjacentorbits',oo)
