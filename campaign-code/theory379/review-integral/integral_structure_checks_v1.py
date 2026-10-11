"""Independent sparse cubical, Lie, module, and initialized-history checks."""
import sys,json,gzip,runpy,itertools,random
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import sympy as S
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent;P=HERE.parent/'integral-history'
def load(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def save(n,x):(HERE/n).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def clean(x):return {k:v for k,v in x.items() if v}
def add(x,y,s=1):
 z=defaultdict(int,x)
 for k,v in y.items():z[k]+=s*v
 return clean(z)
V=list(itertools.product(range(3),repeat=4));C={k:[(a,I) for a in V for I in itertools.combinations(range(4),k)] for k in range(5)};IX={k:{c:i for i,c in enumerate(C[k])}for k in C}
def val(f,a,I,ch):return (-1)**sum((a[j]//3)*((ch>>j)&1) for j in range(4))*f.get(IX[len(I)][tuple(t%3 for t in a),I],0)
def shift(a,J):return tuple(t+(j in J) for j,t in enumerate(a))
def delta(f,k,ch):
 if k>=3:return {}
 r={}
 for j,(a,I) in enumerate(C[k+1]):
  z=sum((-1)**s*(val(f,shift(a,[i]),I[:s]+I[s+1:],ch)-val(f,a,I[:s]+I[s+1:],ch)) for s,i in enumerate(I))
  if z:r[j]=z
 return r
def cup(f,k,ch,g,l,dh):
 if k+l>3:return {}
 r={}
 for j,(a,I) in enumerate(C[k+l]):
  z=0
  # Binary assignment of each axis is an independent diagonal enumeration.
  for labels in itertools.product([0,1],repeat=k+l):
   if labels.count(0)!=k:continue
   J=tuple(i for i,x in zip(I,labels) if x==0);K=tuple(i for i,x in zip(I,labels) if x==1)
   sign=(-1)**sum(labels[s]>labels[t] for s in range(len(I)) for t in range(s+1,len(I)))
   z+=sign*val(f,a,J,ch)*val(g,shift(a,J),K,dh)
  if z:r[j]=z
 return r
def apply(cols,f):
 r={}
 for j,v in f.items():r=add(r,cols[j],v)
 return r

def cubical():
 arrays=load(P/'character-dga-power-matrices-v1.json.gz');basis=0;cones=0
 for row in arrays:
  ch=row['character'];d=[[dict(c) for c in cs] for cs in row['delta_columns']];f=[[dict(c) for c in cs] for cs in row['power2_pullback_columns']]
  for k in range(4):
   reconstructed=[{} for _ in C[k]];power=[{} for _ in C[k]]
   if k<3:
    for target,(a,I) in enumerate(C[k+1]):
     for s,i in enumerate(I):
      J=I[:s]+I[s+1:]
      for b,coeff in [(shift(a,[i]),(-1)**s),(a,-(-1)**s)]:
       source=IX[k][tuple(v%3 for v in b),J];sign=(-1)**sum((b[j]//3)*((ch>>j)&1) for j in range(4))
       reconstructed[source]=add(reconstructed[source],{target:coeff*sign})
   for target,(a,I) in enumerate(C[k]):
    for eps in itertools.product(range(2),repeat=k):
     b=list(2*v for v in a)
     for i,e in zip(I,eps):b[i]+=e
     source=IX[k][tuple(v%3 for v in b),I];sign=(-1)**sum((b[j]//3)*((ch>>j)&1) for j in range(4))
     power[source]=add(power[source],{target:sign})
   assert reconstructed==d[k] and power==f[k]
   for j in range(len(C[k])):
    assert not (apply(d[k+1],d[k][j]) if k<2 else {})
    if k<3:assert delta(f[k][j],k,0)==apply(f[k+1],d[k][j]);cones+=1
    basis+=1
  # Degree -1 term is Cchi^0, with cone differential(Fa,-da).
  for j in [0,40,80]:
   assert add(delta(f[0][j],0,0),apply(f[1],d[0][j]),-1)=={};cones+=1
 rng=random.Random(379);identities=0
 def co(k):return {i:rng.choice([-2,-1,1,2]) for i in rng.sample(range(len(C[k])),min(9,len(C[k])))}
 for ch,dh in itertools.product(range(16),repeat=2):
  for k,l in [(0,0),(0,1),(1,0),(0,2),(2,0),(1,1)]:
   f,g=co(k),co(l)
   assert delta(cup(f,k,ch,g,l,dh),k+l,ch^dh)==add(cup(delta(f,k,ch),k+1,ch,g,l,dh),cup(f,k,ch,delta(g,l,dh),l+1,dh),(-1)**k);identities+=1
 for ch,dh,eh in [(15,9,6),(7,8,12),(0,0,0),(1,2,4)]:
  for k,l,m in [(0,1,2),(1,1,1),(2,0,1),(0,0,3)]:
   f,g,h=co(k),co(l),co(m)
   assert cup(cup(f,k,ch,g,l,dh),k+l,ch^dh,h,m,eh)==cup(f,k,ch,cup(g,l,dh,h,m,eh),l+m,dh^eh);identities+=1
 # An independent seam example rejects forgetting the character monodromy.
 f={IX[0][((0,0,0,0),())]:1};seam=IX[1][((2,0,0,0),(0,))]
 assert delta(f,0,1)[seam]==-1 and delta(f,0,0)[seam]==1
 # Actual product-power nonnaturality and noncommutativity are checked from retained vectors.
 out=load(P/'character-dga-power-cones-v1.json');f={IX[0][((1,0,0,0),())]:1};g={IX[1][((1,0,0,0),(0,))]:1};pc=[[dict(c) for c in cs] for cs in arrays[0]['power2_pullback_columns']]
 defect=add(apply(pc[1],cup(f,0,0,g,1,0)),cup(apply(pc[0],f),0,0,apply(pc[1],g),1,0),-1)
 assert defect==dict(out['power2_multiplicative_defect']) and defect
 assert add(cup(f,0,0,g,1,0),cup(g,1,0,f,0,0),-1)==dict(out['strict_commutator'])
 # Native Laurent columns retain deck lifts, including the auxiliary degree4 action.
 native=load(P/'native-power2-matrices-v1.json.gz');count=0
 for row in native:
  src=row['source'];a=src['vertex'];I=tuple(src['axes']);expected=[]
  for eps in itertools.product(range(2),repeat=len(I)):
   b=[2*t for t in a]
   for j,e in zip(I,eps):b[j]+=e
   expected.append(dict(vertex=[v%3 for v in b],deck=[v//3 for v in b],axes=list(I),coefficient=1))
  assert sorted(row['image'],key=lambda x:(x['deck'],x['vertex']))==sorted(expected,key=lambda x:(x['deck'],x['vertex']));count+=1
 n=load(P/'native-power2-v1.json');assert len(n['selected_pi3_image'])==16 and len(n['selected_attaching_sphere_image'])==64
 return dict(character_columns=basis,cochain_and_cone_checks=cones,changed_cup_identities=identities,seam_sign_hostile=True,strict_multiplicativity_hostile=True,native_laurent_columns=count,pi3_nonzero_boundary_faces=64)

def lie():
 def dec(rows):return {tuple(t['word']):Q(t['coefficient']) for t in rows}
 def mul(x,y):
  z=defaultdict(int)
  for u,a in x.items():
   for v,b in y.items():z[u+v]+=a*b
  return clean(z)
 def br(x,y):return add(mul(x,y),mul(y,x),-1)
 def var(x):return {(x,):1}
 def sub(x,m):
  z={}
  for w,a in x.items():
   p={():a}
   for letter in w:p=mul(p,m[letter])
   z=add(z,p)
  return z
 old=load(HERE.parent.parent/'theory378/review-integral/repair/receipt-v1.json');new=load(P/'heisenberg-degree3-v1.json')
 d={int(k):[{g:dec(p) for g,p in row.items()} for row in rows] for k,rows in old['faces'].items()};s={int(k):[{g:dec(p) for g,p in row.items()} for row in rows] for k,rows in old['degeneracies'].items()}
 d[3]=[{g:dec(p) for g,p in row.items()} for row in new['degree3_faces']];s[2]=[{g:dec(p) for g,p in row.items()} for row in new['degree2_degeneracies']]
 x,y,A,B,C,D,T=map(var,['x','y','A','B','C','D','T']);Qpoly=add(T,add(br(add(A,B,-1),y),br(add(C,D,-1),x),-1));W=br(A,Qpoly)
 Z=add(br(y,var('R')),br(x,var('S')),-1)
 assert [sub(Qpoly,f) for f in d[2]]==[{}, {}, Z]
 assert W and W==dec(new['W']) and all(not sub(W,f) for f in d[2])
 assert W.get(('A','T'))==1 and W.get(('T','A'))==-1
 count=0
 for g in new['degree3_generators']:
  for i,j in itertools.combinations(range(4),2):assert sub(d[3][j][g],d[2][i])==sub(d[3][i][g],d[2][j-1]);count+=1
 for g in old['generators']['2']:
  for j in range(3):
   for i in range(4):
    expected=var(g) if i in [j,j+1] else sub(d[2][i if i<j else i-1][g],s[1][j-1 if i<j else j])
    assert sub(s[2][j][g],d[3][i])==expected;count+=1
 for g in old['generators']['1']:
  for j in range(2):
   for i in range(j+1):assert sub(s[1][j][g],s[2][i])==sub(s[1][i][g],s[2][j+1]);count+=1
 assert count==168
 weights={'x':1,'y':1,'R':3,'S':3,'A':3,'B':3,'C':3,'D':3,'T':4}
 assert {sum(weights[z] for z in w) for w in W}=={7}
 for g,weight in new['generator_weights'].items():
  for f in d[3]:assert all(sum(weights[z] for z in w)==weight for w in f[g])
 return dict(identities=count,nonzero_W=True,W_weight=7,positive_weight_continuity=True,interval_labels=new['interval_degree3_labels'],interval_construction='degreewise free coproduct over simplex labels; face/degeneracy label maps supply all identities; endpoint copies retain U',all_matching_surjectivity=False)

def exterior_tag_eml():
 ext=runpy.run_path(str(P/'exterior_resolution_v1.py'))['run'];tag=runpy.run_path(str(P/'initialized_tag_v1.py'))
 # New three-variable map has mixed-degree columns and is a left module map.
 data=dict(schema='FiniteRationalExteriorResolutionInput-v1',variables=3,target_rank=1,columns=[[0,1,0,0,0,0,1,0],[0,0,1,0,0,1,0,0]],steps=2)
 out=ext(data);save('exterior-new-input-v1.json',data);save('exterior-new-output-v1.json',out)
 def left(v,a,n):
  z=S.zeros(len(v),1);N=2**n
  for j,x in enumerate(v):
   b=j%N
   if a&b:continue
   inversions=sum(i>k for i in range(n) if a>>i&1 for k in range(n) if b>>k&1)
   z[(j//N)*N+(a|b)]+=(-1)**inversions*x
  return z
 for step in out['steps']:
  F=S.Matrix(step['expanded_differential']);G=S.Matrix(step['expanded_next_differential']);K=F.nullspace()
  JK=S.Matrix.hstack(*[left(v,1<<i,3) for v in K for i in range(3)])
  assert F*G==S.zeros(F.rows,G.cols) and G.rank()==len(K)
  assert len(K)-JK.rank()==step['minimal_kernel_generator_count']
 # A unit column makes the map an isomorphism and terminates the segment honestly.
 unit=ext(dict(schema='FiniteRationalExteriorResolutionInput-v1',variables=1,target_rank=1,columns=[[1,0]],steps=3));assert unit['free_ranks']==[1,1,0]
 tests=0
 for m,v,Pd in [(2,2,[[],[0,1,1]]),(3,2,[[1],[],[0,2]])]:
  for length in range(v,v+3):
   for w in itertools.product(range(m),repeat=length):
    s=tag['enc'](w,m);n,h=tag['step'](s,1,m,v,Pd);assert tag['undo'](n,h,m,v,Pd)==(s,1);tests+=1
 cyc=tag['run'](dict(schema='InitializedRetainedTagInput-v1',alphabet_size=2,deletion=2,productions=[[0,0],[0,0]],initial_word=[0,0],step_budget=19));assert not cyc['halted'] and cyc['budget_exhausted'] and len(cyc['steps'])==19
 limited=tag['run'](dict(schema='InitializedRetainedTagInput-v1',alphabet_size=2,deletion=2,productions=[[0]*256,[0]*256],initial_word=[0]*256,step_budget=128))
 assert not limited['halted'] and not limited['budget_exhausted']
 # EML formulas expressed solely through subtraction, f, and retained c=1.
 x,y=S.symbols('x y');sub=lambda a,b:a-b;f=lambda t:t**3+t+1;c=S.Integer(1);zero=sub(c,c);neg=lambda x:sub(zero,x);plus=lambda a,b:sub(a,neg(b));two=plus(c,c);four=plus(two,two)
 q6=lambda z:sub(sub(f(plus(z,c)),f(sub(z,c))),four)
 bilinear=sub(sub(q6(plus(x,y)),q6(x)),q6(y));assert S.expand(bilinear)==12*x*y
 G=S.Matrix([x,y,bilinear]);metric=S.simplify(G.jacobian([x,y]).T*G.jacobian([x,y]));assert S.expand(metric.det())==1+144*(x*x+y*y)
 return dict(exterior_new_free_ranks=out['free_ranks'],exterior_minimal_quotient_dimensions=[z['minimal_kernel_generator_count']for z in out['steps']],unit_presentation_terminates=True,tag_empty_and_nonempty_production_inverses=tests,nonterminating_fixed_word_budget_stop=True,word_limit_qualification=dict(steps=len(limited['steps']),halted=limited['halted'],budget_exhausted=limited['budget_exhausted'],reason='internal 4096 word-length stop is not named in output'),EML_uses_only=['subtraction','f','c=1'],EML_scaled_bilinear_exact=True)

if __name__=='__main__':
 out=dict(schema='Theory379IntegralIndependentStructureChecks-v1',automatic_promotions=0)
 out['cubical']=cubical();print('Cubical matrices, cone variance, products PASS',flush=True)
 out['lie']=lie();print('Heisenberg cycle and all identities PASS',flush=True)
 out['exterior_tag_eml']=exterior_tag_eml();print('Exterior, tag, EML PASS',flush=True)
 save('structure-checks-v1.json',out)
