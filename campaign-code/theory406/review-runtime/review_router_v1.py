"""Independent finite reconstruction of the fourth explicit residual contract."""
from support_v1 import *

P=R/'campaign-code/theory406/root/runtime87'
suite=read(P/'frozen-cases-v1.json');policy=read(P/'policy-v1.json');observed=read(P/'evaluation-v1.json')
for key in ('policy','rows','configuration','predecessor_public_check'):core.read_pin(suite[key])
rows={r['id']:r for r in read(P/'rows-v1.json')}
fields=('receiver','operand','coefficient','requested_capability','missing_producer')
checks=[]
for case in suite['cases']:
 visible=policy['contracts'][:3]if case['visibility']=='temporal'else policy['contracts'][:1]if case['visibility']=='whole-lineage'else policy['contracts']
 target=tuple(case['request'][k]for k in fields)
 expected=[]
 for contract in visible:
  row=rows[contract['record_id']]
  # Author canonical JSON uses the same standard exact sorted UTF8 convention.
  need(sha256(json.dumps(row,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()==contract['record_sha256'],'Changed bound record')
  if tuple(contract[k]for k in fields)==target:
   expected.append(dict(id=row['id'],guards=row['guards'],remaining_operand=row['remaining_operand']))
 counts=dict(intent_field_comparisons=5*len(visible),utf8_bytes_compared=sum(len(case['request'][k].encode())+len(c[k].encode())for c in visible for k in fields),checker_calls=0)
 per=[]
 for order in ('forward','reverse'):
  row=next(r for r in observed['results'][order]if r['case']==case['id'])
  need(row['matches']==expected and row['primitive_counts']==counts,'Independent routing differs '+case['id'])
  need(row['terminal']==('guarded-candidate-route'if expected else'bounded-abstention'),'Terminal differs')
  per.append(row)
 need(per[0]==per[1],'Unequal policy behavior')
 checks.append(dict(case=case['id'],matches=[v['id']for v in expected],primitive_counts=counts,passed=True))
need(len(checks)==10 and len(policy['contracts'])==4,'Frozen scope differs')
need(sum(bool(x['matches'])for x in checks)==4,'Expected four guarded routes')
save('router-independent-review-v1.json',dict(schema='Theory406IndependentResidualRouterReview-v1',status='PASS',automatic_promotions=0,source=pin(P/'evaluation-v1.json'),suite=pin(P/'frozen-cases-v1.json'),policy=pin(P/'policy-v1.json'),code_review=pin('campaign-code/theory406/root/runtime87_v1.py'),review_implementation=pin(__file__),checks=checks,independent_reconstruction='Tuple-key equality and closed-form full-scan byte/field sums; no call into author router.',temporal_contract_count=3,whole_lineage_contract_count=1,positive_routes_per_policy=4,bounded_abstentions_per_policy=6,completed405_public_validation=pin('campaign-code/theory405/root/public-validation/review-v1.json'),predecessor_replayed=False,retained_historical_contracts_unchanged=True,source_execution_credit=0,limitations=['Four explicitly supplied caller intents, not free text inference.','Equal instrumented equality field and UTF8 byte counts, not equal CPU or wall time.','The three retained404 contracts remain historical qualifications; fourth consumes completed405 original64 mathematics.','Masked availability does not establish unseen research generalization.','No dependency-cache or atomic-snapshot correctness theorem is inferred.'],reopening='Version a new reviewed receiver/operand producer with explicit marking/coefficient/capability guards; preserve old contracts as frozen evidence.'))
print('PASS independent10cases,4routes/6abstentions per equal-primitive policy')
