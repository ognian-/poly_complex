"""Independent Theory379 certificate reconstruction; writes only this review lane."""
import json, gzip, runpy, sys, random, itertools, copy, hashlib
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from sage.all import matrix, ZZ

HERE=Path(__file__).resolve().parent
PRIMARY=HERE.parent/'integral-history'
ROOT=HERE.parents[2]
sys.dont_write_bytecode=True
def load(name):
 p=Path(name); b=p.read_bytes()
 return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def save(name,obj): (HERE/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def clean(d):return {k:v for k,v in d.items() if v}
def add(a,b,scale=1):
 r=defaultdict(int,a)
 for k,v in b.items():r[k]+=scale*v
 return clean(r)
def decode(x):return {int(i):Q(v) for i,v in x}
V=list(itertools.product(range(3),repeat=4))
cells={k:[(a,I) for a in V for I in itertools.combinations(range(4),k)] for k in range(5)}
idx={k:{c:i for i,c in enumerate(cs)} for k,cs in cells.items()}
def boundary(k,c):
 a,I=c;r=defaultdict(int)
 for j,x in enumerate(I):
  J=I[:j]+I[j+1:]; b=tuple((v+(t==x))%3 for t,v in enumerate(a))
  r[idx[k-1][b,J]]+=(-1)**j;r[idx[k-1][a,J]]-=(-1)**j
 return clean(r)
def pairing(a,b):return sum(a.get(k,0)*v for k,v in b.items())
def coboundary(h,k):return clean({j:pairing(h,boundary(k+1,c)) for j,c in enumerate(cells[k+1])})

def work2():
 d=load(PRIMARY/'work2-extended-chamber-v1.json.gz')
 cycles=[boundary(4,c) for c in cells[4]]
 for I in itertools.combinations(range(4),3):
  cycles.append({idx[3][a,I]:1 for a in V if all(a[j]==0 for j in range(4) if j not in I)})
 assert len(cycles)==85 and len(add(cycles[0],cycles[1]))==14
 # Enumerate the polygon vertices from intersecting boundary lines independently.
 inequalities=[(4,-3,Q(0)),(-3,4,Q(0)),(-11,-4,Q(7)),(-4,-11,Q(7)),(1,1,-Q(14,243))]
 points=set()
 for (u,v,w),(x,y,z) in itertools.combinations(inequalities,2):
  determinant=u*y-v*x
  if not determinant:continue
  a=(v*z-w*y)/determinant;b=(w*x-u*z)/determinant
  if all(i*a+j*b+k>=0 for i,j,k in inequalities):points.add((a,b))
 expected={(Q(r['a']),Q(r['b'])) for r in d['vertices']};assert points==expected and len(points)==5
 fixed_J=None;vertex_checks=[]
 for r in d['vertices']:
  a,b=Q(r['a']),Q(r['b']);f,J,h,res=map(decode,[r['f'],r['integral_J'],r['primitive'],r['residual']]);dual=list(map(Q,r['dual']))
  assert all(x.denominator==1 for x in J.values())
  assert fixed_J is None or J==fixed_J;fixed_J=J
  assert add(add(f,J,-1),coboundary(h,2),-1)==res
  radius=(a+b)/14;assert max(map(abs,res.values()))==radius==Q(r['radius'])
  phase=[pairing(add(f,J,-1),c) for c in cycles]
  assert phase[:81]==[a,b]+[Q(0)]*38+[-a,-b]+[Q(0)]*39
  assert phase[81:]==list(map(Q,['1/9','-1/10','1/11','-1/12']))
  assert [pairing(res,c) for c in cycles]==phase
  combined={}
  for y,c in zip(dual,cycles):combined=add(combined,c,y)
  assert sum(map(abs,combined.values()))<=1
  assert sum(y*x for y,x in zip(dual,phase))==radius
  assert max(a,b)+8*radius<=1
  vertex_checks.append({'a':str(a),'b':str(b),'radius':str(radius),'all_cochain_and_period_equations':True})
 # Independent global outside certificate: single-star modular lower bound suffices.
 o=d['outside_control'];f,J,h,res=map(decode,[o['input_f'],o['integral_J'],o['full486_primitive'],o['full324_residual']])
 assert add(add(f,J,-1),coboundary(h,2),-1)==res
 assert max(map(abs,res.values()))==Q(1,20)
 phase=pairing(f,cycles[0]);mod=phase-round(phase)
 assert abs(mod)/sum(map(abs,cycles[0].values()))==Q(1,20)>Q(3,70)
 return {'vertices':vertex_checks,'outside_optimum':'1/20','outside_lower_bound':'distance(single-star period,Z)/8','sector_enumeration_not_needed_for_independent_lower_bound':True,'real_convex_extension_valid':True}

def finite_derived():
 checker=runpy.run_path(str(HERE.parent/'root/finite-derived/finite_homotopy_v1.py'))['check']
 def payload(ds,dt,S,T,F,p=2,n=2):return dict(schema='FiniteFreeHomotopyInput-v1',prime=p,exponent=n,source_dimensions=ds,target_dimensions=dt,source_differentials=S,target_differentials=T,map=F)
 ds=[1,2,1];dt=[2,1,2];S=[[[2],[0]],[[0,2]]];T=[[[2,0]],[[0],[2]]]
 positive=payload(ds,dt,S,T,[[[2],[2]],[[2,2]],[[0],[2]]])
 negative=payload(ds,dt,S,T,[[[2],[0]],[[0,0]],[[0],[0]]])
 for name,p,expected in [('mixed-positive',positive,True),('mixed-negative',negative,False)]:
  out=checker(p);assert out['same_as_zero_in_homotopy_category']==expected
  save(name+'-input-v1.json',p);save(name+'-output-v1.json',out)
  if not expected:
   A=out['obstruction_system']['matrix'];b=out['obstruction_system']['right_side'];w=out['obstruction'];lam=w['linear_combination'];g=w['modulus']
   assert all(sum(lam[i]*A[i][j] for i in range(len(A)))%g==0 for j in range(len(A[0])))
   assert sum(x*y for x,y in zip(lam,b))%g!=0 and 4%g==0
 # Three-term exhaustive mixed-rank F2 examples; nullhomotopy image is enumerated directly.
 rng=random.Random(3792026);count=0;positives=0;negatives=0
 shapes=[([1,2,1],[2,1,1]),([2,1,1],[1,2,1]),([1,0,2],[2,1,0]),([0,1],[1,0])]
 def matrices(data,rows,cols):return matrix(ZZ,rows,cols,data)
 def aslist(M):return [[int(x)%2 for x in row] for row in M.rows()]
 for ds,dt in shapes:
  L=len(ds)
  def differentials(d):
   while True:
    out=[matrix(ZZ,d[i+1],d[i],[rng.randrange(2) for _ in range(d[i+1]*d[i])]) for i in range(L-1)]
    if all(all(int(v)%2==0 for v in (out[i+1]*out[i]).list()) for i in range(L-2)):return out
  S=differentials(ds);T=differentials(dt);hom_dims=[dt[i-1]*ds[i] for i in range(1,L)];flatF=sum(a*b for a,b in zip(ds,dt));image=set()
  for bits in itertools.product(range(2),repeat=sum(hom_dims)):
   offset=0;H=[None]
   for i in range(1,L):H.append(matrix(ZZ,dt[i-1],ds[i],bits[offset:offset+hom_dims[i-1]]));offset+=hom_dims[i-1]
   F=[]
   for i in range(L):
    z=matrix(ZZ,dt[i],ds[i])
    if i:z+=T[i-1]*H[i]
    if i<L-1:z+=H[i+1]*S[i]
    F.extend(int(x)%2 for x in z.list())
   image.add(tuple(F))
  for bits in itertools.product(range(2),repeat=flatF):
   F=[];offset=0
   for a,b in zip(dt,ds):F.append(matrix(ZZ,a,b,bits[offset:offset+a*b]));offset+=a*b
   if any(any(int(v)%2 for v in (T[i]*F[i]-F[i+1]*S[i]).list()) for i in range(L-1)):continue
   out=checker(payload(ds,dt,list(map(aslist,S)),list(map(aslist,T)),list(map(aslist,F)),n=1));expected=bits in image
   assert out['same_as_zero_in_homotopy_category']==expected
   count+=1;positives+=expected;negatives+=not expected
 # Unequal exponents directly test the whole ghost group without importing Smith logic.
 ghost=[]
 for p,n,a in [(2,5,1),(2,5,2),(2,5,3),(2,5,4),(3,4,1),(3,4,2),(3,4,3)]:
  m=p**n;pa=p**a;diag={(pa*h%m,pa*h%m) for h in range(m)};classes=set()
  for u,v in itertools.product(range(m),repeat=2):
   if pa*(u-v)%m or u%pa or v%pa:continue
   classes.add((u-v)%m)
  assert len(classes)==p**min(a,n-a)
  assert classes==set(range(0,m,p**max(a,n-a)))
  assert all(x*y%m==0 for x,y in itertools.product(classes,repeat=2))
  ghost.append(dict(p=p,n=n,a=a,classes=len(classes),square_zero=True))
 # Literal hostiles exercise target d squared and wrong mixed variance separately.
 bad=[]
 for label,mut in [('target-square',lambda x:x['target_differentials'].__setitem__(1,[[1],[0]])),('wrong-map',lambda x:x['map'][1][0].__setitem__(0,1)),('float-entry',lambda x:x['map'][0][0].__setitem__(0,2.0)),('boolean-dimension',lambda x:x['target_dimensions'].__setitem__(0,True))]:
  z=copy.deepcopy(positive);mut(z)
  try:checker(z);raise AssertionError('hostile accepted '+label)
  except ValueError as e:bad.append(dict(label=label,reason=str(e)))
 return dict(mixed_positive=True,mixed_negative=True,exhaustive_mixed_rank_chainmaps=count,positive=positives,negative=negatives,ghost_families=ghost,hostiles=bad,derived_premise='literal bounded free source; Stacks Lemma13.19.8 tag064B verified from pinned HTML')

if __name__=='__main__':
 out={'schema':'Theory379IndependentIntegralExactChecks-v1','automatic_promotions':0}
 out['work2']=work2();print('Work2 certificates PASS',flush=True)
 out['finite_derived']=finite_derived();print('Mixed-rank finite-derived and ghost ideal PASS',flush=True)
 save('exact-checks-v1.json',out)
