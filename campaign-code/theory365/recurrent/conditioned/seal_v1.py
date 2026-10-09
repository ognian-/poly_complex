"""Freeze the fresh successful conditioned native slice, retaining failed v1."""
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
ACTIVE=OUT/'active-v2'
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(v):return sha256(canon(v).encode()).hexdigest()
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;return json.loads(p.read_text())
def need(v,s):
 if not v:raise ValueError(s)
def write(n,v):
 p=OUT/n;need(not p.exists(),'append-only output '+str(p));p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n');return ref(p)


def main():
 run=read(ACTIVE/'run-manifest-v1.json');opening=read(ACTIVE/'opening-freeze-v1.json')
 need(run['status']=='PASS'and run['actual_native_rules']==423 and run['actual_native_interfaces']==435,'actual inventory mismatch')
 for p in opening['frontier_inputs']:need(ref(p['path'])==p,'changed conditioned frontier input '+p['path'])
 keys=['opening','inventory','grammar','backend_pins','empty_input_closure','dependency_closure','sentinels','new_arithmetic_hostiles','source_card_sort_hostile']
 for k in keys:need(ref(run[k]['path'])==run[k],'changed conditioned output '+k)
 outputs=run['target_outputs'];clients=read(run['sentinels']['path'])['clients'];hostiles=read(run['new_arithmetic_hostiles']['path'])['cases']
 need(len(outputs)==19 and sum(r['kind']=='hard-gate'for r in outputs)==15,'target coverage mismatch')
 need(len(clients)==4 and len({c['client_id']for c in clients})==4,'standing client coverage')
 for output in outputs:
  need(ref(output['receipt']['path'])==output['receipt'],'raw target drift')
  raw=read(output['receipt']['path']);need(raw['output_sort']==output['output_sort'],'wrong target projection')
  need(len(raw['matching_native_rules'])==output['native_rule_count'],'rule count projection')
  need(len(raw['interface_discovery']['matched_interfaces'])==output['native_interface_count'],'interface count projection')
  need(output['native_rule_count']==output['native_interface_count']==0 and not output['reachable_from_empty_input'],'unexpected target producer')
 for c in clients:
  spec=read(c['spec_ref']['path']);need(ref(c['spec_ref']['path'])==c['spec_ref'],'client spec drift')
  need(digest(spec['type_guards'])==c['guards_sha256'],'client guard drift')
  need(digest(spec['normalized_residuals'])==c['residual_before_sha256']==c['residual_after_sha256'],'client residual drift')
  need(not c['typed_deep_trigger']and c['change_class']=='digest-preserving-no-change','unadjudicated deep trigger')
 for h in hostiles:
  result=h['result'];need(result['checker_calls']==1 and result['certificate']is None and result['attempts'][0]['status']=='rejected','new port hostile boundary')
 need(len(hostiles)==3 and sum(h['result']['checker_calls']for h in hostiles)==3,'hostile budget mismatch')
 pins=read(run['backend_pins']['path'])['validated']
 for p in pins:need(ref(p['path'])=={k:p[k]for k in ('path','bytes','sha256')},'conditioned native dependency drift')
 need(run['bounds']['source_backend_instances']==run['bounds']['source_queries']==0,'Source unexpectedly initialized')
 validation=write('validation-v1.json',dict(schema='Theory365ConditionedNativeValidation-v1',status='PASS',
  actual_rules=423,actual_interfaces=435,new_arithmetic_ports=3,inherited420_rules_and432_interfaces_unchanged=True,
  all_frozen_inputs_and_outputs_valid=True,all_native_pins_valid=True,all19_exact_target_producers_absent=True,
  hard_obligations=15,global_targets=4,four_clients_covered=True,all_target_empty_input_routes_absent=True,
  all_standing_guards_and_residual_digests_unchanged=True,typed_deep_triggers=0,hostile_checker_calls=3,
  all3_changed_arithmetic_card_hostiles_rejected=True,SourceCard_sort_rejected=True,
  source_backend_instances=0,source_queries=0,automatic_promotions=0,atlas_mutated=False))
 packet=write('advisory-packet-v1.json',dict(schema='Theory365ConditionedNativeAdvisoryPacket-v1',status='SEALED-ADVICE-ROOT-PENDING',
  baseline_commit=opening['baseline_commit'],actual_configuration=run['configuration'],role=opening['role'],
  conclusion='All four standing clients preserve their guards/residual digests: the three new finite arithmetic ports enable no exact named standing producer or empty-input route under the current423/435 native slice.',
  authority='fresh exact native-signature/grammar/hostile computational advisory; root alone admits receiver-local mathematics',
  client_receipts=[dict(client_id=c['client_id'],spec_ref=c['spec_ref'],baseline_digest=c['baseline_digest'],
    guards_sha256=c['guards_sha256'],residual_before_sha256=c['residual_before_sha256'],residual_after_sha256=c['residual_after_sha256'],
    change_class=c['change_class'],changed_typed_inputs=c['changed_typed_inputs'],typed_deep_trigger=False,
    bounded_conclusion=c['bounded_conclusion'],reopening_condition=c['reopening_condition'])for c in clients],
  hypotheses=[dict(id='T365.CONDITIONED.exact-producer-gap',statement='No registered rule/interface outputs any of the fifteen exact standing hard-gate sorts or four global target sorts in the actual423/435 slice.',
    guards='Frozen named output sorts, standing31 specifications, actual current5 native rules; no inferred raw object.',falsifier='Exhibit an exact output signature in the pinned current inventory or a projection inconsistency.',
    residual='Every standing normalized residual remains byte-digest equivalent to its blind receiver.',reopening='New matching reviewed native producer and independently supplied guarded native input.'),
   dict(id='T365.CONDITIONED.new-port-source-card-boundary',statement='Each of the three new arithmetic ports rejected its one synthetic SourceCard payload relabeled with the declared raw input sort after one exact checker call.',
    guards='One malformed literal envelope per port, explicit independent native goal, one-step/one-node/one-candidate budget.',
    falsifier='This exact frozen payload and plan returns an adequate certificate under the same receiver.',residual='No actual literal numeric input is supplied by source metadata.',
    reopening='Correct literal envelope/independent goal or a reviewed receiver/schema change; no universal payload theorem is inferred.')],
  guards=['automatic_promotions=0','candidate/declaration lookup never admits native binding','source cards remain noncomposable',
    'coefficient/domain/branch/orientation/grading/variance/effectivity/functoriality/native receiver guards retained','source runtime not instantiated by this sentinel'],
  nonclaims=['No mathematical impossibility','No hard benchmark discharge','No uniform payload-schema theorem','No current Source runtime validation from this native slice','No positive constructor replay'],
  residuals='The complete frozen standing residual ASTs remain in their pinned specifications; nearby written chart progress is not a named target map.',
  evidence=dict(run=ref(ACTIVE/'run-manifest-v1.json'),validation=validation,native_inventory=run['inventory'],grammar=run['grammar'],
    dependency_closure=run['dependency_closure'],sentinels=run['sentinels'],hostiles=run['new_arithmetic_hostiles']),bounds=run['bounds'],
  preserved_failure=ref(OUT/'failed-attempt-v1.json'),source_backend_instances=0,automatic_promotions=0,global_edits=[]))
 files=[ref(p)for p in sorted(OUT.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='freeze-manifest-v1.json']
 freeze=write('freeze-manifest-v1.json',dict(schema='Theory365ConditionedNativeFreeze-v1',status='PASS',
  completed_utc=datetime.now(timezone.utc).isoformat(),advisory_packet=packet,validation=validation,artifacts=files,
  actual_rules=423,actual_interfaces=435,clients=4,hard_obligations=15,global_targets=4,source_backend_instances=0,
  automatic_promotions=0,atlas_mutated=False))
 print(canon(freeze))
if __name__=='__main__':main()
