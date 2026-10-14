"""Prospective integral NS index4 contract with actual checker execution and abstention.

Six literal contracts, no receiver inference or learned authority. All scan
policies spend the same complete field-comparison and checker budgets.
"""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent/'runtime87';D.mkdir(exist_ok=True)
keys=('receiver','operand','coefficient','requested_capability','missing_producer')
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=D/n;b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,'Frozen '+str(p)
 else:p.write_bytes(b)
 return pin(p)
def read(p):return json.load(open(R/p))
def freeze():
 save('question-before-probe-v1.json',dict(schema='Theory408SixthContractQuestion-v1',question='Can a new literal integral NS index4 marking contract select the actual bounded equation constructor while preserving inherited partial routes and rejecting full-lattice, family, native and changed-marking requests?',automatic_promotions=0,features=list(keys),policies=['forward-full-scan','reverse-full-scan'],holdouts=['temporal removes new contract','whole-lineage removes all geometric/marking contracts'],budget='Every visible contract receives allfive intent comparisons; matched new contract receives exactlyone bounded actual CLI invocation. No short circuit.',source=pin('campaign-code/theory408/root/marking/service-candidate-v1.json'),no_learning=True,no_native_admission=True,prior_historical_contracts_are_consumed_inputs=True,root_adjudication_still_required=True))
def prepare():
 assert(D/'question-before-probe-v1.json').exists()
 old=read('campaign-code/theory407/root/runtime87/policy-v1.json')['contracts']
 new=dict(receiver='Fixed a2 primitive NS18 in actual compact integral22',operand='18 marked integer NS coordinates and elliptic factor1 or2',coefficient='Z bounded100000 within explicitly generated index4 sublattice',requested_capability='separately-callable-integral-divisor-product-equations',missing_producer='remaining C2^2 equation generators, full integral Hodge40 cycle lattice, compatible family and geometric cochain comparison',record_id='t408-original-integral-divisor-product',candidate=pin('campaign-code/theory408/root/marking/proposed-records-v1.json'),implementation=pin('campaign-code/theory408/root/marking/integral_cycle_service_v1.py'),manual_binding=True,authority='Candidate route with actual exact checker; mathematical admission remains root-local.')
 save('policy-v1.json',dict(schema='Theory408SixLiteralContracts-v1',contracts=old+[new],automatic_promotions=0,learned_model=False,optional_only=True))
 base={k:new[k]for k in keys};cases=[]
 for label,name in [('positive','positive'),('changed','changed'),('hostile-math','hostile-lattice'),('hostile-marking','wrong-marking')]:cases.append(dict(id=label,request=base,input=pin('campaign-code/theory408/root/marking/integral-'+name+'-input-v1.json'),visibility='all'))
 for label,key,val in [('full-integral','coefficient','Z; all primitive NS and full integral Hodge generation'),('family','receiver','Unspecified compatible moving K3 family'),('native','requested_capability','native-atlas-construction')]:cases.append(dict(id=label,request=dict(base,**{key:val}),visibility='all'))
 for v in ['temporal','whole-lineage']:cases.append(dict(id=v,request=base,visibility=v))
 for i,c in enumerate(old):cases.append(dict(id='retained-'+str(i),request={k:c[k]for k in keys},visibility='all'))
 save('frozen-cases-v1.json',dict(schema='Theory408SixthContractCases-v1',cases=cases,policy=pin(D/'policy-v1.json'),baseline=pin('theory408-baseline.json'),configuration=pin('theory407-search-current-v2.json'),grammar=pin(read('theory407-search-current-v2.json')['current_written_grammar']['path']),before_execution=True,automatic_promotions=0))
def run():
 policy=read(D.relative_to(R)/'policy-v1.json');cases=read(D.relative_to(R)/'frozen-cases-v1.json')['cases'];results={}
 for order in ['forward','reverse']:
  rr=[]
  for case in cases:
   contracts=policy['contracts'][:5]if case['visibility']=='temporal'else policy['contracts'][:1]if case['visibility']=='whole-lineage'else policy['contracts']
   if order=='reverse':contracts=list(reversed(contracts))
   selected=[];fields=bytes_=calls=0;check=None
   for c in contracts:
    bits=[]
    for k in keys:
     a=case['request'][k].encode();b=c[k].encode();fields+=1;bytes_+=len(a)+len(b);bits.append(a==b)
    if all(bits):selected.append(c)
   if selected and selected[0]['record_id'].startswith('t408-'):
    inp=case['input'];b=(R/inp['path']).read_bytes();assert sha256(b).hexdigest()==inp['sha256']
    cmd=['python3','-B',str(R/selected[0]['implementation']['path']),'--input',str(R/inp['path'])];p=subprocess.run(cmd,capture_output=True,text=True,timeout=30);calls=1
    out=json.loads(p.stdout);check=dict(returncode=p.returncode,status=out['status'],complete_requested_class=out.get('complete_requested_class',False),output_sha256=sha256(p.stdout.encode()).hexdigest(),cycles=len(out.get('signed_ideal_cycles',[])),automatic_promotions=out['automatic_promotions'])
    terminal='validated-checked-instance'if p.returncode==0 else'invalid-rejected-by-exact-checker'
   elif selected:terminal='useful-partial-written-route'
   else:terminal='bounded-abstention'
   rr.append(dict(case=case['id'],selected=[c['record_id']for c in selected],terminal=terminal,checker=check,remaining=[c['missing_producer']for c in selected],primitive_counts=dict(intent_field_comparisons=fields,utf8_bytes_compared=bytes_,checker_calls=calls),automatic_promotions=0))
  results[order]=rr
 assert results['forward']==results['reverse']
 expected=['validated-checked-instance']*2+['invalid-rejected-by-exact-checker']*2+['bounded-abstention']*5+['useful-partial-written-route']*5
 assert [x['terminal']for x in results['forward']]==expected
 save('evaluation-v1.json',dict(schema='Theory408EqualCheckerContractEvaluation-v1',status='PASS',automatic_promotions=0,results=results,equal_measured_primitive_budget=True,checker_calls_per_policy=4,new_validated_instances_per_policy=2,hostiles_rejected_per_policy=5,temporal_and_lineage_holdout_abstentions=2,useful_partial_routes_per_policy=5,learned_model=False,training_effective_sample_size=0,new_mathematical_family_count=1,ranking_advantage_claimed=False,no_native_ports=True,leakage_audit='Literal receiver/operand fields are manually supplied. IDs, outcomes and file names are excluded from comparison features; companion cases are one family. No natural-language inference, learned generalization or independent sample multiplication.',reopening='A reviewed changed receiver, actual remaining integral cycle or compatible family producer changes the literal contract; bounded abstention is not mathematical impossibility.'))
 print('PASS14 cases,4 actual checker calls per policy, equal measured budgets')
if __name__=='__main__':dict(freeze=freeze,prepare=prepare,run=run)[sys.argv[1]]()
