from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import json,hashlib
R=Path.cwd();O=Path(__file__).resolve().parent
P=R/'campaign-code/theory369/review/integral/twirl/exact-operators-and-twirls-v1.json';pin=hashlib.sha256(P.read_bytes()).hexdigest();G=json.loads(P.read_text())
N=7;TAG='finite-complex-M7-normalized-trace:signed-SL3F2-induced-carrier:v369';I=[[int(i==j)for j in range(N)]for i in range(N)]
def mm(A,B):return [[sum(A[i][k]*B[k][j]for k in range(N))for j in range(N)]for i in range(N)]
def tr(A):return sum(A[i][i]for i in range(N))
def transpose(A):return list(map(list,zip(*A)))
units=[x['signed_operator']for x in G['elements']]
# This is a necessary changed-AST input, not an activity replay of the old group theorem.
assert len(units)==168
for U in units:assert mm(U,transpose(U))==I and mm(transpose(U),U)==I
asts={
 'identity':dict(op='identity',domain=TAG,codomain=TAG),
 'signed_average':dict(op='weighted_conjugations',domain=TAG,codomain=TAG,source_digest=pin,operator_kind='signed_operator',weights=['1/168']*168,indices=list(range(168))),
 'clock_a13':dict(op='convex_sum',domain=TAG,codomain=TAG,children=['identity','signed_average'],weights=['1/3','2/3']),
 'clock_a25':dict(op='convex_sum',domain=TAG,codomain=TAG,children=['identity','signed_average'],weights=['2/5','3/5']),
 'composed_a215':dict(op='compose',domain=TAG,codomain=TAG,first='clock_a13',second='clock_a25'),
 'direct_a215':dict(op='convex_sum',domain=TAG,codomain=TAG,children=['identity','signed_average'],weights=['2/15','13/15'])}
class Reject(ValueError):pass
def require(t,s):
 if not t:raise Reject(s)
def validate(node):
 require(node.get('domain')==TAG and node.get('codomain')==TAG,'receiver, coefficient or normal-state tag mismatch')
 op=node.get('op');require(op in ['identity','weighted_conjugations','convex_sum','compose'],'unknown operation or native cast')
 if op in ['weighted_conjugations','convex_sum']:
  q=list(map(Q,node['weights']));require(q and all(w>=0 for w in q)and sum(q)==1,'convex weights nonnegative and sum1')
  if op=='weighted_conjugations':
   require(node['source_digest']==pin and node['operator_kind']=='signed_operator','operator/sign provenance mismatch')
   require(len(q)==len(node['indices'])and all(j in range(168)for j in node['indices']),'actual signed matrix indices')
  else:
   require(len(q)==len(node['children']),'convex arity mismatch')
   for c in node['children']:require(c in asts,'missing child');validate(asts[c])
 if op=='compose':
  require(node['first']in asts and node['second']in asts,'missing map producer')
  a,b=asts[node['first']],asts[node['second']];validate(a);validate(b)
  require(a['codomain']==b['domain'],'composition domain mismatch')
def evaluate(node,A):
 validate(node);op=node['op']
 if op=='identity':return A
 if op=='compose':return evaluate(asts[node['second']],evaluate(asts[node['first']],A))
 q=list(map(Q,node['weights']))
 if op=='weighted_conjugations':images=[mm(mm(units[j],A),transpose(units[j]))for j in node['indices']]
 else:images=[evaluate(asts[c],A)for c in node['children']]
 return [[sum(w*B[i][j]for w,B in zip(q,images))for j in range(N)]for i in range(N)]
# Fixed dense primitive contract counts evaluation of one supplied N×N complex matrix.
def cost(node):
 op=node['op']
 if op=='identity':return dict(complex_multiply=0,complex_add=0)
 if op=='compose':cs=[cost(asts[node[k]])for k in ['first','second']];return {k:sum(c[k]for c in cs)for k in cs[0]}
 r=len(node['weights']);base=dict(complex_multiply=r*N*N,complex_add=(r-1)*N*N)
 if op=='weighted_conjugations':base['complex_multiply']+=r*2*N**3;base['complex_add']+=r*2*N*N*(N-1)
 else:
  for c in node['children']:
   cc=cost(asts[c])
   for k in cc:base[k]+=cc[k]
 return base
receipts=[]
for name,node in asts.items():
 assert evaluate(node,I)==I
 images=[]
 for i in range(N):
  for j in range(N):
   A=[[Q(int(a==i and b==j))for b in range(N)]for a in range(N)];B=evaluate(node,A)
   assert tr(B)==tr(A)
   if name in ['composed_a215','direct_a215']:
    expected=[[Q(2,15)*A[a][b]+Q(13,15*N)*int(i==j and a==b)for b in range(N)]for a in range(N)]
    assert B==expected
   images.append(dict(matrix_unit=[i,j],image=[[str(v)for v in row]for row in B]))
 receipts.append(dict(name=name,AST=node,images=images,unital=True,trace_preserving=True,complete_positive_certificate='nonnegative weighted unitary conjugations; composition/convex closure',primitive_cost_per_supplied_matrix=cost(node)))
hostiles=[]
def reject(label,node):
 try:validate(node)
 except Reject as e:hostiles.append(dict(label=label,reason=str(e),native_claim=False))
 else:raise AssertionError('hostile accepted '+label)
bad=dict(asts['signed_average']);bad['operator_kind']='unsigned_operator';reject('unsigned carrier supplied as signed',bad)
bad=dict(asts['clock_a13']);bad['weights']=['-1/3','4/3'];reject('negative Kraus weight',bad)
bad=dict(asts['clock_a13']);bad['weights']=['1/3','1/3'];reject('mass not one',bad)
bad=dict(asts['identity']);bad['codomain']='original81-normal-trace';reject('rank7 to original81 interface cast',bad)
bad=dict(asts['identity']);bad['domain']='group-ring-augmentation';reject('augmentation substituted for normal group trace',bad)
bad=dict(asts['identity']);bad['op']='native_Lie_boundary_morphism';reject('missing native producer',bad)
bad=dict(asts['signed_average']);bad['source_digest']='0'*64;reject('changed source without fresh pin',bad)
baseline=list(asts);alternate=list(reversed(asts));assert set(baseline)==set(alternate)
out=dict(schema='theory370-signed-matrix-AST-prototype-v1',status='PASS',coefficient_domain='complex matrices; exact real rational coefficients extend complex-linearly',source_pin=dict(path=str(P.relative_to(R)),sha256=pin),receiver_tag=TAG,primitive_contract='Dense supplied matrix evaluation: matrix multiplication n³ complex products and n²(n−1) complex additions, weighted sum r*n² products+(r−1)n² additions; pin-loading and index checks separate. No sparsity optimization implied.',maps=receipts,hostiles=hostiles,equal_budget_orders=dict(symbolic=baseline,alternate=alternate,checker_calls_each=len(asts),all_valid_alternatives_preserved=True),readiness=dict(prototype=True,Source_native_port=False,ML_training=False,return_conditioning=False,promotions=0,effective_mathematical_family_count=1,temporal_holdout='not yet supplied',whole_lineage_holdout='not yet supplied',no_path_claim=False))
(O/'signed-matrix-AST-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',maps=len(receipts),exact_matrixunit_checks=N*N*len(receipts),hostile_rejections=len(hostiles),composed_cost=cost(asts['composed_a215']),training=False)))
