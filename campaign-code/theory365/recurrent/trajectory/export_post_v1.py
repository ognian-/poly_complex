"""Complete actual205 postchange branches exported by reference; no Source replay."""
from hashlib import sha256
from pathlib import Path
import gzip,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
RECEIPT='campaign-code/theory365/postchange/receipt.json'
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
def digest(v):return sha256(canon(v).encode()).hexdigest()
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def need(v,s):
 if not v:raise ValueError(s)
def write(n,v):
 p=OUT/n;need(not p.exists(),'append-only output '+n);p.write_text(json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+'\n');return ref(p)


def main():
 receipt=read(RECEIPT)
 need(receipt['status']=='PASS'and receipt['uncaptured_branches']==0,'complete postchange branch receipt required')
 need(receipt['request_count']==receipt['fresh_root_query_calls']==205,'all205 actual root Source branches required')
 need(receipt['actual_backend']=='theory365_live_search_current','actual current5 backend required')
 need(ref(receipt['freeze']['path'])==receipt['freeze'],'postchange freeze drift')
 freeze=read(receipt['freeze']['path']);cfg=read(freeze['configuration']['path'])
 for k in ('configuration','manual','publication','adjudication','scope','runner'):
  need(ref(freeze[k]['path'])==freeze[k],'postchange frozen input drift '+k)
 proposals={q['id']:q for q in freeze['requests']}
 need(len(proposals)==205 and {r['id']for r in receipt['requests']}==set(proposals),'frozen/actual postchange branch set mismatch')
 records=[];groups={};returned=0;rejected=0;parents=0;new=0;external=0
 context=dict(campaign=365,frozen_commit=read('theory365-baseline.json')['repository_commit'],
   **{k:ref(cfg['data'][k])for k in ('atlas','grammar','coordinates')},benchmark=ref('benchmark-clients/manifest.json'),
   environment=ref(__file__),actual_backend=cfg['backend'],visible_slice='Actual complete root current5 postchange Source branches; source cards nonexecutable')
 for row in receipt['requests']:
  rawref=row['raw'];need(ref(rawref['path'])==rawref,'changed postchange raw Source output')
  raw=read(rawref['path']);proposal=raw['request'];output=raw['result'];error=raw['error']
  need(proposal==proposals[row['id']],'postchange proposal projection mismatch')
  need(raw['source_query_branch_captured']is True and row['source_query_branch_captured']is True,'uncaptured postchange Source branch')
  need(row['native_checker_calls']==row['automatic_promotions']==0,'postchange authority boundary')
  status='returned-full-portfolio'if output is not None else'bounded-literal-intent-rejection'
  need(row['status']==status,'postchange status projection mismatch')
  if output is not None:
   need(output['automatic_promotions']==0 and output['current_root_adjudication']=='theory365-commitment-adjudication-v1.json','Source result boundary')
   need(output['literature_candidates']['native_checker_calls']==0,'Source native checker count changed')
   returned+=1
  else:
   need(error and error['reason']in ('declared-intent-not-visible','conflicting-declared-intent'),'unclassified Source rejection')
   rejected+=1
  if proposal.get('exact_original_question'):
   parents+=1
   need(row['exact_context_verified']==1 and len(raw['exact_context']['rows'])==1,'lost exact original parent context')
   need(raw['exact_context']['rows'][0]['commitment_id']==row['id'][7:],'wrong parent direct context')
  new+=proposal['kind']=='new-facet';external+=proposal['kind']=='external-source'
  parent_set=proposal['parents'];family='question-parent-set:'+digest(sorted(parent_set))
  action=dict(op='captured-current-guarded-source-query',question=proposal['query'],limit_per_arm=4,full_branch_retained=True)
  debt=dict(op='unsupplied-receiver-map',parent_set=sorted(parent_set),current_root_adjudication=freeze['adjudication'])
  before=dict(**context,current_ast={'op':'frozen-postchange-full-context-question'},retained_guards={'source_card_executable':False,'native_checker_budget':0},
    residual_ast=debt,native_realization_debt=debt,remaining_checker_budget=0,derivation_digest=digest(proposal))
  feedback=dict(status=status,actual_output=rawref,output_canonical_sha256=digest(output),captured_error=error,
    source_branch_captured=True,native_checker_calls=0,exact_context_reference=dict(manifest=rawref,json_pointer='/exact_context',canonical_sha256=digest(raw['exact_context'])),
    automatic_promotions=0)
  after=dict(before,current_ast=action,feedback_digest=digest(feedback));tid=digest(dict(origin='actual365-postchange-source',request_id=row['id'],action=action))
  records.append(dict(schema='AtlasTrajectory-v1',trajectory_id=tid,**context,origin_class='actual-captured-source-postchange',
    mathematical_family=family,parent_families=parent_set,source_sort='FrozenGuardedQuestion',target_sort='SourcePortfolioOrLiteralIntentGuard',
    initial_interfaces={'source':'FrozenGuardedQuestion','target':'SourcePortfolioOrLiteralIntentGuard'},canonical_construction_ast=action,
    dependency_partial_order={'nodes':['postchange-context','source-query','captured-branch'],'edges':[['postchange-context','source-query'],['source-query','captured-branch']]},
    steps=[dict(state_before=before,state_before_sha256=digest(before),action=action,checker_request={'kind':'captured Source branch; no replay','budget':0},
     feedback=feedback,state_after=after,state_after_sha256=digest(after))],terminal_class='conditional',
    authority_before='guarded question',authority_after='Complete captured source-scoped output or exact literal-intent guard only',
    full_context=proposal['full_context'],provenance={'frozen_proposal':proposal,'actual_output':rawref,'execution_receipt':ref(RECEIPT)},
    source_branch_status=status,full_source_branch_captured=True,blindness=False,retrieval=True,model=None,
    manual_decision=False,training_eligible=False,companion_independent_sample_increment=0,automatic_promotions=0,
    reopening_conditions=['changed source visibility/producer','changed receiver','changed literal declared intent/budget']))
  groups.setdefault(family,[]).append(tid)
 need(parents==63 and new==30 and external==7,'postchange client denominators changed')
 need(returned==receipt['full_source_portfolios']and rejected==receipt['bounded_literal_rejections'],'postchange status denominator mismatch')
 need(len({r['trajectory_id']for r in records})==205,'postchange trajectory identity collision')
 p=OUT/'canonical-postchange-source-trajectories-v1.jsonl';need(not p.exists(),'postchange dataset exists');p.write_text(''.join(canon(r)+'\n'for r in records))
 manifest=write('postchange-source-export-manifest-v1.json',dict(schema='Theory365ActualPostchangeSourceTrajectoryExport-v1',status='PASS',
   actual_source_events=205,returned_full_portfolios=returned,bounded_literal_intent_rejections=rejected,uncaptured_branches=0,
   exact_original_parents=63,new_local_facets=30,external_versions=7,execution_receipt=ref(RECEIPT),execution_freeze=receipt['freeze'],
   dataset=ref(p),parent_set_retrieval_groups=groups,parent_set_groups_are_not_independent_training_families=True,
   new_source_queries=0,source_queries_replayed=0,source_backend_instances=0,native_checker_calls=0,
   effective_independent_training_samples=0,training_performed=False,automatic_promotions=0))
 print(canon(manifest))
if __name__=='__main__':main()
