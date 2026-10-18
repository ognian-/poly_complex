"""Bounded exact-output review of the admitted closure delta and current successor pointers."""
from pathlib import Path
from hashlib import sha256
import argparse,json
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent

def need(value,message):
 if not value:raise ValueError(message)
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(ref):
 need(pin(ref['path'])==ref,'Changed pinned input: '+ref['path'])
 return json.loads((ROOT/ref['path']).read_bytes())
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--stage',required=True);parser.add_argument('--installed',action='store_true');args=parser.parse_args()
 stagepin=pin(args.stage);stage=checked(stagepin);admission=checked(stage['root_admission'])
 need(admission['root_adjudicated']is True and admission['adjudicated_by']=='root','Root admission required')
 need(stage['implementation']==admission['implementation']==pin('campaign-code/theory432/publication-engineering/close_segmented_v2.py'),'Reviewed V2 helper')
 scope=checked(admission['opening_scope']);assembly=checked(admission['continuity_assembly'])
 need(stage['base_manifest']==scope['opening_prefix']['manifest'],'Exact opening manifest')
 base=checked(stage['base_manifest']);dest={};total_bytes=0
 for row in stage['outputs']:
  p=row['staged'];need(pin(p['path'])==p,'Staged output changed')
  need(dict(path=row['destination'],bytes=p['bytes'],sha256=p['sha256'])==row['expected'],'Expected destination differs')
  if args.installed:need(pin(row['destination'])==row['expected'],'Actual installed bytes differ')
  need(row['destination']not in dest,'Duplicate destination');dest[row['destination']]=row;total_bytes+=p['bytes']
 def output(path):return json.loads((ROOT/dest[path]['staged']['path']).read_bytes())
 closing=output(stage['closing_manifest']['path'])
 need(dest[stage['closing_manifest']['path']]['expected']==stage['closing_manifest'],'Closing manifest output pin')
 need(closing['parent_manifest']==stage['base_manifest']and closing['segments'][:-1]==base['segments'],'Historical segment descriptors preserved exactly')
 need(closing['logical']['events']==scope['opening_event_count']+64==5095,'Exact 64-event append')
 suffix=closing['segments'][-1];raw=(ROOT/dest[suffix['path']]['staged']['path']).read_bytes()
 need(sha256(raw).hexdigest()==stage['suffix_sha256']==suffix['sha256'],'Exact suffix digest')
 events=[json.loads(x)for x in raw.splitlines()]
 need(len(events)==64 and events[0]['event']=='change'and all(x['event']=='attempt'for x in events[1:]),'One change plus 63 attempts')
 need([x['sequence']for x in events]==list(range(5032,5096)),'Consecutive event sequence')
 attempts=events[1:];parents=scope['carried_commitment_ids']
 need(len({x['commitment_id']for x in attempts})==63 and set(x['commitment_id']for x in attempts)==set(parents),'Exact 63 parent set')
 for event in attempts:
  need(event['outcome']=='partial'and event['full_parent_closed']is False and event['result']['original_completion_test_not_closed']is True and event['automatic_promotions']==0,'Original parent remains pending')
 need(sum(x['result']['complete_receiver_passes']for x in attempts)==2272,'2272 exact receiver passes')
 successor=output(stage['successor']['path']);conservation=output(stage['conservation']['path'])
 need(successor['successor_opened']is False and successor['campaign_opened']is False and successor['goal_complete']is False,'Successor remains unopened; goal not completed')
 need(successor['opening_event_count']==5095 and successor['opening_prefix']['manifest']==stage['closing_manifest'],'Successor logical opening pin')
 exact={'current_manual':'new_manual','current_search_configuration':'new_configuration','current_accepted_discovery_backlog':'current_discovery_backlog','current_source_context':'current_source_context','theory432_root_input_versions':'root_input_versions','current_input_authority_qualification':'root_continuity_admission','completed_scoped_operand_metadata':'current_completed_scoped_operands'}
 for target,source in exact.items():need(successor[target]==admission[source],'Successor exact pointer: '+target)
 need(successor['complete_theory432_record_catalog']==[admission['current_written_records']],'Preserved installed mathematical catalogue')
 need(admission['current_written_records']['path']=='atlas-deltas/theory432/reviewed-records-v1.json','Historical v1 records retained')
 need(successor['complete_current_inputs']['root_input_versions']==admission['root_input_versions'],'Current input-version pointer')
 need(successor['complete_current_inputs']['new_discovery_handoff']==assembly['outputs']['complete-discovery-handoff'],'Complete current discovery pointer')
 need(successor['counts']==successor['actual_final_successor_counts']==assembly['counts'],'Exact current successor counts')
 counts=successor['counts']
 for key,value in dict(current_discoveries=1580,current_discovery_consumer_pairs=9779,active_pending_questions=1577,active_pending_question_consumers=9771,completed_scoped_questions=3,completed_question_consumers=8,current_records=37,qualifications=1064,parents=63,pending_bindings=2272,tests=89,current_source_identities=264,current_source_consumer_pairs=2183).items():need(counts[key]==value,'Current count: '+key)
 handoff=checked(assembly['outputs']['complete-discovery-handoff'])
 need(len(handoff['questions'])==1580 and handoff['current_consumer_pairs']==9779 and sum(len(q['tests'])for q in handoff['questions'])==9779,'Materialized complete question-consumer counts')
 cfg=checked(admission['new_configuration']);qual=checked(cfg['reviewed_frontier']['current_receiver_qualifications']);decision=checked(cfg['receiver_metadata_correction'])
 need(successor['current_qualified_record_manifest']==cfg['reviewed_frontier']['current_receiver_qualifications'],'Public historical-hash bridge in successor')
 byid={r['record_id']:r for r in qual['qualifications']}
 need(byid['t432-geometry-theta']['current_actual_receiver']==decision['corrected_actual_receiver'],'Exact corrected theta receiver')
 need(decision['guard']in byid['t432-geometry-theta']['current_guards']and decision['guard']in byid['t432-analytic-cm']['current_guards'],'Distinct theta/DGR guard carried')
 need(conservation['opening_events']==5031 and conservation['closing_events']==5095 and conservation['partial_attempts']==63 and conservation['new_whole_binding_closures']==0,'Conservation delta')
 need(conservation['legacy_immutable']=={k:base['segments'][0][k]for k in ['path','bytes','sha256']},'Historical monolithic evidence reference unchanged')
 need((ROOT/'search-current.json').read_bytes()==(ROOT/admission['new_configuration']['path']).read_bytes(),'Current config alias remains admitted')
 need((ROOT/'search-manual.md').read_bytes()==(ROOT/admission['new_manual']['path']).read_bytes(),'Current manual alias remains admitted')
 if args.installed:need((ROOT/'discovery-frontier/commitments-current-v1.json').read_bytes()==stage['new_alias'].encode(),'Actual closing ledger alias')
 else:need(checked(pin('discovery-frontier/commitments-current-v1.json'))['manifest']==stage['base_manifest'],'Stage review precedes canonical closure install')
 need(pin(args.stage)==stagepin,'Stage stable')
 result=dict(schema='Theory432BoundedClosureDeltaReview-v1',status='PASS',advisory=True,installed=args.installed,stage=stagepin,root_admission=stage['root_admission'],implementation=pin(__file__),output_count=len(dest),output_bytes_checked=total_bytes,events_added=64,partial_attempts=63,current_questions=1580,current_consumers=9779,historical_segment_descriptors_unchanged=True,current_theta_DGR_guard_checked=True,current_v2_metadata_pointers_checked=True,historical_mathematical_catalogue_preserved=True,whole_registry_or_ledger_replayed=False,authority_mutated=False,automatic_promotions=0)
 path=OWN/('closure-installed-review-v1.json'if args.installed else'closure-stage-review-v1.json')
 need(not path.exists(),'Immutable review output already exists');path.write_text(json.dumps(result,sort_keys=True,ensure_ascii=False,indent=2)+'\n');print(json.dumps(pin(path)))
if __name__=='__main__':main()
