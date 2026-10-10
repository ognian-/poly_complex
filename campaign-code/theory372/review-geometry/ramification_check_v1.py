"""Independent power-basis polynomial and terminal obstruction reconstruction."""
import ast,itertools,json,gzip,pathlib,hashlib
from sage.all import QQ, ZZ, GF, matrix, PolynomialRing
P=pathlib.Path('campaign-code/theory372/geometry'); R=P.parent/'review-geometry'
tree=json.loads(gzip.decompress((P/'continued-general-Eisenstein-trees-v1.json.gz').read_bytes()))
source=pathlib.Path(tree['literal_cubic']['path']); raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest()==tree['literal_cubic']['sha256']
literal=json.loads(raw)['integral_cubic'].replace('^','**')
# Parse using a separate monomial algebra, not the constructor's old helper.
def mul(a,b):
 out={}
 for x,u in a.items():
  for y,v in b.items():
   z=tuple(p+q for p,q in zip(x,y));out[z]=out.get(z,0)+u*v
 return {k:v for k,v in out.items() if v}
zero=(0,)*6
def parse(n):
 if isinstance(n,ast.Constant): return {zero:int(n.value)}
 if isinstance(n,ast.Name):
  k=int(n.id[1:]);e=list(zero);e[k]=1;return {tuple(e):1}
 if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub): return {k:-v for k,v in parse(n.operand).items()}
 if isinstance(n,ast.BinOp):
  a=parse(n.left)
  if isinstance(n.op,ast.Pow):
   d={zero:1}
   for _ in range(int(n.right.value)): d=mul(d,a)
   return d
  b=parse(n.right)
  if isinstance(n.op,ast.Mult): return mul(a,b)
  if isinstance(n.op,(ast.Add,ast.Sub)):
   s=-1 if isinstance(n.op,ast.Sub) else 1;d=a.copy()
   for k,v in b.items(): d[k]=d.get(k,0)+s*v
   return {k:v for k,v in d.items() if v}
 raise ValueError(ast.dump(n))
F=parse(ast.parse(literal,mode='eval').body); assert all(sum(k)==3 for k in F)
seeds=json.loads(pathlib.Path(tree['necessary_seed_source']['path']).read_text())['all_full_chart_lifts']
monos=sorted(set(tuple(sorted(t)) for t in itertools.product(range(3),repeat=3)))
systems={}; ideal_checks=0; rank_checks=0; reconstructed_parents=0; survivor_checks=0
def system(p,e,u,v):
 key=(p,e,u,v)
 if key not in systems:
  U=PolynomialRing(QQ,'pi'); pi=U.gen(); K=U.quotient(pi**e-p*(u+v*pi),'pi'); z=K.gen()
  A=PolynomialRing(K,['a','b','c']); T=matrix(ZZ,e,e)
  for i in range(e-1): T[i+1,i]=1
  T[0,e-1]=p*u
  if v:T[1,e-1]=p*v
  systems[key]=(K,z,A,T)
 return systems[key]
def evaluate(S,p,e,u,v,N):
 global ideal_checks
 K,z,A,T=system(p,e,u,v); abc=A.gens()
 coords=[sum((sum((K(c)*z**k for k,c in enumerate(S[i][j])),K(0))*abc[i] for i in range(3)),A(0)) for j in range(6)]
 value=sum((K(c)*__import__('functools').reduce(lambda a,b:a*b,[coords[j]**k for j,k in enumerate(ex)],A(1)) for ex,c in F.items()),A(0))
 inv=(T**N).inverse(); residual=[]
 for m in monos:
  exp=[m.count(i) for i in range(3)];coef=value.monomial_coefficient(A.monomial(*exp)); vec=coef.lift().list()+[0]*e; q=inv*matrix(QQ,e,1,vec[:e]);ideal_checks+=1
  integral=all(x.denominator()%p for x in q.list())
  residual.append((integral,q))
 return residual
reports=[]
for row in tree['probe_rows']:
 p,e,u,v=[row[k] for k in ['p','e','u','v']]; last=row['levels'][-1]; N=last['exponent']; seed=seeds[int(row['seed_id'][4:])]; J=matrix(GF(p),seed['firstorder_jacobian'])
 for failure in last['all_obstruction_witnesses']:
  b=matrix(GF(p),10,1,[-x for x in failure['obstruction_digit']]); assert J.augment(b).rank()>J.rank();rank_checks+=1
 # Preselected beginning, middle and end terminal witnesses, not cherry-picked after arithmetic.
 failures=last['all_obstruction_witnesses']; inds=sorted({0,len(failures)//2,len(failures)-1}) if failures else []
 for ii in inds:
  fail=failures[ii]; coeff=evaluate(fail['parent_series'],p,e,u,v,N-1); digits=[]
  for integral,q in coeff:
   assert integral
   digits.append(int(q[0,0].numerator())*pow(int(q[0,0].denominator()),-1,p)%p)
  assert digits==[x%p for x in fail['obstruction_digit']];reconstructed_parents+=1
 for child in last['all_compatible_series']:
  assert all(ok for ok,q in evaluate(child,p,e,u,v,N));survivor_checks+=1
 # Every recorded level has the exact affine kernel branching multiplicity.
 for lev in row['levels']:
  assert lev['compatible_states']==(lev['input_states']-lev['killed_states'])*p**(9-J.rank())
  assert len(lev['all_compatible_series'])==lev['compatible_states'] and len(lev['all_obstruction_witnesses'])==lev['killed_states']
 assert row['all_branches_dead']==(not last['all_compatible_series']) and not row['budget_stopped']
 reports.append(dict(seed=row['seed_id'],p=p,e=e,u=u,v=v,final_exponent=N,terminal_states=last['compatible_states'],terminal_obstructions=last['killed_states'],independently_recomputed_terminal_parent_indices=inds))
 print(row['seed_id'],p,e,u,v,N,'PASS',flush=True)
out=dict(schema='Theory372FreshGeometryRamificationReconstruction-v1',status='PASS-BOUNDED',rows=reports,terminal_obstruction_rank_checks=rank_checks,independent_terminal_parent_polynomial_reconstructions=reconstructed_parents,all_terminal_survivor_polynomial_checks=survivor_checks,power_basis_coefficient_ideal_checks=ideal_checks,
 limit='All recorded final obstruction systems and terminal survivors checked; selected actual polynomial dead parents reconstructed. Intermediate polynomial branches not replayed wholesale. New exact constructor receipt retains the full trees.',all_ramified_extensions_excluded=False,actual_characteristic_zero_plane=False,automatic_promotions=0)
(R/'ramification-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
