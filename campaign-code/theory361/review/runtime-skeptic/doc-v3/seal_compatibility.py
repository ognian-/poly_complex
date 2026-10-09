"""Append the completed V3 compatibility receipt and prior-evidence links."""
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[5]
OWN=Path(__file__).resolve().parent
def digest(n):return sha256((ROOT/n).read_bytes()).hexdigest()
def pair(n):return {'path':n,'sha256':digest(n)}
def read(n):return json.loads((ROOT/n).read_bytes())
static_name=str((OWN/'static-receipt-v1.json').relative_to(ROOT))
actual_name=str((OWN/'active-v1/receipt.json').relative_to(ROOT))
prior_name='campaign-code/theory361/review/runtime-skeptic/active-v1/actual-runtime-review-final.json'
static=read(static_name);actual=read(actual_name);prior=read(prior_name)
assert static['approval'] is True and len(static['checks'])==14 and all(static['checks'].values())
assert actual['all_passed'] is True and len(actual['commands'])==2
assert digest(prior_name)=='4c1b8a6f5e6ab93d31bf65d619ebb91a61aec9af67e5115fc0a11d1ebb178f08'
assert prior['all_passed'] is True and len(prior['checks'])==41 and len(prior['commands'])==22
assert len(prior['documented_recipes'])==7
assert actual['snapshot_config']==static['configuration'] and actual['snapshot_manual']==static['manual']
config=read('search-current.json')
assert config==read('theory361-search-current-v3.json')
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory361-search-manual-v3.md').read_bytes()
old=read('theory361-search-current-v2.json')
assert {k for k in old.keys()|config.keys() if old.get(k)!=config.get(k)}=={'documentation_revision'}
packet={'schema':'Theory361DocumentationV3CompatibilityPASS-v1','status':'PASS',
    'authority':'bounded independent software documentation compatibility review; root alone integrates',
    'automatic_promotions':0,'static_checks':14,'prior_actual_checks':41,'prior_actual_commands':22,
    'previous_all_seven_recipe_argv_byte_identical':True,'new_current_v3_actual_commands':2,
    'old_native_constructors_replayed':0,'native_runtime_closure_refrozen':False,
    'static_review':pair(static_name),'incremental_actual_review':pair(actual_name),'prior_full_runtime_review':pair(prior_name),
    'current_global_config':pair('search-current.json'),'current_global_manual':pair('search-manual.md'),
    'config_snapshot':pair('theory361-search-current-v3.json'),'manual_snapshot':pair('theory361-search-manual-v3.md'),
    'native_runtime_manifest':pair('theory361-runtime-dependencies.json'),
    'checks':{'actual_current_info_loads_v3':True,'actual_bounded_query_succeeds':True,
        'current_backend_data_source_guards_and_ports_unchanged':True,
        'all_v2_recipe_evidence_retained_on_exact_same_argv':True,
        'completed_41_check_22_command_receipt_immutable':True,
        'query_zero_native_checker_calls_and_no_atlas_mutation':True,
        'current_v3_exact_prepared_static_review_hashes':True},
    'recipes':static['recipe_lines'],'bounds':[
        'Existing immutable V2 config/manual and native/runtime closure remain exact; V3 modifies documentation_revision only.',
        'V3 actual checks run info plus one five-term query with limit1, using the standard current CLI.',
        'The 32-distinct-term/4096-character/quoting and explicit full-question/request/context boundaries are documentation of unchanged code.',
        'Advisory cards/paper leads and original slots retain distinct source-byte recheck behavior; no native source casting or promotion.',
        'New queued candidates or external sources are not represented as additions to the current indexed source context.']}
p=OWN/'compatibility-pass-receipt-v1.json';assert not p.exists()
p.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','receipt':str(p.relative_to(ROOT)),'sha256':sha256(p.read_bytes()).hexdigest(),
    'static_checks':14,'prior_actual_checks':41,'prior_actual_commands':22,'new_actual_commands':2,'old_constructor_replay':0},sort_keys=True))
