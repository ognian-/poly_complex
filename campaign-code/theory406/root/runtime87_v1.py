"""Frozen fourth residual contract, equal full-scan primitive budgets.

Conditioned symbolic evaluation only. No learned ranking or receiver inference.
"""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys,importlib.util
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent/'runtime87';D.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'apoly'))
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(p,x):
 p=D/p;b=json.dumps(x,indent=2,sort_keys=True).encode()+b'\n'
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
 return pin(p)
def load(p):return json.loads((R/p).read_text())
keys=('receiver','operand','coefficient','requested_capability','missing_producer')
def freeze():
 save('question-before-probe-v1.json',dict(schema='Theory406FourthContractQuestion-v1',automatic_promotions=0,
 question='Can a fourth explicit receiver/operand contract consume the completed original64 ideal adapter without falsely accepting full134, special84, native capability, or integral generation?',
 precursor=pin('campaign-code/theory405/root/public-validation/review-v1.json'),
 policies=['forward-full-scan','reverse-full-scan'],selection_features=list(keys),
 expected_guards=['original64 vs full134','fixedrho18 vs specialCM','rational vs integral generation','callable vs native'],
 primitive_budget='Both policies scan every visible contract and compare every one of five UTF8 intent fields; count compared bytes and field visits, no short circuit.',
 holdouts='Temporal removes fourth contract; whole-lineage removes all three original-marking/geometric-period contracts, retaining Work2 only.',
 no_learning=True,no_native_admission=True,no_generalization_claim=True))
def prepare():
 assert (D/'question-before-probe-v1.json').exists()
 from reviewed_frontier_qualified import QualifiedReviewedFrontier
 cfg=load('theory405-search-current-v1.json');q=QualifiedReviewedFrontier(cfg,root=R);q.verify()
 rows=[q.current_view(r)for r in q._records]
 old=load('campaign-code/theory405/review-runtime/runtime-frontier/router-policy-v1.json')
 fourth=next(r for r in rows if r['id']=='t405-original-pham-kernel-projector')
 c=dict(receiver='Theory396 original positive Pham K16 tensor explicit W4 at fixed rho18',operand='rational16by4 tensor with PiB=B and E=aI+bSigma',coefficient='Q; rational algebraic cycle',requested_capability='written-receiver-local-result',missing_producer='named18 divisors and full compact134 marking',record_id=fourth['id'],record_sha256=sha256(canon(fourth)).hexdigest(),guards=fourth['guards'],manual_binding=True,consumed_result='Reviewed original64 signed projective ideal adapter; retain actual field bindings and multiplicities.')
 # Retain old contracts as exact historical input; current qualification may add guards.
 oldrows=json.loads(gzip.decompress((R/'campaign-code/theory405/review-runtime/runtime-frontier/current-qualified-rows-v1.json.gz').read_bytes()))
 chosen={r['id']:r for r in oldrows if r['id']in{v['record_id']for v in old['contracts']}}
 chosen[fourth['id']]=fourth
 policy=dict(schema='Theory406FourExplicitResidualContracts-v1',contracts=old['contracts']+[c],automatic_promotions=0,conditioned=True,policy_is_optional=True)
 save('rows-v1.json',list(chosen.values()));save('policy-v1.json',policy)
 base={k:c[k]for k in keys};cases=[dict(id='actual-original64',request=base,visibility='all')]
 for label,key,value in [('full134','operand','full134 compact original tensor'),('special84','receiver','special CM rho20 original marking'),('integral','coefficient','Z; integral cycle generation'),('native','requested_capability','native-construction')]:
  cases.append(dict(id=label,request=dict(base,**{key:value}),visibility='all'))
 for v in ['temporal','whole-lineage']:cases.append(dict(id=v,request=base,visibility=v))
 for i,c0 in enumerate(old['contracts']):cases.append(dict(id='retained-'+str(i),request={k:c0[k]for k in keys},visibility='all'))
 save('frozen-cases-v1.json',dict(cases=cases,policy=pin(D/'policy-v1.json'),rows=pin(D/'rows-v1.json'),configuration=pin('theory405-search-current-v1.json'),predecessor_public_check=pin('campaign-code/theory405/root/public-validation/review-v1.json'),before_execution=True,automatic_promotions=0))
def run():
 policy=json.load(open(D/'policy-v1.json'));suite=json.load(open(D/'frozen-cases-v1.json'));rows={r['id']:r for r in json.load(open(D/'rows-v1.json'))};out={}
 for order in ['forward','reverse']:
  results=[]
  for case in suite['cases']:
   cs=policy['contracts'];cs=cs[:3]if case['visibility']=='temporal'else cs[:1]if case['visibility']=='whole-lineage'else cs
   if order=='reverse':cs=list(reversed(cs))
   matches=[];fields=bytes_=0
   for c in cs:
    bits=[]
    for k in keys:
     a=case['request'][k].encode();b=c[k].encode();bytes_+=len(a)+len(b);fields+=1;bits.append(a==b)
    if all(bits):
     row=rows[c['record_id']];assert sha256(canon(row)).hexdigest()==c['record_sha256'];assert row['automatic_promotions']==0 and not row['semantic_executable'] and row['native_ports']==0
     matches.append(dict(id=row['id'],guards=row['guards'],remaining_operand=row['remaining_operand']))
   results.append(dict(case=case['id'],matches=matches,terminal='guarded-candidate-route'if matches else'bounded-abstention',primitive_counts=dict(intent_field_comparisons=fields,utf8_bytes_compared=bytes_,checker_calls=0),automatic_promotions=0))
  out[order]=results
 assert out['forward']==out['reverse']
 for r in out['forward']:
  assert bool(r['matches'])==(r['case']=='actual-original64'or r['case'].startswith('retained-'))
 save('evaluation-v1.json',dict(schema='Theory406EqualPrimitiveResidualRouting-v1',status='PASS',automatic_promotions=0,suite=pin(D/'frozen-cases-v1.json'),results=out,
 equal_instrumented_primitives=True,policies_differ_only_scan_order=True,ranking_advantage_claimed=False,checker_calls=0,learned_model=False,training_effective_sample_size=0,
 limitation='Finite explicitly supplied intents; exact field-byte counts do not measure Python execution time. No natural-language recognition, native composition, cache optimization, general recall or source-truth promotion.',
 reopening='Supply missing original compact/divisor producers, change the exact declared receiver, or expose an appropriately reviewed contract.'))
 print('PASS ten frozen route cases under two equal-primitive policies; four guarded routes and six abstentions each')
if __name__=='__main__':dict(freeze=freeze,prepare=prepare,run=run)[sys.argv[1]]()
