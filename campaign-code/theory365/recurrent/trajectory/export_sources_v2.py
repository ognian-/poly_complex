"""Lossless references for actually executed prospective168; no query replay."""
from pathlib import Path
from hashlib import sha256
import gzip,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
PRE='campaign-code/theory365/discovery-prep/runs/prospective-v1/receipt.json'
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
def digest(v):return sha256(canon(v).encode()).hexdigest()
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=ROOT/p;raw=p.read_bytes();return json.loads(gzip.decompress(raw)if p.suffix=='.gz'else raw)
def need(v,s):
 if not v:raise ValueError(s)
def write(n,v):
 p=OUT/n;need(not p.exists(),'append-only output '+n);p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n');return ref(p)
def main():
 receipt=read(PRE);need(receipt['status']=='PASS'and receipt['request_count']==receipt['new_public_source_calls']==168,'complete actual168 receipt required')
 portfolio=read(receipt['portfolio']['path']);freeze=read(receipt['freeze']['path'])
 for p in (receipt['portfolio'],receipt['freeze'],freeze['current_configuration'],freeze['current_manual']):
  need(ref(p['path'])=={k:p[k]for k in ('path','bytes','sha256')},'source frozen input drift')
 proposals={p['request_id']:p for p in portfolio['requests']}
 need(len(proposals)==168 and {r['request_id']for r in receipt['requests']}==set(proposals),'actual/frozen request set mismatch')
 cfg=read(freeze['current_configuration']['path']);baseline=read('theory365-baseline.json');records=[];groups={}
 for row in receipt['requests']:
  rawref={k:row['raw'][k]for k in ('path','bytes','sha256')};need(ref(rawref['path'])==rawref,'raw source output changed')
  need(ref(row['query_receipt']['path'])==row['query_receipt'],'raw query receipt changed')
  raw=read(rawref['path']);p=raw['frozen_proposal'];output=raw['actual_query']
  need(p==proposals[row['request_id']]and digest(p)==row['frozen_proposal_sha256'],'frozen proposal projection mismatch')
  need(raw['automatic_promotions']==output['automatic_promotions']==0,'Source automatic promotion')
  parents=p['target_parent_ids'];family='question-parent-set:'+digest(sorted(parents))
  action=dict(op='captured-guarded-source-retrieval',question=p['query'],limit_per_arm=p['limit_per_arm'],explicit_intent=p['explicit_intent_arguments'])
  context=dict(campaign=365,frozen_commit=baseline['repository_commit'],atlas=baseline['atlas'],grammar=baseline['grammar'],
   coordinates=baseline['coordinates'],benchmark=ref('benchmark-clients/manifest.json'),environment=ref(__file__),
   actual_backend=cfg['backend'],visible_slice='Actual frozen pre365 Source query execution; source cards nonexecutable')
  debt=dict(op='unsupplied-receiver-map',parent_set=sorted(parents))
  before=dict(**context,current_ast={'op':'frozen-full-context-source-question'},retained_guards={'native_checker_budget':0,'source_card_executable':False},
   residual_ast=debt,native_realization_debt=debt,remaining_checker_budget=0,derivation_digest=digest(p))
  feedback=dict(status=raw['status'],actual_output=rawref,output_canonical_sha256=digest(output),query_receipt=row['query_receipt'],
   native_checker_calls=0,source_branch_captured=True,full_context=raw['full_context'],automatic_promotions=0)
  after=dict(before,current_ast=action,feedback_digest=digest(feedback))
  tid=digest(dict(origin='actual-pre365-source',request_id=row['request_id'],action=action))
  records.append(dict(schema='AtlasTrajectory-v1',trajectory_id=tid,**context,origin_class='actual-captured-source-prospective',
   mathematical_family=family,parent_families=parents,source_sort='FrozenGuardedQuestion',target_sort='SourcePortfolio',
   initial_interfaces={'source':'FrozenGuardedQuestion','target':'SourcePortfolio'},canonical_construction_ast=action,
   dependency_partial_order={'nodes':['frozen-context','source-question','captured-source-output'],'edges':[['frozen-context','source-question'],['source-question','captured-source-output']]},
   steps=[dict(state_before=before,state_before_sha256=digest(before),action=action,checker_request={'kind':'captured Source query; no replay','budget':0},
    feedback=feedback,state_after=after,state_after_sha256=digest(after))],terminal_class='conditional',authority_before='guarded question',
   authority_after='Captured source-scoped evidence only; no mathematical truth/negative label',provenance={'frozen_proposal':p,'actual_output':rawref,'execution_receipt':ref(PRE)},
   full_context=p['full_context'],blindness=False,retrieval=True,model=None,decoding_budget={'source_limit_per_arm':p['limit_per_arm'],'native_checker_calls':0},
   manual_decision=False,training_eligible=False,companion_independent_sample_increment=0,automatic_promotions=0,
   reopening_conditions=['changed source visibility or guarded producer','changed receiver','changed declared intent/budget']))
  groups.setdefault(family,[]).append(tid)
 need(len({r['trajectory_id']for r in records})==168,'source trajectory ID collision')
 p=OUT/'canonical-source-trajectories-v1.jsonl';need(not p.exists(),'source dataset exists');p.write_text(''.join(canon(r)+'\n'for r in records))
 manifest=write('source-export-manifest-v1.json',dict(schema='Theory365ActualSourceTrajectoryExport-v1',status='PASS',actual_source_events=168,
   new_source_queries=0,source_queries_replayed=0,source_backend_instances=0,native_checker_calls=0,dataset=ref(p),
   frozen_portfolio=receipt['portfolio'],execution_receipt=ref(PRE),execution_freeze=receipt['freeze'],
   parent_set_retrieval_groups=groups,parent_set_groups_are_not_independent_training_families=True,
   effective_independent_training_samples=0,training_performed=False,automatic_promotions=0))
 print(canon(manifest))
if __name__=='__main__':main()
