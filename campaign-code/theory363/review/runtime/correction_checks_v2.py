"""Independent exact row/code repair and actual new inventory index, before activation."""
from pathlib import Path
from hashlib import sha256
import json
from continuation_search_extension import ExternalSourceCards
BASE=Path(__file__).resolve().parent;ROOT=BASE.parents[3]
def sha(path):return sha256(path.read_bytes()).hexdigest()
def pin(name):p=ROOT/name;return {'path':name,'sha256':sha(p),'bytes':p.stat().st_size}
old=json.loads((ROOT/'theory363-external-sourcecards-v1.json').read_text());new=json.loads((ROOT/'theory363-external-sourcecards-v2.json').read_text())
assert len(old['cards'])==len(new['cards'])==7
changed=[]
for before,after in zip(old['cards'],new['cards']):
    assert before['id']==after['id']
    if 'text' not in before:
        assert {k:v for k,v in after.items() if k!='text'}==before
        assert after['text']==before['name']+'. '+before['operation']+' '+' '.join(before['guards'])
        changed.append(before['id'])
    else:assert before==after
assert len(changed)==3
assert new['previous_inventory']==pin('theory363-external-sourcecards-v1.json')
oldsource=(ROOT/'apoly/theory363_live_search_current.py').read_text();newsource=(ROOT/'apoly/theory363_live_search_current_v2.py').read_text()
expected=oldsource.replace("EXTENSION_PATH='theory363-search-revision-dependencies.json'","EXTENSION_PATH='theory363-search-revision-dependencies-v2.json'").replace("EXTENSION_SHA='539b0720f6b44d4195c08dee243319b571bab05b501d580a5b1d78175438149f'","EXTENSION_SHA='PENDING'").replace("BACKEND_PATH='apoly/theory363_live_search_current.py'","BACKEND_PATH='apoly/theory363_live_search_current_v2.py'").replace("EXTERNAL_PATH='theory363-external-sourcecards-v1.json'","EXTERNAL_PATH='theory363-external-sourcecards-v2.json'")
assert newsource==expected and newsource.count("EXTENSION_SHA='PENDING'")==1
oldcli=(ROOT/'apoly/theory363_search.py').read_text();newcli=(ROOT/'apoly/theory363_search_v2.py').read_text();assert newcli==oldcli.replace('theory363_live_search_current','theory363_live_search_current_v2')
stage=ROOT/'campaign-code/theory363/search-prep/theory363-search-revision-dependencies.staged-v2.json';assert sha(stage)=='43f026c8be924a7d088cc11e73c65cbbadc8cb6d2757a37b72b2e49ee37af31c'
m=json.loads(stage.read_text());previous=json.loads((ROOT/'campaign-code/theory363/search-prep/theory363-search-revision-dependencies.staged.json').read_text())
pins={r['path']:r['sha256'] for r in m['pins']+m['parent_manifests']}
for r in m['pins']+m['parent_manifests']:assert sha(ROOT/r['path'])==r['sha256'],r['path']
for r in previous['pins']:assert pins[r['path']]==r['sha256']
assert pins['theory363-search-revision-dependencies.json']==sha(ROOT/'theory363-search-revision-dependencies.json')
assert json.loads((ROOT/'theory363-search-revision-dependencies.json').read_text())['parent_manifests']==previous['parent_manifests']
assert m['reviewed_unactivated_backend']['path']=='apoly/theory363_live_search_current_v2.py' and m['reviewed_unactivated_backend']['sha256']==sha(ROOT/'apoly/theory363_live_search_current_v2.py')
assert pins['apoly/theory363_live_search_current.py']==sha(ROOT/'apoly/theory363_live_search_current.py')
actual=ExternalSourceCards('theory363-external-sourcecards-v2.json');queries=[]
for row in new['cards']:
    result=actual.query(row['paper_id'],16)
    ids={r['id'] for r in result['portfolio']}
    assert row['id'] in ids and result['matching']=='explicit versioned source identifier'
    assert result['native_input_inferred'] is False and result['mirrored_corpus_counts_changed'] is False and result['automatic_promotions']==0
    for card in result['portfolio']:assert card['input_sort']=='SourceCard' and card['executable'] is False and card['automatic_promotions']==0
    queries.append({'id':row['id'],'question':row['paper_id'],'status':'PASS','addressed_card_ids':sorted(ids)})
receipt={'schema':'Theory363IndependentRuntimeCorrectionReview-v2','status':'PASS_PREACTIVATION_ACTUAL_CARD_INDEX','advisory_only':True,'automatic_promotions':0,'old_v1_files_retained':True,'changed_three_card_fields_only':'text','changed_card_ids':changed,'prior_four_cards_exactly_equal':True,'text_derivation':'name + literal period-space + operation + literal space + space-joined existing guards','native_or_mathematical_claim_fields_changed':False,'new_backend_differences_only':['EXTENSION_PATH v2','EXTENSION_SHA PENDING','BACKEND_PATH v2','EXTERNAL_PATH v2'],'new_cli_differences_only':['literal current backend module name and path v2'],'all_executable_function_bodies_identical':True,'all_previous_direct_staged_source_pins_retained_unchanged':True,'old_parent362_retained_through_exact_v1_revision_parent_and_unchanged_inherited_verifier':True,'every_new_staged_explicit_pin_sha_matches':True,'stage':pin(str(stage.relative_to(ROOT))),'inputs':[pin(p) for p in ['theory363-external-sourcecards-v1.json','theory363-external-sourcecards-v2.json','apoly/theory363_live_search_current.py','apoly/theory363_live_search_current_v2.py','apoly/theory363_search.py','apoly/theory363_search_v2.py','campaign-code/theory363/review/runtime/failed-attempt-packet-v1.json']],'actual_external_index_constructed':True,'actual_external_address_queries':queries,'actual_current_backend_constructor':'prospective after root v2 activation','activation_performed_by_reviewer':False,'authority':'independently checked bounded serialization repair and actual seven-card index; inherited conditional guard review unchanged'}
(BASE/'correction-review-v2.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n');print(json.dumps({'status':receipt['status'],'stage_sha':sha(stage),'actual_card_queries':len(queries),'review_sha':sha(BASE/'correction-review-v2.json')}))
