"""Frozen ordinary-language diagnostic; no admission and no learned scorer."""
from common_v1 import *
import sys,re,math,collections
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
cfg=read(str((D/'search-current-frozen-v1.json').relative_to(R)));questions=read(str((D/'questions-frozen-v1.json').relative_to(R)))
# Ranking policy fixed here before observing any query outputs. No per-question weights.
STOP=set('a an and are as at be between by can defining determine does defining for from how i in into is it its of on or that the their this to two what when which while with without be retained actual exact original rational'.split())
def tokens(s):return set(re.findall(r'[a-z0-9]+',s.casefold()))-STOP
def features(row):
 return ' '.join(str(row.get(k,''))for k in ['statement','actual_receiver','receiver','source_interface','target_interface','name'])
def rank(question,rows):
 q=tokens(question);df=collections.Counter(t for row in rows for t in tokens(features(row)));N=len(rows)
 def score(row):
  terms=q&tokens(features(row));return sum(math.log((N+1)/(df[t]+1))+1 for t in terms)
 return sorted(rows,key=lambda r:(-score(r),r['id'])),score
policy=freeze('ranking-policy-frozen-v1.json',dict(schema='Theory393StatementSymbolicPolicy-v1',implementation=pin(__file__),question_freeze=pin(D/'questions-frozen-v1.json'),features=['statement','actual_receiver','receiver','source_interface','target_interface','name'],scoring='Fixed stopword filtered literal overlap weighted by unsupervised candidate document frequency; exact current statement only. No guards or historical statements used for ranking; complete original guard objects returned unchanged.',stopwords=sorted(STOP),holdouts='No training or tuning. All nine independently phrased questions and all named receiver lineages excluded from any fit. Temporal current392 library is frozen before393 proposal admissions.',model_used=False,automatic_promotions=0))
owner=QualifiedReviewedFrontier(cfg);rows=[owner.current_view(r)for r in owner._records];snapshot=zipped('qualified-corpus-frozen-v1.json.gz',dict(records=rows,configuration=pin(D/'search-current-frozen-v1.json'),all_current_qualifications_retained=True))
results=[]
for q in questions['questions']:
 current=owner.query(q['question'],limit=16);ordered,score=rank(q['question'],rows)
 comparisons={}
 for label,rs in [('current-whole-json',[m['record']for m in current['matches']]),('statement-symbolic',ordered[:16])]:
  probes=[]
  for row in rs[:q['checker_budget']]:
   # All reviewed records are written and carry no callable/native authority.
   checked=dict(schema='Theory393ExactRetrievedRecordProbe-v1',record_id=row['id'],record_sha256=h(row),current_guard_retention=bool(row['guards']),semantic_executable=row['semantic_executable'],native_ports=row['native_ports'],relevance_terms=q['relevance_terms'],statement_terms_present={t:t in tokens(features(row))for t in q['relevance_terms']},receiver_relevance='candidate-for-manual-review'if all(t in tokens(features(row))for t in q['relevance_terms'])else'not-demonstrated-by-frozen-literal-screen',native_cast='rejected'if row['semantic_executable']is False and row['native_ports']==0 else'ERROR',separately_callable_action='none-explicitly-bound',checked_action_useful=False,automatic_promotions=0)
   assert checked['native_cast']=='rejected' and checked['current_guard_retention'];probes.append(checked)
  comparisons[label]=dict(allocated_checker_budget=q['checker_budget'],actual_checker_calls=len(probes),mathematical_constructor_calls=0,exact_checks_kind='record hash / retained guards / authority boundary; no theorem or construction',top2_ids=[x['id']for x in rs[:2]],screen_receiver_relevant_top2=sum(p['receiver_relevance']=='candidate-for-manual-review'for p in probes),useful_checked_actions=0,probes=probes,ranked=zipped(q['id']+'-'+label+'-v1.json.gz',dict(question=q,records=rs,score_policy=label)))
  print(q['id'],label,comparisons[label]['top2_ids'],comparisons[label]['screen_receiver_relevant_top2'],flush=True)
 results.append(dict(question_id=q['id'],holdout=q['holdout'],comparison=comparisons,current_full_eligible_order=current['full_eligible_order']))
owner.close();freeze('retrieval-comparison-v1.json',dict(schema='Theory393ProspectiveRetrievalComparison-v1',status='PASS',question_freeze=pin(D/'questions-frozen-v1.json'),ranking_policy=policy,corpus=snapshot,results=results,question_count=len(results),equal_allocated_and_used_exact_check_budgets=True,guard_retention='all current qualified guards retained byte for byte',useful_checked_actions_gain=0,automatic_promotions=0,conclusion='Ranking diagnostics are advisory. Literal receiver-term presence is a screen, not a relevance theorem. No reviewed written hit supplies a callable producer by ranking alone; both policies yield zero constructed actions from these written hits. A separate prospective mechanism-action experiment tests actual bounded checkers.',reopening='Admit explicit typed record-to-callable bindings or add a missing receiver producer, then repeat frozen questions and equal exact action budgets.'))
