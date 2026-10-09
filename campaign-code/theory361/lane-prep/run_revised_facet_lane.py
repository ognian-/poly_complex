"""Execute explicit bounded facet requests without replaying successful profiles."""
import argparse
import json
import shlex
import sys
from pathlib import Path
from datetime import datetime, timezone
from run_active_lanes import ROOT, Writer, read, pin, require, verify_ready, metadata
sys.path.insert(0,str(ROOT/'apoly'))

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--ready-freeze',required=True);p.add_argument('--proposals',required=True)
 p.add_argument('--run-id',required=True);a=p.parse_args()
 freeze=read(a.ready_freeze);config,_=verify_ready(freeze)
 proposals=read(a.proposals);facets=read(config['current_root_adjudication'])['new_parent_attached_facets']
 assert len(proposals['facets'])==len(facets)==33
 by={x['facet_id']:x for x in proposals['facets']};assert set(by)=={f['facet_id']for f in facets}
 assert len({by[f['facet_id']]['query']for f in facets})==33
 for f in facets:
  q=by[f['facet_id']];assert q['raw_facet']==f
  assert 0<len(q['query'])<=4096
  assert 0<len(set(t.casefold()for t in shlex.split(q['query'])if t))<=32
 out=Writer(a.run_id)
 out.write('freeze.json',dict(schema='Theory361RevisedFacetLaneFreeze-v1',
  actual_config=pin(freeze['config']),ready=pin(a.ready_freeze),proposals=pin(a.proposals),
  runner=pin(str(Path(__file__).relative_to(ROOT))),
  full_root_adjudication=pin(config['current_root_adjudication']),
  started_utc=datetime.now(timezone.utc).isoformat(),
  current_only_bounded_requests=True,original_full_facets_unchanged=True,
  native_constructor_replays=0,automatic_promotions=0))
 from theory361_live_search_current import AtlasObjectBoundSearch
 live=AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
 receipts=[]
 try:
  live.verify()
  for f in facets:
   q=by[f['facet_id']];result=live.source.query(q['query'],limit=4)
   require(result['question']==q['query'],'literal request changed')
   require(result['automatic_promotions']==result['literature_candidates']['native_checker_calls']==result['current_manual_receiver_bindings']['native_checker_calls']==0,'query constructed/promoted')
   raw=out.write('facets/'+f['facet_id']+'.json.gz',dict(full_root_facet=f,
    full_guarded_question_and_remaining_obligation=q['raw_facet'].get('remaining_obligation'),
    explicit_prospective_request=q,actual_source_query=result),raw=True)
   receipts.append(dict(facet_id=f['facet_id'],parents=f['parents'],watch_inputs=f.get('watch_inputs',[]),
    question=q['query'],raw=raw,native_checker_calls=0,
    full_original_facet_and_guards_retained=True,
    literal_request_is_not_exact_parent_context=True,
    atlas_disposition='Actual guarded receiver/source investigation; completed local operands are inputs and all full-parent residuals persist',
    first_origin_discovery_claimed=False,broader_parents_closed=False))
   print('PASS explicit current facet '+f['facet_id'],flush=True)
  out.write('postchange-facet-probes.json',dict(schema='Theory361ExplicitPostChangeFacetProbes-v2',
   root_facet_manifest=pin(config['current_root_adjudication']),prospective_requests=pin(a.proposals),
   facets=receipts,facet_count=33,parent_incidences=sum(len(f['parents'])for f in facets),
   all_current_facets_probed=True,native_checker_calls=0,automatic_promotions=0,
   generated_companion_receipts_are_training_labels=False,first_origin_discovery_claimed=False,
   repair_boundary='Explicit topic-specific bounded lexical requests preserve full structured questions. No implicit stringification/truncation, no receiver or source-verifier change.',
   no_path_boundary='Current361 admitted view, explicit requests, top4 perarm, zero constructors; new producer/receiver/guard/source reopens.'))
  metadata(live,config,freeze,out);live.verify()
 finally:live.close()
 verify_ready(freeze)
 out.write('completion.json',dict(schema='Theory361RevisedFacetMetadataCompletion-v1',status='PASS',
  lane='revised-facets-metadata',receipts=list(out.refs),automatic_promotions=0,
  constructor_replays=0,authority='Actual source/metadata runtime evidence; rootsoleadmission'))
 print('PASS 33facet/146attachment topic-specific current probes and current metadata')

if __name__=='__main__':main()
