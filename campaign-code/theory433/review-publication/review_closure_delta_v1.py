"""Bounded exact-byte staged/installed closure review; no old mathematics replay."""
from pathlib import Path
from hashlib import sha256
import json,sys
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def checked(p):assert pin(p['path'])==p;return read(p['path'])
def main():
 installed='--installed'in sys.argv;stagepath='campaign-code/theory433/publication-engineering/closure-stage-v1.json';stage=read(stagepath);admission=checked(stage['root_admission'])
 for p in [stage['implementation'],*stage['dependencies'],*stage['inputs']]:assert pin(p['path'])==p
 outputs={r['destination']:r for r in stage['outputs']};assert len(outputs)==len(stage['outputs'])==7
 for dest,r in outputs.items():
  p=pin(r['staged']['path']);assert p==r['staged']and dict(p,path=dest)==r['expected']
  if installed:assert pin(dest)==r['expected']
 def staged(dest):return read(outputs[dest]['staged']['path'])
 old=checked(stage['base_manifest']);new=staged(stage['closing_manifest']['path'])
 assert new['parent_manifest']==stage['base_manifest']and new['version']==19 and old['version']==18
 assert new['segments'][:-1]==old['segments']and len(new['segments'])==len(old['segments'])+1
 segment=new['segments'][-1];assert segment['first_sequence']==5097 and segment['last_sequence']==5160 and segment['events']==64
 raw=(ROOT/outputs[segment['path']]['staged']['path']).read_bytes();assert sha256(raw).hexdigest()==stage['suffix_sha256']==segment['sha256']
 assert new['logical']['events']==old['logical']['events']+64==5160 and new['logical']['bytes']==old['logical']['bytes']+len(raw)
 events=[json.loads(x)for x in raw.splitlines()];assert [e['sequence']for e in events]==list(range(5097,5161))
 assert events[0]['event']=='change'and all(e['event']=='attempt'and e['outcome']=='partial'and not e['full_parent_closed']and e['automatic_promotions']==0 for e in events[1:])
 scope=staged('planning/after-theory433/scope-v1.json');opening=checked(admission['opening_scope']);parents=set(opening['carried_commitment_ids'])
 assert len(parents)==63 and {e['commitment_id']for e in events[1:]}==parents and set(scope['carried_commitment_ids'])==parents
 assert stage['official_predicates']['status']=='PASS'and stage['official_predicates']['attempted']==63 and set(stage['official_predicates']['pending'])==parents
 assert scope['campaign']=='Theory434'and not scope['campaign_opened']and not scope['successor_opened']and scope['successor_requires_new_authorization']
 assert scope['remaining_authorized_campaigns']==[]and scope['completed_campaigns_in_batch']==[428,429,430,431,432,433]
 assert not scope['goal_complete']and scope['enclosing_goal_still_active']and scope['enclosing_goal_completion_requires_aggregate_review']and scope['enclosing_goal_completion_requires_verified_clean_remote']
 assert scope['current_search_configuration']==admission['new_configuration']and scope['current_manual']==admission['new_manual']
 assert scope['completed_scoped_operand_metadata']==admission['current_completed_scoped_operands']
 assert scope['mandatory_successor_addenda']==admission['successor_addenda']and scope['mandatory_successor_addenda_must_be_materialized']
 assert scope['mandatory_successor_addenda'][:-1]==opening['mandatory_successor_addenda']
 followup=checked(scope['mandatory_successor_addenda'][-1]);assert followup['mandatory']and followup['status']=='PENDING-CANDIDATE-INTEGRATION'and len(followup['questions'])==3
 assert set(followup['parents'])<=parents and followup['whole_parent_closures']==0 and followup['automatic_promotions']==0
 assert all(q['status'].startswith('pending')and q['parent_closure']is False for q in followup['questions'])
 counts=scope['counts'];assert (counts['tests'],counts['pending_bindings'],counts['historical_contexts'],counts['current_discoveries'],counts['current_discovery_consumer_pairs'],counts['current_source_consumer_pairs'])==(89,2272,5353,1625,10189,2259)
 assert counts['completed_scoped_questions']==4 and counts['completed_question_consumers']==9
 executed=staged('campaign-code/theory433/executed-scope-v1.json');assert executed['campaign_scope_achieved']and not executed['goal_complete']
 conservation=staged('campaign-code/theory433/root/continuity-conservation-v1.json');assert pin(conservation['legacy_immutable']['path'])==conservation['legacy_immutable']
 assert conservation['canonical_coverage_predicates']==stage['official_predicates']and conservation['partial_attempts']==63
 if installed:assert (ROOT/'discovery-frontier/commitments-current-v1.json').read_text()==stage['new_alias']
 else:assert sha256((ROOT/'discovery-frontier/commitments-current-v1.json').read_bytes()).hexdigest()==stage['expected_alias_sha256']
 result=dict(schema='Theory433IndependentClosureDeltaReview-v1',status='PASS',installed=installed,stage=pin(stagepath),root_admission=stage['root_admission'],implementation=pin(Path(__file__)),outputs=[r['expected']for r in stage['outputs']],canonical_coverage=stage['official_predicates'],successor=stage['successor'],pending_source_followup=scope['mandatory_successor_addenda'][-1],append_only_ledger=True,old_segments_unchanged=True,legacy_physical_ledger_unchanged=True,unopened434=True,no_goal_completion_inferred=True,automatic_promotions=0,mathematical_or_public_suite_replay=False)
 path=D/('closure-installed-review-v1.json'if installed else'closure-stage-review-v1.json');assert not path.exists();path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(pin(path)))
if __name__=='__main__':main()
