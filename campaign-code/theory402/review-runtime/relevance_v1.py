from support_v1 import *
import importlib.util,concurrent.futures,threading
from reviewed_frontier_qualified import QualifiedReviewedFrontier
spec=importlib.util.spec_from_file_location('ranker',R/'campaign-code/theory401/search-relevance/current_field_ranker_v1.py');ranker=importlib.util.module_from_spec(spec);spec.loader.exec_module(ranker)
def freeze():
 data=json.loads((R/'atlas-deltas/theory401/reviewed-records-v1.json').read_bytes())['records']
 # Receiver-level labels are declared before any current ranking execution.
 questions=[(1,'calibration','work2','nonuniform radius primary integer sector secondary optimizer wall'),(23,'calibration','hodge-k3','two hundred forty polynomial elliptic sections degree six Poincare descent'),(42,'calibration','artin-schreier','quartic Artin Schreier three elliptic quotients inseparable kernel'),(72,'calibration','conditional-memory','conditional DPP join Krylov invariant hull original generator'),(26,'holdout','condensed','singular Witt coefficient ideal Frobenius kernel Verschiebung stable'),(20,'holdout','categorical-kahler','moment normal connection theta holonomy Maslov disk response'),(25,'holdout','discrete-lie','finite building chambers congruence coefficient face squares'),(63,'holdout','fold-native','quintic cubic inverse cumulative distributions integer bracket error'),(71,'holdout','cantor-rn','boundary Radon Nikodym representation cylinder expectations generator powers'),(13,'holdout','gamma-thorin','Thorin perpetuity factorial coefficients finite BetaPrime mixture')]
 qs=[dict(index=i,split=s,lineage=f,query=q,relevant=data[n-1]['id'],label_scope='Known receiver-local relevant predecessor record; not exhaustive relevance')for i,(n,s,f,q)in enumerate(questions,1)]
 save('relevance/question-method-freeze-v1.json',dict(schema='Theory402ProspectiveRelevancePortfolio-v1',questions=qs,configuration=pin(CFG),manual=pin(MANUAL),methods=['default-full-overlap','current-weighted','bm25','exact-address'],implementation=pin('campaign-code/theory401/search-relevance/current_field_ranker_v1.py'),query_designer_exposure='Current campaign summaries and all75 predecessor titles/statements read; no new query rankings observed. Fixed existing algorithms, no fitting or query iteration.',automatic_promotions=0,training_performed=False,before_ranking=True,display_limit=4,secondary_display='family-diverse BM25 at identical retrieval limit and zero checker budget; historical campaign prefix stripped from identity is the conservative family key'))
 print('FROZEN',len(qs),'queries',flush=True)
def run():
 f=read('relevance/question-method-freeze-v1.json');[core.read_pin(f[k])for k in ('configuration','manual','implementation')];t=time.monotonic();owner=QualifiedReviewedFrontier(json.loads(core.read_pin(f['configuration'])));cold=time.monotonic()-t;rows=[owner.current_view(r)for r in owner._records];results=[];timings=[]
 for q in f['questions']:
  t=time.monotonic();base=owner.query(q['query'],4);timings.append(time.monotonic()-t);m={};outrefs={}
  for mode in ('full-overlap','current-weighted','bm25'):
   out=ranker.ranking(rows,q['query'],mode,4)
   if mode=='full-overlap':need(out['full_eligible_order']==base['full_eligible_order'],'Default reconstruction')
   order=out['full_eligible_order'];rank=order.index(q['relevant'])+1 if q['relevant']in order else None;m[mode]=dict(rank=rank,hit_at4=bool(rank and rank<=4),reciprocal_rank=1/rank if rank else 0,top_ids=[r['id']for r in out['matches']]);outrefs[mode]=save('relevance/outputs/q%02d-%s.json'%(q['index'],mode),out)
  exact=owner.query(q['relevant'],4);need(exact['matches'][0]['id']==q['relevant'],'Exact address');m['exact-address']=dict(rank=1,hit_at4=True,reciprocal_rank=1)
  # This is only a display experiment; no novel family labels or action construction inferred.
  order=ranker.ranking(rows,q['query'],'bm25',16)['full_eligible_order'];seen=set();diverse=[]
  for ident in order:
   fam=__import__('re').sub(r'^t[0-9]+-','',ident)
   if fam not in seen:seen.add(fam);diverse.append(ident)
   if len(diverse)==4:break
  results.append(dict(**q,methods=m,outputs=outrefs,diverse_top4=diverse,diverse_hit_at4=q['relevant']in diverse));print(q['index'],{k:v['rank']for k,v in m.items()},flush=True)
 # Bounded concurrent reuse of this owner, under a lock, still performs its full verifier.
 lock=threading.Lock()
 def locked(q):
  with lock:return owner.query(q,1)['matches'][0]['id']
 t=time.monotonic()
 with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:concurrent_ids=list(pool.map(locked,[x['relevant']for x in f['questions'][:2]]))
 bounded_time=time.monotonic()-t;need(concurrent_ids==[x['relevant']for x in f['questions'][:2]],'Bounded concurrent exact retrieval');owner.verify()
 profile=dict(cold_owner_seconds=cold,query_seconds=timings,bounded_two_worker_serialized_seconds=bounded_time,unique_evidence_pins=len(owner._pins),records=len(rows),verification_skipped=False,cache_equivalence_claimed=False,analysis='Every query checks code, callable, rows, policy, manifest and all unique evidence pins before and after ranking. Existing pin deduplication is retained. No unsafe filesystem hash cache or digest reuse is introduced.')
 # Concrete mutation-restoration hostile on the actual in-memory current owner.
 original=copy.deepcopy(owner._records[0]);owner._records[0]['statement']+=' mutation'
 try:owner.verify()
 except ValueError as e:first=str(e)
 else:raise ValueError('Changed record accepted')
 owner._records[0]=original
 try:owner.verify()
 except ValueError as e:restored=str(e)
 else:raise ValueError('Restored owner revived')
 owner.close();save('relevance/verifier-profile-v1.json',dict(schema='Theory402VerifierProfile-v1',status='PASS',profile=profile,row_mutation_rejected=first,restoration_permanently_rejected=restored,posting_index='This qualified written owner has no posting cache; Source immutable backend remains a distinct unresolved profiling receiver.',automatic_promotions=0))
 summary={}
 for split in ('calibration','holdout','all'):
  selected=[x for x in results if split=='all'or x['split']==split];summary[split]={mode:dict(queries=len(selected),hit_at4=sum(x['methods'][mode]['hit_at4']for x in selected),mrr=sum(x['methods'][mode]['reciprocal_rank']for x in selected)/len(selected))for mode in ('full-overlap','current-weighted','bm25','exact-address')}
 save('relevance/evaluation-v1.json',dict(schema='Theory402RelevanceEvaluation-v1',status='PASS',freeze=pin(D/'relevance/question-method-freeze-v1.json'),results=results,summary=summary,all_guards_and_full_questions_preserved=True,no_tuning=True,automatic_promotions=0,native_checker_calls=0,independent_mathematical_generalization=False,lineage_family_count=10,training_effective_sample_size=0,default_backend_changed=False,scope='Ten known relevant predecessor labels, six prospectively held out from calibration; no fitted ranking. Exact addressing is a known-address control, not fair natural-language discovery baseline.'))
 print('PASS',json.dumps(summary),flush=True)
if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
