"""Close the bounded advisory audit after all runtime receipts exist."""
from hashlib import sha256
from pathlib import Path
import gzip,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def read(name):return json.loads((OUT/name).read_text())
def ref(path):
    p=ROOT/path
    return dict(path=path,sha256=sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
def write(name,value):
    p=OUT/name
    if p.exists():raise ValueError('append-only final advisory packet')
    p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
    return ref(str(p.relative_to(ROOT)))
freeze=read('ready-freeze-v2.json')
for pin in freeze['pins']:
    actual=ref(pin['path'])
    if actual!=pin:raise ValueError('changed frozen runtime input: '+pin['path'])
profiles=read('profiles-receipt.json');hostiles=read('native-hostile-receipt.json')
halo=read('conditioned-halo.json');questions=read('original-questions-receipt.json')
policy=read('current59-policy-receipt.json');mechanism=read('mechanism-receipt.json')
recipes=read('manual-recipes-receipt.json');revision=read('revision-boundary-receipt.json')
assert len(profiles['profiles'])==13 and all(r['status']=='constructed'and r['checker_calls']==1 for r in profiles['profiles'])
assert len(profiles['controls'])==39 and all(r['rejected']for r in profiles['controls'])
assert hostiles['interfaces_tested']==hostiles['source_cards_prevented_construction']==hostiles['wrong_sorts_rejected_before_execution']==10
assert halo['hard_gates']==15 and halo['global_targets']==4 and halo['checker_calls']==0
assert len(questions['source_and_adjudication_queries'])==63 and policy['equal_limit_episodes']==189
assert len(recipes['commands'])==9 and mechanism['contracts']==56
inventory=read('native-inventory.json')
previous_inventory=json.loads((ROOT/'campaign-code/theory359/blind/native-inventory.json').read_text())
new_raw_types=set(inventory['raw_types'])-set(previous_inventory['raw_types'])
assert new_raw_types=={r['input_sort']for r in profiles['profiles']}and len(new_raw_types)==10
manual_native=[]
for command in recipes['commands']:
    if '--execute'in command['argv']:
        result=json.loads(gzip.decompress((ROOT/command['result']['path']).read_bytes()))
        assert result['command']=='native'and result['backend']=='theory359_live_search_current_v2'
        native=result['result']
        assert native['mode']=='explicit-native-execution'
        assert native['result']['status']=='constructed'and native['result']['checker_calls']==1
        assert native['result']['automatic_promotions']==0
        assert native['result']['result']['analysis']['result']['accepted']is True
        manual_native.append(command['result'])
assert len(manual_native)==1
triggers=[c['client_id']for c in halo['clients']if c['typed_inventory_trigger']]
assert not triggers
names=['ready-freeze-v2.json','prospective-runtime-v2-questions.json','profiles-receipt.json','native-hostile-receipt.json',
    'conditioned-halo.json','native-inventory.json','original-questions-receipt.json','current59-policy-receipt.json',
    'mechanism-receipt.json','manual-recipes-receipt.json','revision-boundary-receipt.json',
    'first-runtime-failure.json','first-failure-input-snapshots.json','first-failure-boundary-snapshots.json',
    'projected-frozen-scope-warning-v2.json',
    'projection-warning-root-adjudication.json',
    'runtime_review_v2.py','freeze_ready_v2.py','finalize_runtime_review.py']
evidence=[ref(str((OUT/name).relative_to(ROOT)))for name in names]
raws=[r['raw']for r in profiles['profiles']]+[r['raw']for r in questions['source_and_adjudication_queries']]
raws+=[r['result']for r in recipes['commands']]+[mechanism['round']]
for raw in raws:
    assert ref(raw['path'])['sha256']==raw['sha256']
lexical_slots=sum(r['baseline_interface_slots']for q in policy['comparisons']for r in q['comparisons'])
typed_slots=sum(r['current_interface_slots']for q in policy['comparisons']for r in q['comparisons'])
advice=dict(schema='Theory359IndependentBoundedRuntimeRootAdvice-v2',automatic_promotions=0,
    frozen_input_boundary=ref(str((OUT/'ready-freeze-v2.json').relative_to(ROOT))),explicit_current_input_pins=len(freeze['pins']),
    verdict='PASS bounded v2 runtime review; root adjudication required',
    original_v1_failure=dict(preserved=True,trigger='First LIVE aligned-star dispatch, before any producer call',
        observed='constructed-only external goal differed from inherited constructed+obstructed translation',
        repair='Versioned13goal files and goal-reference rows; old native service/backend/proofs retained',
        v2_exact_external_goal_and_positive_construction_checked=True,mathematical_counterexample=False),
    hypotheses_and_guards=[
        'Only the frozen actual input triples are positive probes; output sorts and full declared native guards remain exact',
        'The same ten frozen native mathematical ports run through the activated v2 goal/status and metadata view',
        'The bound is the pinned current atlas, grammar, registry, exact interfaces and explicit checker/query budgets',
        'All63 original full questions remain distinct from known profile diagnostics and broad parent closures',
        'Receiver-scope clarifications retain original metadata/debt in pinned correction rows; two encountered source projections expose the frozen value through provenance while their direct field is null'],
    measurements=dict(literal_live_profiles_constructed=13,native_ports=10,zero_checker_budget_stops=13,
        wrong_goal_envelope_output_raw_rejections=39,source_card_native_rejections=10,wrong_input_sort_translation_rejections=10,
        invalid_source_intents_with_zero_parent_calls=5,exact_revision_cli_config_rejections=8,
        standing_clients=4,standing_hard_gates=15,global_target_sorts=4,standing_typed_triggers=triggers,standing_discharges=0,
        rules_before=halo['inherited_rule_count'],rules_after=halo['current_rule_count'],
        interfaces_before=halo['inherited_interface_count'],interfaces_after=halo['current_interface_count'],
        exact_new_admitted_raw_input_types=sorted(new_raw_types),
        original_full_questions_source_and_adjudication=63,equal59_symbolic_episodes=189,
        ranking_checker_source_manual_budget_per_arm=0,known_profile_visibility_diagnostics=13,
        aggregate_lexical_interface_slots_across_companion_episodes=lexical_slots,
        aggregate_typed_visibility_interface_slots_across_companion_episodes=typed_slots,
        documented_recipes_passed=9,proposal_service_contracts=56,receiver_scope_metadata_clarifications=23,
        producer_checker_calls=24,old_positive_ports_executed=0),
    residuals=dict(standing_client_residuals_unchanged=True,client_spec_guard_bytes_unchanged=True,
        missing_actual_typed_inputs='All15standing gates/fourglobals still lack supplied same-carrier native inputs and full target-local discharge certificate',
        full_parent_questions='All63 original broad questions remain partial/open; constructed literal profiles do not close them',
        metadata_projection_caveat='Two encountered source portfolio projections have frozen_receiver_scope=null; original frozen_value remains in their SHA-pinned correction record, with actual scope and remaining debt correct',
        learned_readiness='No training, fitted model, semantic gain, temporal/lineage holdout accuracy or independent-family sample-size claim; return-conditioned gate closed'),
    falsifiers_and_reopening=['Changed pinned dependency, input schema, accepted goal convention or activation beyond reviewed normalization',
        'A new exact standing target output or reduced receiver-local residual with actual same-carrier inputs',
        'A producer accepting a source card, wrong raw sort, mutated envelope or inconsistent independent goal',
        'A source query reaching federation after conflicting/unsupported declared intent',
        'A revised receiver scope losing frozen provenance or silently closing remaining parent debt'],
    non_claims=['No broad impossibility from empty native inventory','No new mathematical theorem or authority promotion',
        'No source-to-input construction','No benchmark discharge','No old positive replay'],
    evidence=evidence,raw_receipts=raws)
advice_ref=write('runtime-root-advice-v2.json',advice)
manifest=write('runtime-review-manifest-v2.json',dict(schema='Theory359IndependentRuntimeAdvisoryManifest-v2',automatic_promotions=0,
    advice=advice_ref,evidence=evidence,raw_receipts=raws,final_frozen_input_verification=True,root_only_authority=True))
print(json.dumps(dict(advice=advice_ref,manifest=manifest,profiles=13,original_questions=63,recipes=9,standing_discharges=0),sort_keys=True))
