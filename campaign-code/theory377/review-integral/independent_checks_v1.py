"""Fresh review: independent lattice/incidence controls, only advisory writes."""
from pathlib import Path
from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter
from math import gcd
import json,gzip,hashlib,sys,random
sys.dont_write_bytecode=True
from sage.all import ZZ, QQ, matrix, identity_matrix
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
from integral_degree_two import analyze

def read(name):
 p=ROOT/name
 return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(name):
 p=ROOT/name;b=p.read_bytes()
 return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def verify_pin(x):
 p=ROOT/x['path'];b=p.read_bytes()
 assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'],x['path']
 return x
base='campaign-code/theory377/'
history=base+'integral-history/'
root=base+'root/'
seal=read(history+'seal-v1.json')
for p in seal['files']:verify_pin(p)
for group in [read(history+'candidate-records-v1.json'),read(root+'candidate-records-v1.json')]:
 for rec in group['records']:
  for p in rec['evidence']:verify_pin(p)

# Lattice oracle uses an actual HNF basis of NZ^4+<h>; no gcd-minors or
# pairwise criterion is used to calculate subgroup size or feasibility.
pairs=list(combinations(range(4),2))
def lattice_oracle(n,periods,generators):
 A=matrix(ZZ,4)
 for (i,j),v in zip(pairs,periods):A[i,j]=v;A[j,i]=-v
 lattice=matrix(ZZ,[[n*int(i==j) for j in range(4)] for i in range(4)]+generators)
 B=lattice.row_module().basis_matrix()
 Q=B*A*B.transpose()/QQ(n*n)
 return n**4//abs(int(B.det())),all(x.denominator()==1 for x in Q.list())
oracle=read(root+'integral-degree-two-controls-v1.json.gz')
cellular_comparisons=0
for fam in oracle['families']:
 n=fam['N']
 for row in fam['results']:
  # Find generators independently by adding the least missing group element.
  H={tuple(x) for x in row['subgroup']};span={(0,0,0,0)};gens=[]
  while span!=H:
   g=min(H-span);gens.append(list(g))
   span={tuple((a[i]+k*g[i])%n for i in range(4)) for a in span for k in range(n)}
  for periods,expected in zip(fam['profiles'],row['feasible']):
   r=analyze(dict(schema='MarkedIntegralDegreeTwoInput-v1',N=n,periods=periods,subgroup_generators=gens))
   order,ok=lattice_oracle(n,periods,gens)
   assert order==len(H)==r['subgroup']['order']
   assert ok==expected==r['subgroup']['integral_descent_feasible']
   cellular_comparisons+=1
assert cellular_comparisons==4464
rng=random.Random(377111)
composite=0
for n in [1,4,6,8,9,10,12,15,16,18,25,27,30,36]:
 for case in range(20):
  periods=[rng.randrange(-200,201) for _ in range(6)]
  if case%3==0:periods=[n*x for x in periods]
  if case%5==0:periods=[n*n*x for x in periods]
  gens=[[rng.randrange(-3*n,3*n+1) for _ in range(4)] for _ in range(case%7)]
  r=analyze(dict(schema='MarkedIntegralDegreeTwoInput-v1',N=n,periods=periods,subgroup_generators=gens))
  order,ok=lattice_oracle(n,periods,gens)
  assert (order,ok)==(r['subgroup']['order'],r['subgroup']['integral_descent_feasible'])
  composite+=1
guard_base=dict(schema='MarkedIntegralDegreeTwoInput-v1',N=3,periods=[3,0,0,0,0,9])
bad=[None,[],{},dict(guard_base,N=True),dict(guard_base,N=0),dict(guard_base,N=-3),dict(guard_base,N=3.0),dict(guard_base,N=2**256),dict(guard_base,periods=[0]*5),dict(guard_base,periods=[True]*6),dict(guard_base,periods=[F(1)]*6),dict(guard_base,periods=[2**256]*6),dict(guard_base,subgroup_generators=[[0]*3]),dict(guard_base,subgroup_generators=[[0]*4]*17),dict(guard_base,subgroup_generators=[[False,0,0,0]]),dict(guard_base,unexpected=1)]
for value in bad:
 try:analyze(value)
 except ValueError:pass
 else:raise AssertionError(value)
assert analyze(dict(guard_base,N=2**255,periods=[-(2**255)]*6))['automatic_promotions']==0

# Build cubical incidences directly, preserving vertex-major original addresses.
V=list(product(range(3),repeat=4))
cells={k:[(v,I) for v in V for I in combinations(range(4),k)] for k in range(5)}
indices={k:{c:i for i,c in enumerate(cs)} for k,cs in cells.items()}
def shift(v,i,n=1,mod=False):
 w=list(v);w[i]+=n
 return tuple(x%3 for x in w) if mod else tuple(w)
def boundary(cell,mod=False):
 v,I=cell;out=Counter()
 for a,i in enumerate(I):
  J=I[:a]+I[a+1:];out[shift(v,i,mod=mod),J]+=(-1)**a;out[v,J]-=(-1)**a
 return {k:v for k,v in out.items() if v}
def chain_boundary(chain,mod=False):
 out=Counter()
 for c,v in chain.items():
  for face,s in boundary(c,mod).items():out[face]+=v*s
 return {k:v for k,v in out.items() if v}
def delta(k,h):
 return [sum(s*h[indices[k][face]] for face,s in boundary(c,True).items()) for c in cells[k+1]]
def dense(row,key,n):
 result=[F(0)]*n
 for i,q in row[key]:result[i]=F(q)
 return result
def period2(a,I):
 return sum(a[indices[2][v,I]] for v in V if all(v[i]==0 for i in range(4) if i not in I))

# Verify supplied exact stabilizer witnesses from raw cochain coefficients.
stabilizer_cases=read(root+'exact-stabilizer-controls-v1.json.gz')['cases']
for row in stabilizer_cases:
 n=row['N'];vertices=list(product(range(n),repeat=4))
 atom={(tuple(r['pair']),tuple(r['vertex'])):r['value'] for r in row['nonzero_cells']}
 def val(I,v):return atom.get((I,v),0)
 def plus(v,i):return tuple((x+int(k==i))%n for k,x in enumerate(v))
 for v in vertices:
  for J in combinations(range(4),3):assert sum((-1)**a*(val(J[:a]+J[a+1:],plus(v,i))-val(J[:a]+J[a+1:],v)) for a,i in enumerate(J))==0
 periods=[sum(val(I,v) for v in vertices if all(v[i]==0 for i in range(4) if i not in I)) for I in pairs]
 assert periods==row['periods']
 stab=[g for g in vertices if all(val(I,tuple((x+y)%n for x,y in zip(v,g)))==val(I,v) for I in pairs for v in vertices)]
 assert set(stab)=={tuple(g) for g in row['subgroup']}

# Work2 primal equations and every recorded lower-bound cycle reconstructed.
changed=read(history+'work2-changed-receipt-v1.json.gz')['rows']
phase=read(history+'work2-phase-receipt-v1.json.gz')['rows']
workrows=changed+phase;equations=cuts=0
period_cycles=[boundary(c,True) for c in cells[4]]+[{c:1 for c in cells[3] if c[1]==I and all(c[0][j]==0 for j in range(4) if j not in I)} for I in combinations(range(4),3)]
sector_certificates=0
for row in workrows:
 f=dense(row,'input_f',324);j=dense(row,'integral_J',324);h=dense(row,'full486_primitive',486);r=dense(row,'full324_residual',324)
 assert all(x.denominator==1 for x in j)
 dh=delta(2,h);assert all(f[k]-j[k]-dh[k]==r[k] for k in range(324))
 assert max(map(abs,r))==F(row['feasible_radius']);equations+=324
 for cut in row['cut_families']:
  c={cells[3][i]:F(v) for i,v in cut['closed_native_cycle']}
  assert not chain_boundary(c,True)
  assert sum(abs(v) for v in c.values())==F(cut['weighted_cycle_norm'])
  assert sum(f[indices[3][c0]]*v for c0,v in c.items())==F(cut['phase']);cuts+=1
 assert [sum(f[indices[3][c]]*v for c,v in cyc.items()) for cyc in period_cycles]==list(map(F,row['periods']))
 for sector in row['solved_sectors']:
  p=dense(sector,'primal',324);rhs=[F(a)-b for a,b in zip(row['periods'],sector['integer_periods'])]
  assert [sum(p[indices[3][c]]*v for c,v in cyc.items()) for cyc in period_cycles]==rhs
  coeff=list(map(F,sector['dual']));cyc=Counter()
  for y,cycle in zip(coeff,period_cycles):
   for c,v in cycle.items():cyc[c]+=y*v
  cyc={c:v for c,v in cyc.items() if v}
  assert cyc=={cells[3][i]:F(v) for i,v in sector['dual_cycle']}
  assert not chain_boundary(cyc,True) and sum(map(abs,cyc.values()))<=1
  assert sum(a*b for a,b in zip(rhs,coeff))==max(map(abs,p))==F(sector['radius'])
  sector_certificates+=1
endpoints=[changed[0],phase[1],phase[2]]
assert endpoints[0]['integral_J']==endpoints[1]['integral_J']==endpoints[2]['integral_J']
assert [F(x['feasible_radius']) for x in endpoints]==[F(1,54),F(1,54),F(1,48)]
# Cochain variation is affine at all five frozen parameter values.
f0=dense(changed[0],'input_f',324);f1=dense(phase[2],'input_f',324)
slope=[6*(b-a) for a,b in zip(f0,f1)]
for row,t in [(changed[1],F(1,7))]+[(x,F(x['t'])) for x in phase]:
 assert dense(row,'input_f',324)==[a+t*b for a,b in zip(f0,slope)]
# Independently use compact coordinate 012 and omitted-axis boundary7.
compact={c:1 for c in cells[3] if c[1]==(0,1,2) and c[0][3]==0}
puncture=boundary(cells[4][7],True)
assert len(compact)==27 and len(puncture)==8
compact0=sum(f0[indices[3][c]]*v for c,v in compact.items())
puncture0=sum(f0[indices[3][c]]*v for c,v in puncture.items())
assert compact0.denominator==2 and puncture0.denominator==1
assert sum(slope[indices[3][c]]*v for c,v in compact.items())==0
assert sum(slope[indices[3][c]]*v for c,v in puncture.items())==1

# Fresh universal-cover path implementation for signed rank-one maps.
def path_vertex(v,z):return tuple(z*x for x in v)
def Fmap(cell,v,w):
 a,I=cell;z=sum(x*y for x,y in zip(a,w));out=Counter()
 if not I:return { (path_vertex(v,z),()):1 }
 if len(I)>1:return {}
 end=z+w[I[0]]
 for u in range(min(z,end),max(z,end)):
  pos=path_vertex(v,u)
  for axis,count in enumerate(v):
   for _ in range(abs(count)):
    if count>0:edge=(pos,(axis,));pos=shift(pos,axis)
    else:pos=shift(pos,axis,-1);edge=(pos,(axis,))
    out[edge]+=(1 if count>0 else -1)*(1 if end>z else -1)
 return {c:s for c,s in out.items() if s}
def apply(chain,fn):
 out=Counter()
 for c,s in chain.items():
  for d,t in fn(c).items():out[d]+=s*t
 return {c:s for c,s in out.items() if s}
native_checks=0
for v,w in [((1,1,1,1),(1,0,0,0)),((-2,1,0,3),(2,-1,1,-2)),((0,0,0,0),(1,-1,2,0))]:
 for k in range(1,5):
  for c in cells[k]:
   assert chain_boundary(Fmap(c,v,w))==apply(boundary(c),lambda x:Fmap(x,v,w));native_checks+=1
archived_columns=0
for degree in read(history+'native-rank-one-addressed-matrices-v1.json'):
 for col in degree['columns']:
  source=col['source'];cell=(tuple(source['vertex']),tuple(source['axes']))
  expected=Fmap(cell,(1,1,1,1),(1,0,0,0))
  actual={(tuple(r['vertex']),tuple(r['axes'])):r['coefficient'] for r in col['lifted_target']}
  assert actual==expected;archived_columns+=1
bubble=read(history+'bubble-higher-receipt-v1.json')
z={(tuple(r['vertex']),tuple(r['axes'])):r['coefficient'] for r in bubble['bubble_chain']}
assert len(z)==16 and not chain_boundary(z)
augmentation=Counter()
for (v,I),s in z.items():augmentation[tuple(x%3 for x in v),I]+=s
assert all(x==0 for x in augmentation.values())
expected=Counter(boundary(((3,0,0,0),(0,1,2,3))))
for c,s in boundary(((0,0,0,0),(0,1,2,3))).items():expected[c]-=s
assert z==dict(expected)
neg={(tuple(r['vertex']),tuple(r['axes'])):r['coefficient'] for r in bubble['source_four_boundary_image']}
assert neg=={c:-s for c,s in z.items()}

# UT6: check tree, literal paths and group multiplication independently.
u=read(history+'native-UT6-receipt-v1.json');Id=identity_matrix(ZZ,6)
U=[]
for i in range(5):m=matrix(Id);m[i,i+1]=1;U.append(m)
seen={(0,0,0,0)}
while True:
 old=len(seen)
 for e in u['tree_edges']:
  v,I=cells[1][e];w=shift(v,I[0],mod=True)
  if v in seen or w in seen:seen.update([v,w])
 if len(seen)==old:break
assert len(seen)==81 and len(u['tree_edges'])==80
for j,loop in enumerate(u['based_loops']):
 pos=(0,0,0,0);counts=Counter()
 for e,s in loop:
  v,I=cells[1][e];w=shift(v,I[0],mod=True)
  assert pos==(v if s==1 else w);pos=w if s==1 else v
  if e not in u['tree_edges']:counts[e]+=s
 assert pos==(0,0,0,0) and dict(counts)=={u['chosen_non_tree_edges'][j]:1}
m=matrix(Id)
for j,s in u['generator_word']:m=m*U[j]**s
assert m==matrix(ZZ,u['output']) and m[0,5]==1 and len(u['generator_word'])==46
assert U[0]*U[1]*U[0]**(-1)*U[1]**(-1)==matrix(ZZ,u['torus_relator_image'])

# Coverage is exact-address conservation, not 260 independent discoveries.
parents=read(history+'all30-parent-passes-v1.json.gz')['rows']
facets=read(history+'all260-facet-passes-v1.json.gz')['rows']
bindings=read(history+'all753-binding-passes-v1.json.gz')['rows']
completed=read(history+'all19-completed-input-uses-v1.json')['rows']
actions=read(history+'all22-source-action-probes-v1.json.gz')
assert (len(parents),len(facets),len(bindings),len(completed),len(actions))==(30,260,753,19,22)
assert len({r['facet_id'] for r in facets})==260
assert {r['binding_index'] for r in bindings}==set(range(753))
assert all(r['actual_probe_execution_claimed'] and r['evidence'] and r['exact_receiver_calculation'] for r in facets)
assert all(not r['full_parent_closed'] for r in bindings+parents)
span_count=0;source_files={}
for action in actions:
 assert action['receiver_local_argument'] and action['actual_witness'] and not action['original_action_closed']
 for anchor in action['actual_primary_anchors']:
  p=ROOT/anchor['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==anchor['sha256']
  lines=b.decode().splitlines();assert 0<anchor['start_line']<=anchor['end_line']<=len(lines)
  source_files[anchor['path']]=anchor['sha256'];span_count+=1
for row in bindings:
 for key in ['full_binding_context','all_guard_aliases_including_literal_nulls','new_substantive_facet_pass']:verify_pin(row[key])
env=read(base+'trajectory/evaluation-v1.json')
assert env['model_calls']==0 and env['raw_actions']==10 and env['independent_family_ESS']==1
for run in env['runs']:
 c=Counter(e['checker_result']['terminal'] for e in run['events'])
 assert c=={'validated-scoped-computation':3,'useful-partial':2,'invalid':4,'separator':1}
 assert len(run['events'])==10 and run['arithmetic_calls']==7 and all(e['authority_mutations']==0 for e in run['events'])

result=dict(schema='Theory377IndependentIntegralReviewChecks-v1',status='PASS',automatic_promotions=0,independent_cellular_receipt_plus_HNF_service_comparisons=cellular_comparisons,new_composite_HNF_lattice_cases=composite,malformed_input_rejections=len(bad),accepted_256bit_boundary=True,raw_exact_stabilizer_witnesses=len(stabilizer_cases),work2_full_primal_equations=equations,work2_independent_closed_cut_checks=cuts,work2_full85_period_checks=5,work2_exact_sector_primal_dual_certificates=sector_certificates,work2_continuum_lower_bounds='27-cell compact half-period and eight-face puncture7 with slope1',native_signed_chain_columns=native_checks,native_archived_lifted_columns=archived_columns,bubble_nonzero_lifted_terms=16,bubble_augmented_zero=True,UT6_word_length=46,coverage=dict(parents=30,bindings=753,facets=260,completed_inputs=19,source_actions=22,primary_spans=span_count,distinct_exact_argument_families=len({x['exact_receiver_calculation'] for x in facets}),source_files=source_files),trajectory='Two10-action orders;7 arithmetic calls each; no model; one family',input_seal=pin(history+'seal-v1.json'),service=pin('apoly/integral_degree_two.py'))
(OUT/'independent-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='coverage'},indent=2))
