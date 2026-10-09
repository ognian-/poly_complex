"""Root reads actual CLI bodies; exit status alone is insufficient."""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,canonical,read,pin,walk

BASE='campaign-code/theory367/postchange/manual-recipes-v1/'
receipt=read(BASE+'receipt.json');assert receipt['status']=='PASS'and len(receipt['rows'])==7
outputs=[]
for i in range(7):
    envelope=read(BASE+f'{i:02d}.stdout.json')
    assert envelope['backend']=='theory367_live_search_current'and envelope['automatic_promotions']==0 and envelope['atlas_mutated']is False
    outputs.append(envelope['result'])
    for _,row in walk(envelope):
        for key in ['automatic_promotions','native_checker_calls','native_constructor_calls']:
            if key in row:assert type(row[key])is int and row[key]==0
assert outputs[0]['default_execution']is False and outputs[0]['catalogue_default']is False
assert outputs[0]['data']==read('theory367-search-current-v2.json')['data']
for i in [1,2]:assert outputs[i]['current_root_adjudication']=='theory367-commitment-adjudication-v1.json'
assert 't367-full95-integral-truncated-Milnor-adapter'in [r['source_record']['id']for r in outputs[1]['reviewed_metadata_families']['discovery_portfolio']]
card=outputs[2]['reviewed_external_source_candidates'];assert card['before_cap']==1 and card['native_input_inferred']is False
assert card['portfolio'][0]['paper_id']=='2604.03062v1'and card['portfolio'][0]['executable']is False
assert outputs[3]['matches'][0]['declaration']['id']=='coord-t366-cover-truncated-cohomology'
assert outputs[4]['matches'][0]['declaration']['output_sort']=='FiniteProjectiveNygaardCones367'
assert outputs[4]['matches'][0]['declaration']['semantic_executable']is True
assert outputs[5]['matched_interfaces']==['finite-projective-nygaard-cones']and outputs[5]['checker_calls']==0
assert outputs[5]['requests'][0]['payload_guards_checked']is False
assert outputs[6]['candidate_count']==1 and outputs[6]['portfolio'][0]['contract_id']=='portable.primitive-dag-real-jet.v1'
assert outputs[6]['portfolio'][0]['authority']=='proposal-only; manual receiver-local adjudication required'
data=dict(schema='Theory367RootManualSemanticAudit-v1',status='PASS',adjudicated_by='root',automatic_promotions=0,
    actual_receipt=pin(BASE+'receipt.json'),actual_stdout=[pin(BASE+f'{i:02d}.stdout.json')for i in range(7)],
    checked_semantics=['Actual default backend/data and planning defaults.',
        'Named95-class written mechanism is in actual display; zero native execution.',
        'Pinned projective primary source is retrieved with complete geometric guard and no inferred native input.',
        'Exact inherited coordinate and new native grammar declaration exist.',
        'Supplied Nygaard interface is callable; interface enumeration does not execute payload guards.',
        'Inherited mechanism service proposes the actual primitive-DAG jet contract with explicit guard debt.'],
    native_four_recipe_receipt=pin('campaign-code/theory367/runtime-prep/operator-v1/native-manual-recipe-equivalence-v1.json'),
    documented_recipes_verified=11,actual_default_data_unchanged=True,
    authority='Actual CLI bodies and separate real execution receipts; no mathematical promotion or first-origin claim.')
with (ROOT/'campaign-code/theory367/continuity-prep/manual-semantics-audit-v1.json').open('xb')as f:f.write(canonical(data)+b'\n')
print({'status':'PASS','actual_documented_recipes':11,'new_source_card_native_input_inferred':False})
