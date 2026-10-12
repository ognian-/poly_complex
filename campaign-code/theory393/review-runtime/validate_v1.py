"""Independent finite returned-object and deterministic trace checks."""
from common_v1 import *
from sage.all import QQ,matrix,vector
import gzip,itertools,sys,copy,collections
sys.path.insert(0,str(R/'apoly'))
import checked_source_service_qualified as qualified
import current_atlas_search_389 as router
import theory389_interval_native as native
checks=[]
def test(name,condition):
 assert condition,name;checks.append(name)
def packet(sid,case):return json.loads(gzip.decompress((D/(sid+'-'+case+'-output-v1.json.gz')).read_bytes()))
source=read('campaign-code/theory391/root/experiments/positive-c-input-v1.json');p=matrix(QQ,source['projection']);B=matrix(QQ,source['boundary']);K=matrix.identity(QQ,6)-p.transpose()*(p*p.transpose()).inverse()*p
for case in ['positive','changed']:
 x=packet('t393-conditional-dpp-chain-checker',case);v=x['result']['output'];T0=matrix(QQ,v['projection']);cells=x['input']['selected_cells'];G=K.matrix_from_rows_and_columns(cells,cells)if cells else None
 expected=K-K.matrix_from_columns(cells)*G.inverse()*K.matrix_from_rows(cells)if cells else K
 test('DPP exact Schur projector '+case,T0==expected and T0*T0==T0 and T0.transpose()==T0);test('DPP rank '+case,T0.rank()==v['rank']);C=B*T0-T0*B;test('DPP exact chain residual '+case,matrix(QQ,v['chain_commutator'])==C and v['chain_compatible']==(not bool(C)));weights={tuple(r['subset']):QQ(r['probability'])for r in v['weights']};test('DPP exact all principal minors '+case,all(weights.get(s,0)==T0.matrix_from_rows_and_columns(s,s).det()for s in itertools.combinations(range(6),T0.rank()))and sum(weights.values())==1);test('DPP preserved authority '+case,v['native_composable']is False and v['automatic_promotions']==0)
 if cells:test('positive selected Gram does not imply chain map',G.det()>0 and C!=0 and v['chain_compatible']is False)
for case in ['positive','changed']:
 x=packet('t393-conditional-path-laplacian',case);v=x['result']['output'];bs=x['input']['branching'];leaves=list(itertools.product(*[range(b)for b in bs]));N=len(leaves);L=matrix(QQ,v['Laplacian']);test('Laplacian shape and row conservation '+case,L.nrows()==N and L==L.transpose() and L*vector(QQ,[1]*N)==0);test('Laplacian one zero mode '+case,L.rank()==N-1)
 # Independently reconstruct each off-diagonal entry from the first divergence prefix.
 expected=matrix(QQ,N,N)
 for i,u in enumerate(leaves):
  for j,w in enumerate(leaves):
   if i==j:continue
   n=next(k for k in range(4)if u[k]!=w[k]);mass=QQ(1)
   for b in bs[:n]:mass/=b
   expected[i,j]=QQ(2)/(N*mass**2*(1-QQ(1)/bs[n]))
 for i in range(N):expected[i,i]=-sum(expected[i,j]for j in range(N)if j!=i)
 test('Laplacian independent first-divergence reconstruction '+case,L==expected);pol=L.charpoly();factor=pol.parent().gen();z=pol.parent().gen()
 for level in v['levels']:factor*=(z-QQ(level['eigenvalue']))**level['multiplicity']
 test('Laplacian full characteristic polynomial '+case,pol==factor);test('Laplacian spectrum nonpositive '+case,all(QQ(l['eigenvalue'])<0 for l in v['levels']));test('Laplacian conditional guards '+case,v['period']==3 and v['native_composable']is False)
eval=read(str((T/'evaluation-v1.json').relative_to(R)));calls=0
for policy,row in eval['policy_results'].items():
 test('policy budget '+policy,row['actual_checker_calls']==sum(o['checker_calls']for o in row['outcomes'])and row['allocated_checker_budget']==sum(o['checker_budget']for o in row['outcomes']))
 for out in row['outcomes']:
  verify(out['trace']);trace=json.loads(gzip.decompress((R/out['trace']['path']).read_bytes()));test('initial final hashes '+trace['trajectory_id'],h(trace['initial_state'])==trace['initial_state_hash']and h(trace['final_state'])==trace['final_state_hash']);test('per trace budgets '+trace['trajectory_id'],len(trace['transitions'])==out['checker_calls']<=out['checker_budget']);calls+=out['checker_calls']
  for i,s in enumerate(trace['transitions']):
   test('step hashes '+trace['trajectory_id']+str(i),h(s['before'])==s['before_hash'] and h(s['after'])==s['after_hash'] and h(s['checker_result'])==s['checker_result_hash']);test('guards '+trace['trajectory_id']+str(i),s['checker_result']['retained_guards'] and s['checker_result']['native_composable']is False)
   if s['checker_result']['status']=='checked':test('exact residuals '+trace['trajectory_id']+str(i),all(r['residual']=='0'for r in s['checker_result']['checks']))
 test('terminal counts '+policy,row['terminal_classes']==dict(collections.Counter(o['terminal_class']for o in row['outcomes'])))
cfg=read(str((D/'search-current-frozen-v1.json').relative_to(R)));admission=router.extension(cfg);given=[dict(id='source',type='EulerRequest388',value=dict(schema='Theory388EulerRequest-v1',a='13/37',b='19/43',n=72,bits=144,budget=2400))];eng=native.engine(given);router.verify_engine_admission(eng,admission);counts=dict(local_supporting_engine_rules=len(eng._rules),local_supporting_engine_interfaces=len(eng._interfaces),inherited_Source_rules=cfg['runtime_revision']['native_rules'],inherited_Source_interfaces=cfg['runtime_revision']['native_interfaces'],current_entrypoint_rule_union=cfg['native_composition_extension']['current_entrypoint_rule_union'],current_entrypoint_interface_union=cfg['native_composition_extension']['current_entrypoint_interface_union']);test('three scope counts retained',list(counts.values())==[25,33,427,439,430,440]);eng._verify()
freeze('current-native-review-v1.json',dict(schema='Theory393CurrentNativeBoundaryReview-v1',status='PASS',**counts,current_runtime=pin('apoly/current_atlas_search_389.py'),native_implementation=pin('apoly/theory389_interval_native.py'),native_admission=cfg['native_composition_extension']['admission'],configuration=pin(D/'search-current-frozen-v1.json'),actual_native_calls=0,justification_no_replay='No native implementation dependency or source admission changed; fresh actual engine/admission structure inspected as necessary scope input. Root final public route tests remain required.',new_native_rules=0,new_native_interfaces=0,automatic_promotions=0))
freeze('independent-validation-v1.json',dict(schema='Theory393IndependentRuntimeValidation-v1',status='PASS',checks=checks,total_checks=len(checks),actual_trajectory_checker_calls=calls,source_objects_checked=['six-cell conditional DPP projector, all principal minors, actual chain residual','actual conditional four-colour source Laplacian, independent off-diagonal coefficients and full characteristic polynomial'],automatic_promotions=0))
print('PASS',len(checks),calls)
