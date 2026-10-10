from pathlib import Path
from itertools import permutations,combinations,product
from functools import lru_cache
from collections import defaultdict,Counter
from fractions import Fraction
import json
O=Path(__file__).resolve().parent
identity=((),(0,0,0))
def wordmul(a,b):
 w=list(a)
 for x in b:
  if w and w[-1]==-x:w.pop()
  else:w.append(x)
 return tuple(w)
def mul(g,h):return(wordmul(g[0],h[0]),tuple(a+b for a,b in zip(g[1],h[1])))
def gen(k):return ((k,), (0,0,0)) if k>0 else ((),tuple(int(j==-k-1) for j in range(3)))
def plus(*terms):
 d=defaultdict(int)
 for c,v in terms:
  for k,a in v.items():d[k]+=c*a
 return {k:a for k,a in d.items() if a}
def shift(g,c):return {(mul(g,k[0]),k[1],k[2]):v for k,v in c.items()}
def boundary(c):
 out=defaultdict(int)
 for (g,x,I),coef in c.items():
  if x is not None:
   for gg,sgn in [(mul(g,gen(x)),1),(g,-1)]:out[(gg,None,I)]+=sgn*coef
  for j,a in enumerate(I):
   J=I[:j]+I[j+1:];sgn=(-1)**(j+int(x is not None))
   out[(mul(g,gen(-a-1)),x,J)]+=sgn*coef;out[(g,x,J)]-=sgn*coef
 return {k:v for k,v in out.items() if v}
def H(c):
 out=defaultdict(int)
 for (g,x,I),coef in c.items():
  if x is not None:continue
  w,n=g;prefix=()
  for letter in w:
   if letter>0:out[((prefix,n),letter,I)]+=coef;prefix=wordmul(prefix,(letter,))
   else:
    prefix=wordmul(prefix,(letter,));out[((prefix,n),-letter,I)]-=coef
  for a in range(3):
   if a in I:break
   start=list(n)
   for b in range(a):start[b]=0
   start[a]=0
   for exponent,sgn in (([(j,1) for j in range(n[a])]) if n[a]>=0 else [(j,-1) for j in range(n[a],0)]):
    loc=list(start);loc[a]=exponent;out[(((),tuple(loc)),None,tuple(sorted((a,)+I)))]+=coef*sgn
 return {k:v for k,v in out.items() if v}
@lru_cache(None)
def p(gs):
 if not gs:return {(identity,None,()):1}
 rhs=shift(gs[0],p(gs[1:]))
 for j in range(len(gs)-1):rhs=plus((1,rhs),((-1)**(j+1),p(gs[:j]+(mul(gs[j],gs[j+1]),)+gs[j+2:])))
 rhs=plus((1,rhs),((-1)**len(gs),p(gs[:-1])))
 ans=H(rhs);assert boundary(ans)==rhs,(gs,ans,rhs)
 return ans
def sgnperm(order):return (-1)**sum(order[i]>order[j] for i in range(len(order)) for j in range(i+1,len(order)))
def beta(x,I):
 gs=(([gen(x)] if x is not None else [])+[gen(-a-1) for a in I]);out=[]
 for order in permutations(range(len(gs))):out.append((sgnperm(order),tuple(gs[i] for i in order)))
 return out
checked=0
for x in [None,1,2,570]:
 for r in range(4):
  for I in combinations(range(3),r):
   if x is None and not I:continue
   ans=plus(*[(sgn,p(gs)) for sgn,gs in beta(x,I)]);want={(identity,x,I):1};assert ans==want,(x,I,ans,want);checked+=1
# Arbitrary noncommuting graph words/inverse powers are allowed bar entries.
controls=[(gen(1),gen(2)),(mul(gen(1),gen(2)),gen(-1)),(((1,2,-1),(2,-1,0)),((2,-1),(0,3,-2))),tuple(gen(x) for x in [1,-1,-2,-3])]
for gs in controls:p(gs)
# Contraction holds on full actual group ring product, not just augmentation.
contraction=0
for w,n,x,I in product([(),(1,),(1,2,-1),(-2,1)],[(0,0,0),(2,-1,3)], [None,1], [(),(0,),(1,2),(0,1,2)]):
 c={((w,n),x,I):1};lhs=plus((1,boundary(H(c))),(1,H(boundary(c))))
 want=c if x is not None or I else plus((1,c),(-1,{(identity,None,()):1}))
 assert lhs==want,(c,lhs,want);contraction+=1
# Every ordinary interval map, including both constants; operators transport labels.
labels={n:[(0,)*k+(1,)*(n+1-k) for k in range(n+2)] for n in range(4)}
facechecks=degchecks=0
for n in range(1,4):
 for tau in labels[n]:
  for i in range(n+1):assert tau[:i]+tau[i+1:] in labels[n-1];facechecks+=1
for n in range(3):
 for tau in labels[n]:
  for i in range(n+1):assert tau[:i]+(tau[i],)+tau[i:] in labels[n+1];degchecks+=1
# Finite majority-dynamics fibre: the same coarse current edge counts can have distinct next laws.
edges=list(combinations(range(4),2));initial=(1,1,-1,-1);fibres=defaultdict(list)
for mask in range(1<<len(edges)):
 E=[edges[i] for i in range(len(edges)) if mask>>i&1];deg=[[0,0] for _ in range(4)]
 for a,b in E:deg[a][int(initial[b]<0)]+=1;deg[b][int(initial[a]<0)]+=1
 counts=(sum(initial[a]>0 and initial[b]>0 for a,b in E),sum(initial[a]<0 and initial[b]<0 for a,b in E),sum(initial[a]!=initial[b] for a,b in E))
 nxt=tuple(initial[i] if deg[i][0]==deg[i][1] else 1 if deg[i][0]>deg[i][1] else -1 for i in range(4));fibres[counts].append(dict(mask=mask,edges=E,fine_degrees=deg,next=nxt,next_plus=sum(v==1 for v in nxt)))
chosen=None
for coarse,items in fibres.items():
 if len({x['next_plus'] for x in items})>1:
  chosen=(coarse,items);break
assert chosen
coarse,items=chosen;law=Counter(x['next_plus'] for x in items);fibre=dict(initial=initial,coarse=coarse,conditional_uniform_fibre=items,next_plus_law={str(k):str(Fraction(v,len(items))) for k,v in law.items()},representative_lumpability=False,source='2609.14957v1; fine-state conditioning, present coarse one-step law only')
# New class-three history witness: nested commutator leading Magnus term.
def mult_poly(a,b,D=3):
 z=defaultdict(int)
 for u,c in a.items():
  for v,d in b.items():
   if len(u+v)<=D:z[u+v]+=c*d
 return {w:c for w,c in z.items() if c}
def inv_poly(a,D=3):
 u={k:-v for k,v in a.items() if k};res={():1};power={():1}
 for _ in range(D):power=mult_poly(power,u,D);res=plus((1,res),(1,power))
 return res
def comm(a,b):return mult_poly(mult_poly(mult_poly(a,b),inv_poly(a)),inv_poly(b))
X={():1,('X',):1};Y={():1,('Y',):1};nested=comm(X,comm(X,Y));lead={k:v for k,v in nested.items() if k};assert lead=={('X','X','Y'):1,('X','Y','X'):-2,('Y','X','X'):1}
receipt=dict(schema='Theory369ActualBarMatchingHistoryChecks-v1',status='PASS',automatic_promotions=0,full_G='F570 x Z^3',graph_first_signed_shuffle_basis_cases=checked,bar_reverse_degree_max=4,tree_laurent_contraction_cases=contraction,arbitrary_word_bar_controls=len(controls),actual_full_universal_d4_retained=True,Q_has_no_fourth_cells=True,cylinder_counts={str(n):len(v) for n,v in labels.items()},cylinder_face_checks=facechecks,cylinder_degeneracy_checks=degchecks,interval_variance='tau labels copied R_n summands; precomposition changes label; not fixed endpoint-preserving interval self-maps',matching_sections_authority='written exact proof; finite label checks do not themselves construct Lie objects',fold_conditional_fibre=fibre,nested_history_leading_magnus=[dict(word=''.join(k),coefficient=v) for k,v in lead.items()],native_checker_calls=0,original_parent_closed=False)
(O/'bar-matching-history-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n');print('PASS actual bar inverse through degree4; matching labels; conditional fibre; class-three history')
