from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import importlib.util,json,random
D=Path(__file__).resolve().parent;P=D.parent/'integral-history'
s=importlib.util.spec_from_file_location('cubical',P/'cubical_power_homotopy_v1.py');M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
# Independent chain boundary on the unwrapped integral cover.
def degree(c):return sum(d for a,d in c)
def boundary(c):
 out=defaultdict(int);before=0
 for i,(a,d)in enumerate(c):
  if d:
   for v,sg in [(a+1,1),(a,-1)]:out[c[:i]+((v,0),)+c[i+1:]]+=(-1)**before*sg
  before+=d
 return dict(out)
def diagonal(c):
 out=defaultdict(int);edges=[i for i,(a,d)in enumerate(c)if d]
 for bits in product([0,1],repeat=len(edges)):
  left_axes={i for i,bit in zip(edges,bits)if bit};l=[];r=[]
  for i,(a,d)in enumerate(c):l.append((a,int(i in left_axes)));r.append((a+int(i in left_axes),int(d and i not in left_axes)))
  sign=(-1)**sum(i<j for i in edges if i not in left_axes for j in left_axes)
  out[tuple(l),tuple(r)]+=sign
 return dict(out)
def subdiv(c,m):
 choices=[[(m*a+j,1)for j in range(m)]if d else[(m*a,0)]for a,d in c]
 return{tuple(t):1 for t in product(*choices)}
def H(c,m,wrong_sign=False):
 out=defaultdict(int)
 for pivot,(a,d)in enumerate(c):
  if not d:continue
  choices=[]
  for i,(a,d)in enumerate(c):
   a=m*a
   if not d:choices.append([((a,0),(a,0))]);continue
   if i==pivot:choices.append([((a+j,1),(a+k,1))for j in range(m)for k in range(j+1,m)])
   elif i<pivot:choices.append([((a,0),(a+j,1))for j in range(m)]+[((a+j,1),(a+m,0))for j in range(m)])
   else:choices.append([((a+j,0),(a+j,1))for j in range(m)]+[((a+j,1),(a+j+1,0))for j in range(m)])
  for term in product(*choices):
   l,r=zip(*term);sg=(-1)**(sum(d for a,d in c[:pivot])+sum(term[i][1][1]*term[j][0][1]for i in range(4)for j in range(i+1,4)))
   out[tuple(l),tuple(r)]+=sg
 return {c:a for c,a in out.items()if a}
def push_add(out,m,c=1):
 for x,a in m.items():out[x]+=a*c
def clean(d):return{x:a for x,a in d.items()if a}
count=0;nonzero=0
for m in [1,2,3,4]:
 for k in range(4):
  for I in combinations(range(4),k):
   c=tuple((a,int(i in I))for i,a in enumerate((2,-1,3,0)));lhs=defaultdict(int);rhs=defaultdict(int)
   for x,a in subdiv(c,m).items():push_add(lhs,diagonal(x),a)
   for (l,r),a in diagonal(c).items():
    for ll,b in subdiv(l,m).items():
     for rr,e in subdiv(r,m).items():lhs[ll,rr]-=a*b*e
   for (l,r),a in H(c,m).items():
    for ll,b in boundary(l).items():rhs[ll,r]+=a*b
    for rr,b in boundary(r).items():rhs[l,rr]+=a*b*(-1)**degree(l)
   for x,a in boundary(c).items():push_add(rhs,H(x,m),a)
   assert clean(lhs)==clean(rhs),(m,c);count+=1;nonzero+=bool(clean(lhs))
rng=random.Random(803);public=[];mutant=None
for m,p,q,ch,dh in [(2,1,2,15,7),(3,2,1,13,10),(4,1,1,9,6),(3,0,3,11,3)]:
 left=[[i,rng.randrange(-5,6)]for i in rng.sample(range(len(M.CELLS[p])),min(24,len(M.CELLS[p])))];right=[[i,rng.randrange(-5,6)]for i in rng.sample(range(len(M.CELLS[q])),min(24,len(M.CELLS[q])))];v=dict(schema='CubicalPowerHomotopyInput-v1',power=m,left_degree=p,right_degree=q,left_character=ch,right_character=dh,left=left,right=right)
 o=M.execute(v);public.append(dict(power=m,degrees=[p,q],characters=[ch,dh],nonzero_defect=len(o['multiplicative_defect']),coefficient_count=len(o['homotopy'])))
 if o['multiplicative_defect']:mutant=v
assert mutant
old=M.homotopy
M.homotopy=lambda *args,**kwargs:{i:-v for i,v in old(*args,**kwargs).items()}
try:M.execute(mutant);raise AssertionError('Wrong homotopy orientation survived')
except ArithmeticError:pass
out=dict(status='PASS',independent_cover_chain_identities=count,nonzero_chain_defects=nonzero,new_cochain_pilots=public,negative_homotopy_mutant_rejected=True,coefficient='Z',all_powers_theorem='The written tensor telescoping argument extends all positive m; callable program remains 1..4.',automatic_promotions=0)
(D/'cubical-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
