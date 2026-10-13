from pathlib import Path
import hashlib,json,sys,time,unicodedata
R=Path.cwd();O=R/'campaign-code/theory396/search-diagnosis'
def dump(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
new=[{'id':'accent-kahler','question':'Kähler graph response','split':'fresh-unicode-guard','expectation':'Identical v2 order to ascii-kahler'}, {'id':'ascii-kahler','question':'Kahler graph response','split':'fresh-unicode-guard','expectation':'Identical v2 order to accent-kahler'}, {'id':'accent-etale','question':'étale integral cycle trace','split':'fresh-unicode-guard','expectation':'Identical v2 order to ascii-etale'}, {'id':'ascii-etale','question':'etale integral cycle trace','split':'fresh-unicode-guard','expectation':'Identical v2 order to accent-etale'}, {'id':'accent-irrelevant','question':'café crème croissant bakery coupons','split':'fresh-abstention','expectation':'No candidate'}, {'id':'accent-absent','question':'zélquûx vôrtéx blîzzquârk','split':'fresh-abstention','expectation':'No candidate'}]
freeze={'schema':'Theory396SearchUnicodeQuestionFreeze-v2','previous_questions':pin(O/'questions-v1.json'),'v1_prototype':pin(O/'prototype_v1.py'),'v1_seal':pin(O/'seal-v1.json'),'new_cases':new,'sole_change':'NFKD normalization and combining-mark removal before existing CamelCase and ASCII tokenization. No target-specific replacements, field/weight/coverage changes or tuning.','falsifier':'Accent equivalents differ after normalization or a hostile unrelated string gains a candidate.','automatic_promotions':0};dump(O/'questions-v2-addendum.json',freeze)
p=(O/'prototype_v1.py').read_text().replace('import json,math,re','import json,math,re,unicodedata').replace("def tokens(s):\n", "def tokens(s):\n s=''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))\n").replace('Theory396FieldQueryPrototype-v1','Theory396FieldQueryPrototype-v2')
(O/'prototype_v2.py').write_text(p)
sys.path.insert(0,str(R/'apoly'));sys.path.insert(0,str(O));from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
from prototype_v1 import FieldRanker as V1
from prototype_v2 import FieldRanker as V2
start=time.perf_counter();owner=QualifiedReviewedFrontier(json.loads((R/'theory395-search-current-v1.json').read_text()));owner.verify();records=[owner.current_view(r) for r in owner._records];owner.verify();setup=time.perf_counter()-start
v1=V1(records);v2=V2(records);cases=json.loads((O/'questions-v1.json').read_text())['cases']+new;rows=[];byid={r['id']:r for r in records}
for c in cases:
 owner.verify();t=time.perf_counter();a=v1.query(c['question']);t1=time.perf_counter()-t;t=time.perf_counter();b=v2.query(c['question']);t2=time.perf_counter()-t;owner.verify()
 for m in b['matches']:assert canonical(m['record'])==canonical(byid[m['id']])
 if c in new:
  t=time.perf_counter();base=owner.query(c['question']);bt=time.perf_counter()-t;dump(O/'raw'/f"{c['id']}-baseline-warm.json",base)
  base_summary={'eligible_records':base['eligible_records'],'top_ids':[m['id'] for m in base['matches']],'warm_verified_public_owner_query_seconds':bt,'fresh_process':False}
 else:base_summary={'retained_evidence':pin(O/'raw'/f"{c['id']}-baseline.stdout"),'fresh_execution_not_repeated':'Unchanged frozen baseline already executed in v1.'}
 dump(O/'raw'/f"{c['id']}-prototype-v2.json",b)
 rows.append({'case':c,'baseline':base_summary,'v1':{'eligible_records':a['eligible_records'],'content_terms':a['content_terms'],'top_ids':[m['id'] for m in a['matches']],'rank_seconds':t1},'v2':{'eligible_records':b['eligible_records'],'content_terms':b['content_terms'],'top_ids':[m['id'] for m in b['matches']],'rank_seconds':t2},'full_qualified_records_unchanged':True,'artifact':pin(O/'raw'/f"{c['id']}-prototype-v2.json")})
owner.close();lookup={r['case']['id']:r for r in rows}
controls={}
for a,b in [('accent-kahler','ascii-kahler'),('accent-etale','ascii-etale')]:
 controls[a]={'v1_equivalent':lookup[a]['v1']['top_ids']==lookup[b]['v1']['top_ids'],'v2_equivalent':lookup[a]['v2']['top_ids']==lookup[b]['v2']['top_ids'],'v2_tokens_equivalent':lookup[a]['v2']['content_terms']==lookup[b]['v2']['content_terms']}
assert all(c['v2_equivalent'] and c['v2_tokens_equivalent'] for c in controls.values())
assert all(lookup[k]['v2']['eligible_records']==0 for k in ['accent-irrelevant','accent-absent'])
dump(O/'comparison-v2.json',{'schema':'Theory396SearchUnicodeComparison-v2','question_addendum':pin(O/'questions-v2-addendum.json'),'prototype':pin(O/'prototype_v2.py'),'setup_seconds':setup,'elapsed_total_seconds':time.perf_counter()-start,'same_frozen17_plus_fresh6':True,'rows':rows,'accent_controls':controls,'automatic_promotions':0,'sole_change':freeze['sole_change'],'native_execution':False})
print(json.dumps({'controls':controls,'elapsed':time.perf_counter()-start,'original_two_regressions':{k:lookup[k]['v2'] for k in ['kahler-receiver','quadratic-phase']},'changed_original_cases':[r['case']['id'] for r in rows[:17] if r['v1']['top_ids']!=r['v2']['top_ids']]},indent=2))
