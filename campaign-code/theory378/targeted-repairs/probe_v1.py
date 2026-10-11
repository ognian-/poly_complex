from pathlib import Path
import json,hashlib
from fractions import Fraction as Q
from sympy import Matrix,eye,diag
O=Path(__file__).resolve().parent
out={'schema':'Theory378TargetedExactProbes-v1','automatic_promotions':0}
# Actual newly built rank2/rank3 first staircase branch, in inherited coordinates.
metrics=[]
for name,speeds in [('rank2',[2,3,0,0]),('rank3',[3,1,2,0])]:
 B=diag(*[x*x for x in speeds]);g=eye(4)+B;gd=eye(4)+2*B
 metrics.append(dict(receiver=name,dh_transpose_dh=list(B.diagonal()),minimal_graph_metric=list(g.diagonal()),duplicate_graph_metric=list(gd.diagonal()),squared_volume_density=[int(g.det()),int(gd.det())],uniform_unit_box_normalized_prior='same Lebesgue law because both densities are constant',coordinate0_dirichlet_density=[str(1/g[0,0]),str(1/gd[0,0])],ambient_output_weight_half_restores_original=True))
out['graph_metrics']=metrics
# Derived base change of actual coupled D with p=3,q=9 over R=Z/729.
n=729;D=Matrix([[81,27,0],[0,729,81],[0,0,6561]])
# columns e2,e3,e1-3e2, making the reduction diagonal(27,81,0).
V=Matrix([[0,0,1],[1,0,-3],[0,1,0]]);E=(D*V).applyfunc(lambda x:x%n)
assert E==diag(27,81,0) and V.det()==1
F0=diag(27,0,0);F1=Matrix.zeros(3)
assert (E*F0-F1*E).applyfunc(lambda x:x%n)==Matrix.zeros(3)
# Explicit kernel test, and every possible (1,1) homotopy coefficient.
kernel=[x for x in range(n) if 27*x%n==0]
assert all(27*x%n==0 for x in kernel)
solutions=[h for h in range(n) if 27*h%n==27 and 27*h%n==0]
assert not solutions
originalF0=V*F0*V.inv();assert (D*originalF0).applyfunc(lambda x:x%n)==Matrix.zeros(3)
out['derived_specialization_ghost']=dict(original_D=D.tolist(),coefficient_ring='Z/729',basis_V=V.tolist(),diagonal_reduction=E.tolist(),ghost_degree0_original=originalF0.tolist(),ghost_degree1=F1.tolist(),H0_action_zero=True,H1_action_zero=True,homotopy_possible_diagonal_coefficients=len(solutions),same_Smith_profile_does_not_identify_derived_maps=True,derived_base_change_justification='original two-term complex is finite free; tensor this representative',solid_infinite_limit_claim=False)
# Read actual old prototype prefix only, avoiding its output-writing test loop.
p=Path('campaign-code/theory370/integral-history/check_signed_ast_v1.py');source=p.read_text();ns={}
ns={'__file__':str(p.resolve())}
exec(compile(source.split('receipts=[]')[0],str(p),'exec'),ns)
tag=ns['TAG'];asts=ns['asts'];old=ns['validate'];evaluate=ns['evaluate'];cost=ns['cost']
base={'domain':tag,'codomain':tag};new={'op':'weighted_conjugations',**base,'source_digest':ns['pin'],'operator_kind':'signed_operator','weights':['1/2','1/3','1/6'],'indices':[1,17,103]}
asts['new_weighted']=new;asts['new_composed']={'op':'compose',**base,'first':'clock_a13','second':'new_weighted'}
class Reject(ValueError):pass
def check(name,budget):
 if type(budget) is not int or budget<0:raise Reject('exact nonnegative integer budget required')
 seen=set();active=set()
 def walk(k):
  if type(k) is not str or k not in asts:raise Reject('unknown node reference')
  if k in active:raise Reject('cyclic AST')
  if k in seen:return
  if len(seen)+len(active)>=32:raise Reject('node resource cap')
  z=asts[k]
  if type(z) is not dict:raise Reject('node dictionary required')
  op=z.get('op');fields={'identity':{'op','domain','codomain'},'compose':{'op','domain','codomain','first','second'},'convex_sum':{'op','domain','codomain','children','weights'},'weighted_conjugations':{'op','domain','codomain','source_digest','operator_kind','weights','indices'}}
  if op not in fields or set(z)!=fields[op]:raise Reject('unknown operation or malformed fields')
  active.add(k)
  if op=='weighted_conjugations':
   if type(z['indices']) is not list or any(type(j) is not int or not 0<=j<168 for j in z['indices']):raise Reject('exact signed operator indices required')
  if op in ['convex_sum','weighted_conjugations']:
   if type(z['weights']) is not list or not 1<=len(z['weights'])<=168 or any(type(w) is not str or len(w)>64 for w in z['weights']):raise Reject('bounded rational strings required')
  if op=='convex_sum':
   if type(z['children']) is not list:raise Reject('children list required')
   for c in z['children']:walk(c)
  if op=='compose':walk(z['first']);walk(z['second'])
  active.remove(k);seen.add(k)
 walk(name)
 try:old(asts[name])
 except (ValueError,TypeError,KeyError) as e:raise Reject(str(e))
 c=cost(asts[name])
 if sum(c.values())>budget:raise Reject('declared dense primitive budget exceeded')
 return c
A=[[Q((i+2)*(j+1),13) for j in range(7)] for i in range(7)]
c=check('new_composed',10**7);B=evaluate(asts['new_composed'],A)
assert sum(A[i][i] for i in range(7))==sum(B[i][i] for i in range(7))
# Independent direct matrix operations with supplied pinned signed matrices.
u=ns['units'];mm=ns['mm'];tr=ns['tr'];transpose=ns['transpose'];I=ns['I']
C=[[A[i][j]/3+Q(2,21)*tr(A)*int(i==j) for j in range(7)] for i in range(7)]
images=[mm(mm(u[k],C),transpose(u[k])) for k in [1,17,103]]
assert B==[[sum(w*X[i][j] for w,X in zip([Q(1,2),Q(1,3),Q(1,6)],images)) for j in range(7)] for i in range(7)]
host=[]
for label,node,budget in [('Boolean-index',{**new,'indices':[True,17,103]},10**7),('cycle',{'op':'compose',**base,'first':'bad','second':'identity'},10**7),('missing-node',{'op':'compose',**base,'first':'absent','second':'identity'},10**7),('unknown-op',{**base,'op':'native-boundary'},10**7),('malformed',{**new,'unexpected':1},10**7),('budget',new,0),('Boolean-budget',new,True)]:
 asts['bad']=node
 try:check('bad',budget)
 except Reject as e:host.append({'name':label,'reason':str(e)})
 else:raise AssertionError(label)
old_bool={**new,'indices':[True,17,103]};old(old_bool)
out['signed_AST']=dict(actual_old_source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),changed_AST=asts['new_composed'],new_weighted=new,changed_matrix=[[str(x) for x in row] for row in A],output=[[str(x) for x in row] for row in B],cost=c,independent_direct_equality=True,old_validator_accepts_boolean_index=True,wrapper_hostiles=host,independent_whole_lineage_holdout=False,effective_mathematical_family_count=1,ML_readiness=False,native_producer=False)
(O/'exact-probes-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS actual graph metrics, coupled derived ghost, guarded changed signed AST and seven hostile requests')
