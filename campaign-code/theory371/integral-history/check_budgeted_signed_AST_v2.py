"""Standalone typed finiteM7 parser with pre-execution primitive budget guards."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,copy
R=Path.cwd();O=Path(__file__).resolve().parent
src=R/'campaign-code/theory369/review/integral/twirl/exact-operators-and-twirls-v1.json';raw=src.read_bytes();digest=hashlib.sha256(raw).hexdigest();G=json.loads(raw)
U=[a['signed_operator']for a in G['elements']];N=7;TAG='finite-complex-M7-normalized-trace:signed-SL3F2-induced-carrier:v369'
class Reject(ValueError):pass
def req(ok,msg):
 if not ok:raise Reject(msg)
def parse(packet):
 req(type(packet)is dict and set(packet)=={'schema','source_digest','nodes','root','budget'},'packet fields')
 req(packet['schema']=='Theory371BudgetedM7AST-v1','schema')
 req(packet['source_digest']==digest,'changed operator source pin')
 B=packet['budget'];req(type(B)is dict and set(B)=={'complex_multiply','complex_add'}and all(type(v)is int and 0<=v<=10**7for v in B.values()),'literal primitive resource bounds')
 nodes=packet['nodes'];req(type(nodes)is dict and 0<len(nodes)<=64and all(type(k)is str and k and len(k)<=64for k in nodes),'bounded literal node table')
 req(type(packet['root'])is str and packet['root']in nodes,'root producer')
 state={};costs={};parsed={};depth={}
 def visit(name):
  req(type(name)is str and name in nodes,'missing child producer');req(state.get(name)!=1,'cyclic operation graph')
  if state.get(name)==2:return
  state[name]=1;node=nodes[name];req(type(node)is dict,'node record')
  op=node.get('op');req(op in ['identity','signed_conjugations','convex_sum','compose'],'unknown operation')
  fields={'op','domain','codomain'}|({'indices','weights','source_digest','operator_kind'}if op=='signed_conjugations'else {'children','weights'}if op=='convex_sum'else {'first','second'}if op=='compose'else set())
  req(set(node)==fields,'unknown or missing node fields');req(node['domain']==TAG and node['codomain']==TAG,'exact finite receiver/state binding')
  if op in ['signed_conjugations','convex_sum']:
   ws=node['weights'];req(type(ws)is list and 0<len(ws)<=168and all(type(w)is str for w in ws),'bounded canonical rational weights')
   try:ws=[Q(w)for w in ws]
   except(ValueError,ZeroDivisionError):raise Reject('rational weight encoding')
   req(all(str(w)==s for w,s in zip(ws,node['weights'])),'canonical rational weight spelling')
   req(all(w>=0for w in ws)and sum(ws)==1,'convex weight certificate')
   if op=='signed_conjugations':
    ii=node['indices'];req(type(ii)is list and len(ii)==len(ws)and all(type(i)is int and 0<=i<168for i in ii),'signed integer matrix indices; bool rejected')
    req(node['source_digest']==digest and node['operator_kind']=='signed_operator','signed operator provenance')
    cc=dict(complex_multiply=len(ws)*(2*N**3+N*N),complex_add=len(ws)*2*N*N*(N-1)+(len(ws)-1)*N*N);d=1
   else:
    ch=node['children'];req(type(ch)is list and len(ch)==len(ws),'convex arity')
    for c in ch:visit(c)
    cc=dict(complex_multiply=len(ws)*N*N+sum(costs[c]['complex_multiply']for c in ch),complex_add=(len(ws)-1)*N*N+sum(costs[c]['complex_add']for c in ch));d=1+max(depth[c]for c in ch)
   parsed[name]=dict(node=node,weights=ws)
  elif op=='compose':
   visit(node['first']);visit(node['second']);cc={k:costs[node['first']][k]+costs[node['second']][k]for k in B};d=1+max(depth[node['first']],depth[node['second']]);parsed[name]=dict(node=node)
  else:cc={k:0for k in B};d=1;parsed[name]=dict(node=node)
  req(d<=16,'operation depth bound');req(all(cc[k]<=B[k]for k in B),'primitive budget exhausted before evaluation')
  costs[name]=cc;depth[name]=d;state[name]=2
 for name in nodes:visit(name)
 return parsed,costs[packet['root']]
def evaluate(packet,A):
 parsed,cost=parse(packet)
 req(type(A) is list and len(A)==N and all(type(r) is list and len(r)==N for r in A),'supplied M7 matrix shape')
 req(all(type(v) in (int,Q) for r in A for v in r),'exact rational matrix ingress; bool/float rejected')
 req(all(max(abs(Q(v).numerator).bit_length(),Q(v).denominator.bit_length())<=256 for r in A for v in r),'matrix ingress coefficient bound256bits')
 count=dict(complex_multiply=0,complex_add=0)
 def mm(A,B):
  count['complex_multiply']+=N**3;count['complex_add']+=N*N*(N-1)
  return [[sum(A[i][k]*B[k][j]for k in range(N))for j in range(N)]for i in range(N)]
 def transpose(A):return list(map(list,zip(*A)))
 def run(name,A):
  node=parsed[name]['node'];op=node['op']
  if op=='identity':return A
  if op=='compose':return run(node['second'],run(node['first'],A))
  ws=parsed[name]['weights']
  images=[mm(mm(U[i],A),transpose(U[i]))for i in node['indices']]if op=='signed_conjugations'else[run(c,A)for c in node['children']]
  count['complex_multiply']+=len(ws)*N*N;count['complex_add']+=(len(ws)-1)*N*N
  return [[sum(w*B[i][j]for w,B in zip(ws,images))for j in range(N)]for i in range(N)]
 out=run(packet['root'],A);assert count==cost;return out,count
base=dict(schema='Theory371BudgetedM7AST-v1',source_digest=digest,budget=dict(complex_multiply=1000000,complex_add=1000000),root='mixture',nodes=dict(identity=dict(op='identity',domain=TAG,codomain=TAG),selected=dict(op='signed_conjugations',domain=TAG,codomain=TAG,source_digest=digest,operator_kind='signed_operator',indices=[0,37,101],weights=['1/5','3/10','1/2']),mixture=dict(op='convex_sum',domain=TAG,codomain=TAG,children=['identity','selected'],weights=['4/7','3/7'])))
A=[[Q(((i+2)*(j+3))%17-8,13)for j in range(N)]for i in range(N)];out,cost=evaluate(base,A)
assert sum(out[i][i]for i in range(N))==sum(A[i][i]for i in range(N))
I=[[Q(i==j)for j in range(N)]for i in range(N)];unit,unitcost=evaluate(base,I);assert unit==I and unitcost==cost
# Per primitive dense contract measured twice; every malformed proposal rejects before evaluation.
hostiles=[]
def reject(label,edit):
 p=copy.deepcopy(base);edit(p)
 try:parse(p)
 except Reject as e:hostiles.append(dict(label=label,reason=str(e),operator_evaluation_calls=0))
 else:raise AssertionError(label)
reject('unknown operation',lambda p:p['nodes']['mixture'].update(op='native_building_map'))
reject('unknown node field',lambda p:p['nodes']['identity'].update(automatic_native=True))
reject('cyclic graph',lambda p:p['nodes']['mixture'].update(children=['mixture','selected']))
reject('bool signed index',lambda p:p['nodes']['selected'].update(indices=[False,37,101]))
reject('changed operator pin',lambda p:p.update(source_digest='0'*64))
reject('wrong node operand pin',lambda p:p['nodes']['selected'].update(source_digest='0'*64))
reject('wrong state interface',lambda p:p['nodes']['identity'].update(domain='fullG-normaltrace'))
reject('negative convex weight',lambda p:p['nodes']['mixture'].update(weights=['-1','2']))
reject('uncanonical rational spelling',lambda p:p['nodes']['mixture'].update(weights=['4/7','6/14']))
reject('missing child',lambda p:p['nodes']['mixture'].update(children=['absent','selected']))
reject('primitive multiply budget short by one',lambda p:p['budget'].update(complex_multiply=cost['complex_multiply']-1))
reject('primitive addition budget short by one',lambda p:p['budget'].update(complex_add=cost['complex_add']-1))
reject('bool budget',lambda p:p['budget'].update(complex_add=True))
reject('nonrational weight',lambda p:p['nodes']['mixture'].update(weights=['alpha','3/7']))
for label,badA in [('bad matrix dimensions',[[Q(1)]]),('bool matrix coefficient',[[False]*N for _ in range(N)]),('float matrix coefficient',[[0.5]*N for _ in range(N)])]:
 try:evaluate(base,badA)
 except Reject as e:hostiles.append(dict(label=label,reason=str(e),operator_evaluation_calls=0))
 else:raise AssertionError(label)
exact=copy.deepcopy(base);exact['budget']=cost;assert evaluate(exact,A)[1]==cost
outrec=dict(schema='Theory371BudgetedSignedM7ASTEnvironment-v1',status='PASS',automatic_promotions=0,packet=exact,input_matrix=[[str(x)for x in r]for r in A],output_matrix=[[str(x)for x in r]for r in out],measured_primitive_cost=cost,measured_unit_cost=unitcost,hostiles=hostiles,source_pin=dict(path=str(src.relative_to(R)),bytes=len(raw),sha256=digest),CP_certificate='Nonnegative convex combinations of actual pinned signed unitary conjugations; weights sum1. Actual distinct selected indices0,37,101, not a scalar twirl replacement.',unit_and_trace_exact=True,exact_budget_admission=True,matrix_ingress='Literal7x7 real rational subclass ofcomplexM7; int/Fraction only,no bool/float,256bitcoefficients. Complexlinear mathematicalextension followsfromthe writtenCPmaps,but arbitrarycomplexingress isnot implemented.',prototype=True,Source_native_port=False,training_ESS=0,prototype_family_ESS=1,ML_training=False,return_conditioning=False,RL_readiness=False,holdouts=dict(temporal='unscored; no admissible trajectory episodes',whole_lineage='unscored; same mathematical family'),equal_checker_budget_comparison='Not measured; exact primitive counts for the current packet are measured. Reversed candidate ordering is not an equal-primitive-cost success result.',bounded_no_path=None)
(O/'budgeted-signed-AST-receipt-v2.json').open('x').write(json.dumps(outrec,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',cost=cost,hostiles=len(hostiles),training_ESS=0)))
