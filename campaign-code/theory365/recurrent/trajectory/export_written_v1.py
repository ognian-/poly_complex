"""Lossless root-published thirty facet exports; never one sample per facet."""
from hashlib import sha256
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
BOOK='theory365-discovery-candidates-v2.json'
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
def digest(v):return sha256(canon(v).encode()).hexdigest()
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def need(v,s):
 if not v:raise ValueError(s)
def write(n,v):
 p=OUT/n;need(not p.exists(),'append-only output '+n);p.write_text(json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+'\n');return ref(p)
def main():
 book=read(BOOK);cfg=read('theory365-search-current-v1.json')
 need(cfg['backend']=='theory365_live_search_current'and book['automatic_promotions']==0,'actual root publication required')
 facets=book['facets'];need(len(facets)==30,'root thirty-facet denominator required')
 pins=[ref(p)for p in [BOOK,'theory365-publication.json','theory365-main-integration.md','theory365-commitment-adjudication-v1.json',
  'theory365-source-context-manifest-v1.json','theory365-question-context-v1.json',*cfg['data'].values()]]
 context=dict(campaign=365,frozen_commit=read('theory365-baseline.json')['repository_commit'],
  **{k:ref(cfg['data'][k])for k in ('atlas','grammar','coordinates')},benchmark=ref('benchmark-clients/manifest.json'),
  environment=ref(__file__),visible_slice='Root-published written local results; native/input/parent obligations remain explicit')
 records=[];groups={}
 for index,f in enumerate(facets):
  proof=f['root_written_proof'];need(ref(proof['path'])==proof,'root written proof drift')
  group='shared-proof-document:'+proof['sha256'];ast=dict(op='root-recorded-written-local-result',local_result=f['current_local_result'],native_executable=False)
  residual=dict(op='remaining-root-local-operands',operands=f['remaining_operands'],parents=f['parents'])
  before=dict(**context,current_ast={'op':'published-local-receiver-with-imported-premises'},retained_guards=f['guards'],
    residual_ast=residual,native_realization_debt=residual,remaining_checker_budget=0,derivation_digest=digest(f))
  feedback=dict(root_written_proof=proof,root_publication=ref('theory365-publication.json'),root_adjudication=ref('theory365-commitment-adjudication-v1.json'),
    lossless_facet_reference=dict(manifest=ref(BOOK),json_pointer='/facets/'+str(index),record_canonical_sha256=digest(f)),
    exact_root_question_authority=f['authority'],exact_root_status=f['status'],written_proof_replayed=False,native_calls=0,exporter_promotion=False)
  after=dict(before,current_ast=ast,feedback_digest=digest(feedback));tid=digest(dict(index=index,ast=ast,proof=proof['sha256']))
  records.append(dict(schema='AtlasTrajectory-v1',trajectory_id=tid,**context,origin_class='root-published-written-facet-companion',
   mathematical_family=group,facet_id=f['facet_id'],parent_families=f['parents'],source_sort='SuppliedActualReceiverAndImportedFoundations',
   target_sort='RootWrittenLocalResultWithRetainedDebt',initial_interfaces={'source':'SuppliedActualReceiverAndImportedFoundations','target':'RootWrittenLocalResultWithRetainedDebt'},
   canonical_construction_ast=ast,dependency_partial_order={'nodes':['published-receiver','written-local-result','root-adjudication'],'edges':[['published-receiver','written-local-result'],['written-local-result','root-adjudication']]},
   steps=[dict(state_before=before,state_before_sha256=digest(before),action=ast,checker_request={'kind':'root written evidence export; no replay','budget':0},
      feedback=feedback,state_after=after,state_after_sha256=digest(after))],terminal_class='conditional',authority_before='author advice',
   authority_after='Exact root labels retained; exporter grants no authority',blindness=False,retrieval=False,model=None,manual_decision='root labels referenced losslessly',
   training_eligible=False,companion_independent_sample_increment=0,automatic_promotions=0,
   provenance={'root_written_proof':proof,'lossless_facet_reference':feedback['lossless_facet_reference']},
   reopening_conditions=f['remaining_operands']))
  groups.setdefault(group,[]).append(tid)
 for p in pins:need(ref(p['path'])==p,'root publication changed during export')
 p=OUT/'canonical-written-trajectories-v1.jsonl';need(not p.exists(),'written dataset exists');p.write_text(''.join(canon(r)+'\n'for r in records))
 m=write('written-export-manifest-v1.json',dict(schema='Theory365RootWrittenTrajectoryExport-v1',status='PASS',dataset=ref(p),records=30,
   shared_proof_document_groups=groups,proof_document_group_count=len(groups),proof_document_group_is_not_independent_math_family=True,
   pins=pins,broader_parent_closures=0,native_calls=0,written_proof_replays=0,source_queries_replayed=0,
   companion_independent_sample_increment=0,effective_independent_training_samples=0,automatic_promotions=0))
 print(canon(m))
if __name__=='__main__':main()
