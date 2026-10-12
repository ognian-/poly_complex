"""Independent read-only audit of the actual installed Theory389 publication."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json

R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
D='campaign-code/theory389/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    raw=(R/p).read_bytes()
    return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
def exact(ref):
    assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref['path']
def main():
    roles=read(D+'root/input-versions-v1.json')['inputs']
    contract=read(D+'root/publication-contract-v1.json')
    selected=read(roles['selected_records']['path'])['records']
    pub=read('theory389-scoped-math-publication-v1.json')
    for value in pub.values():
        if type(value)is dict and {'path','bytes','sha256'}<=value.keys():exact(value)
    records=read(pub['records']['path'])['records']
    assert records==selected and len(records)==74
    cfg=read('theory389-search-current-v1.json')
    assert (R/'search-current.json').read_bytes()==(R/'theory389-search-current-v1.json').read_bytes()
    assert (R/'search-manual.md').read_bytes()==(R/'theory389-search-manual-v1.md').read_bytes()
    assert cfg['root_input_versions']==pin(D+'root/input-versions-v1.json')
    assert cfg['local_debt_lifecycle']==roles['local_debt_lifecycle']
    assert cfg['reviewed_frontier']['current_receiver_qualifications']==contract['reviewed_record_qualifications']
    assert cfg['entrypoint']=='apoly/current_atlas_search_389.py'
    oldcfg=read('theory388-search-current-v1.json')
    for key in ('data','data_dependency','runtime_revision'):assert cfg[key]==oldcfg[key]
    ext=cfg['native_composition_extension']
    assert (ext['current_entrypoint_rule_union'],ext['current_entrypoint_interface_union'])==(430,440)
    assert ext['replaces_source_owner'] is False and ext['cross_component_casts']==0
    assert (cfg['runtime_revision']['native_rules'],cfg['runtime_revision']['native_interfaces'])==(427,439)
    mechanisms=read('theory389-mechanism-contracts-v1.json')
    assert len(mechanisms['contracts'])==74 and mechanisms['semantic_executable'] is False
    assert all(r['semantic_executable'] is False and r['native_binding'] is None for r in mechanisms['contracts'])
    assert len(mechanisms['native_rule_declarations'])==3 and len(mechanisms['native_interface_declarations'])==1
    assert mechanisms['native_composition_admission']==contract['native_composition_admission']
    grammar=[json.loads(line)['payload'] for line in (R/'atlas-deltas/theory389/grammar.jsonl').read_text().splitlines()]
    assert grammar==mechanisms['contracts']+mechanisms['native_rule_declarations']+mechanisms['native_interface_declarations']
    coords=read('theory389-coordinate-delta.json')
    specs=read(contract['coordinate_specification']['path'])['coordinates']
    assert len(specs)==len(coords['records'])==44
    assert [(r['name'],r['carrier'],r['values']) for r in coords['records']]==[tuple(s) for s in specs]
    source=read('theory389-source-context-manifest-v1.json')
    assert source['mathematical_adjudication']==contract['mathematical_adjudication']
    assert source['source_association_classification']==pin(D+'root/source-association-classification-v2.json')
    assert source['literal_source_actions']==46 and source['source_actions_completed_whole']==0
    effort=read(source['paper_execution_effort_receipt'])
    total=sum(Fraction(r['total_units']) for r in effort['rows'])
    protected=sum(Fraction(r['protected_units']) for r in effort['rows'])
    assert total==251 and protected==67 and Fraction(effort['protected_fraction'])==protected/total
    assert effort['first_origin_claim'] is False
    for row in effort['rows']:exact(row['evidence'])
    works=read('theory389-work-evidence-manifest-v1.json')
    assert works['parent']==pin('theory388-work-evidence-manifest-v1.json')
    assembly=read(roles['record_assembly']['path'])
    groups=assembly['work_groups']
    assert len(groups)==len(works['works'])==13
    assert {p['path'] for p in works['works']}=={f"work-{g['number']}.md" for g in groups}
    assert sorted(i for g in groups for i in g['record_ids'])==sorted(r['id'] for r in records)
    for p in works['works']:exact(p)
    opening=read(D+'execution-scope-v1.json')
    successor=read('planning/after-theory389/scope-v1.json')
    assert successor['successor_campaign']==390 and successor['successor_opened'] is False
    assert successor['goal_complete'] is False and successor['goal_scope_achieved'] is False
    assert len(opening['questions'])==len(successor['questions'])==63
    for before,after in zip(opening['questions'],successor['questions']):
        assert all(after.get(k)==v for k,v in before.items())
    assert sum(len(q['current_facet_receiver_interpretations']) for q in successor['questions'])==5307
    opening_view=read(opening['operative_binding_view']['path'])
    view=read(successor['operative_binding_view']['path'])
    for key in ('all_historical_pairs','completed_local_pairs','operative_pairs'):assert view[key]==opening_view[key]
    assert len(view['operative_pairs'])==2290 and len(view['completed_local_pairs'])==94
    assert len({p[1] for p in view['operative_pairs']})==556
    assert view['pending_record_ids']==[] and view['local_lifecycle']==roles['local_debt_lifecycle']
    assert successor['root_theory389_successor_test_portfolio']==roles['successor_portfolio']
    portfolio=read(roles['successor_portfolio']['path'])
    assert len(portfolio['tests'])==68
    assert {n for t in portfolio['tests'] for n in t['inherited_original_ordinals']}==set(range(1,68))
    assert {i for t in portfolio['tests'] for i in t['consumes_record_ids']}=={r['id'] for r in records}
    ledger=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix=opening['opening_prefix'];old=ledger[:prefix['bytes']]
    assert sha256(old).hexdigest()==prefix['sha256']
    events=[json.loads(line) for line in ledger[prefix['bytes']:].splitlines()]
    assert len(events)==64 and [e['event'] for e in events]==['change']+['attempt']*63
    assert all(e['outcome']=='partial' and e['full_parent_closed'] is False for e in events[1:])
    assert all(e['automatic_promotions']==0 for e in events)
    assert successor['opening_prefix']==dict(bytes=len(ledger),sha256=sha256(ledger).hexdigest())
    pubold=read('theory388-scoped-math-publication-v1.json')
    assert pub['cumulative_reviewed_records']==pubold['cumulative_reviewed_records']+74
    assert pub['cumulative_scoped']==pubold['cumulative_scoped']+74 and pub['cumulative_pending']==pubold['cumulative_pending']
    paths=['theory389-scoped-math-publication-v1.json','theory389-search-current-v1.json','theory389-search-manual-v1.md','theory389-mechanism-contracts-v1.json','theory389-coordinate-delta.json','theory389-source-context-manifest-v1.json','theory389-work-evidence-manifest-v1.json','planning/after-theory389/scope-v1.json',D+'root/operative-successor-view-v1.json',D+'root/continuity-conservation-v1.json',roles['successor_portfolio']['path'],source['paper_execution_effort_receipt']]
    result=dict(schema='Theory389InstalledPublicationAudit-v1',status='PASS',root_adjudicated=False,automatic_promotions=0,
        evidence=[pin(p) for p in paths],records_preserved_exactly=74,coordinate_rows_preserved_exactly=44,new_work_records=13,
        ledger_prefix_preserved=True,new_ledger_events=64,partial_parent_attempts=63,parents_pending=63,operative_bindings=2290,
        operative_facets=556,historical_contexts=5307,completed_whole_inputs=94,new_whole_binding_closures=0,
        successor_tests=68,all_67_original_tests_retained=True,all_74_result_inputs_consumed=True,
        source_actions=46,source_actions_closed_whole=0,estimated_substantive_units=251,estimated_source_execution_units=67,
        effort_qualification='Retrospective relative substantive task estimates; no measured-time, unique-paper or independent-experiment inference.',
        ordinary_grammar_scope='Retained Theory368 Source grammar; Euler389 uses explicit component dispatch and its separately admitted interface.',
        source_native_rules=427,source_native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,
        new_native_rules=3,new_native_interfaces=1,global_goal_complete=False,actual_public_invocation_review_still_required=True)
    (O/'installed-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',records=74,bindings=2290,ledger_events=64)))
if __name__=='__main__':main()
