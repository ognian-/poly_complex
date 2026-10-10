from pathlib import Path
import json,hashlib,subprocess,copy
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,d):
 b=(json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode();assert len(b)<100_000_000
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.open('xb').write(b);return pin(p)
base=read('theory374-baseline.json');assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==base['repository_commit']
assert pin(base['complete_inherited_scope']['path'])==base['complete_inherited_scope']
sealpath='campaign-code/theory374/blind/seal-v1.json';seal=read(sealpath)
assert pin(sealpath)['sha256']=='fb16eba6c8ca7fe8d1acabce1aeb5e7b504398137958778c0f5f32feee5c8e8c'
assert all(pin(x['path'])==x for x in seal['files'])
a=read('campaign-code/theory374/blind/advisory-v1.json');assert len(a['clients'])==4 and a['all15_hard_gates_remain_open']
bp=pin('theory374-baseline.json');scopepath=base['complete_inherited_scope']['path'];s=read(scopepath)
original=copy.deepcopy(s['questions'])
s['historical_operational_metadata_from374_opening']={k:copy.deepcopy(s.get(k)) for k in ['scope_id','campaign_index','execution_status','primary_frontier','current_manual','current_search_configuration']}
s.update(scope_id='theory374-complete-frontier-v1',campaign_index=374,baseline=bp,execution_status='Opening; mathematics and publication pending',successor_opened=True,current_manual=base['current_manual'],current_search_configuration=base['current_configuration'],inherited_complete_successor=base['complete_inherited_scope'],operative_view=base['operative_view'],complete_scope_rule='All63 original parents,464 operative facets/1838 bindings,4771 complete historical contexts and46 literal source actions retained. Ten completed local bindings remain inputs.',primary_frontier=pin('campaign-code/theory374/root/mathematical-scope-v1.md'))
assert s['questions']==original
sp=freeze('campaign-code/theory374/execution-scope-v1.json',s)
ap=freeze('campaign-code/theory374/blind/root-adjudication-v1.json',dict(schema='Theory374BlindRootAdjudication-v1',adjudicated_by='root',seal=pin(sealpath),all131pins_verified=True,all_four_clients_received_bounded_sentinel=True,written_queries_completed=19,native_selectors_completed=11,native_selectors_explicitly_untested=8,completed_owner_initializations=3,cancelled_owner_initializations=2,native_checker_calls=0,native_execution=False,automatic_promotions=0,hard_discharge_count=0,conclusion='No typed trigger under these exact empty-input bounds. No negative statement about eight untested native selectors or arbitrary mathematical constructions.',reopening='A supplied same-receiver producer or exact local certificate justifies a conditioned attack.'))
bundle=read('campaign-code/theory374/continuity-prep/generated/bundle-v1.json')
assert bundle['execution_scope'] is None
ep=freeze('campaign-code/theory374/root/inventory-execution-adoption-v1.json',dict(schema='Theory374InventoryExecutionAdoption-v1',bundle=pin('campaign-code/theory374/continuity-prep/generated/bundle-v1.json'),engineering_seal=pin('campaign-code/theory374/continuity-prep/engineering-delivery-seal-v1.json'),execution_scope=sp,predecessor_scope=base['complete_inherited_scope'],all_execution_questions_equal_predecessor=True,root_adopted_question_addresses=True,engineering_draft_remains_frozen_and_advisory=True,authority='Address reconstruction only; no mathematical attempt or completion.'))
progress=read('theory372-375-progress-v6.json');progress.update(schema='FourConsecutiveCampaignProgress-v7',previous_progress=pin('theory372-375-progress-v6.json'),current_campaign=374,baseline=bp,complete_execution_scope=sp,status='Theory372-373 actual-clean-closed;374 opening;375 unopened;goal active')
progress['campaigns'][2].update(opened=True,closed=False);pp=freeze('theory372-375-progress-v7.json',progress)
mp=freeze('discovery-frontier/manifest-v26.json',dict(schema='ResearchFrontierManifest-v26',campaign='Theory374',status='opening; publication pending',parent_manifest=pin('discovery-frontier/manifest-v25.json'),baseline=bp,scope=sp,event_prefix=base['ledger_prefix'],event_count=1283,questions=78,closed=15,pending=63,operative_facets=464,operative_bindings=1838,full_context_occurrences=4771,pending_source_followups=46,blind_adjudication=ap,inventory_execution_adoption=ep,automatic_promotions=0,complete_campaign_claimed=False))
p=read('research-frontier-current.json');freeze('campaign-code/theory374/predecessor-frontier-pointer-v1.json',p)
p.update(active_campaign=374,active_campaign_status='opening',active_baseline=bp,active_execution_scope=sp,commitment_scope=sp,frontier_manifest=mp,four_campaign_progress=pp,current_blind_adjudication=ap,status='Theory372-373 closed clean;374 opening;375 unopened;goal active',next_campaign_opened=False,goal_complete=False)
(R/'research-frontier-current.json').write_text(json.dumps(p,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(execution=sp,blind=ap,progress=pp)))
