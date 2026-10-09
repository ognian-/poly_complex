"""Root closes recurring proposal-only lane from complete actual current export."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[4];T='campaign-code/theory366/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
cp=T+'postchange/current-v3/receipt.json';current=read(cp)
assert current['status']=='PASS' and current['request_count']==240 and current['uncaptured_branches']==0
ep=T+'recurrent/current-export-v1/current-export-evaluation-v1.json';e=read(ep)
assert e['status']=='PASS_COMPLETE' and e['actual_exported_requests']==240 and e['requests_not_yet_examined']==0
assert e['new_Source_instances']==e['query_replays']==e['native_checker_calls']==e['effective_independent_training_sample_size']==0
assert e['actual_current_Source_instances']==3 and e['completed_prior_instance_queries_retained_without_replay']==207 and e['fresh_current_queries_in_final_instance']==33
prospective=read('theory366-policy-lane.json')
out=dict(prospective,schema='Theory366RootTrajectoryEvaluation-v2',status='PASS',root_adjudicated=True,current_export_required_at_closure=False,current_export=pin(ep),actual_current_watch=pin(cp),preserved_historical_evaluation=pin('theory366-policy-lane.json'),actual_unforced_semantic_visibility=e['unforced_semantic_visibility'],metadata_history_crowding=pin(T+'recurrent/current-export-v1/metadata-history-crowding-advisory-v1.json'),late_directed_topology_route=pin(T+'root/final/moment-poly-directed-route-root-v1.json'),authority='Root accepts complete canonical proposal-only exports, scoped visibility counts, quotient proof-family records, and full followup questions. Ranking is not execution or proof; learned training readiness remains closed.',training_effective_sample_size=0,learned_policy_trained=False,learned_gain_claimed=False,learned_proposals_prove=False,return_conditioned_training=False,reinforcement_training=False,automatic_promotions=0)
write('theory366-policy-lane-v2.json',out)
write(T+'root/final/recurrent-lanes-root-receipt-v1.json',dict(schema='Theory366RootRecurringLanesClosure-v1',status='PASS',root_adjudicated=True,blind=pin(T+'blind/freeze-manifest-v1.json'),conditioned=pin(T+'recurrent/conditioned-halo-advisory-v1.json'),halo=pin('halo-deltas/theory366/manifest.json'),corpus=pin(T+'recurrent/corpus-observatory-advisory-v1.json'),policy=pin('theory366-policy-lane-v2.json'),actual_current=pin(cp),all_four_standing_clients_checked=True,native_registry_unchanged=True,deep_benchmark_triggers=0,training_intentionally_deferred='No independent replayable eligible machine-action families/holdout labels; ESS0. Opaque proof documents and generated companions are not independent training examples.',automatic_promotions=0))
print('PASS root recurring lanes; actual current export240, no replay/training/native promotion')
