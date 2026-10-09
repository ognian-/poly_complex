"""Read-only documentation compatibility review; does not activate anything."""
from hashlib import sha256
import json
from pathlib import Path
import shlex

ROOT=Path(__file__).resolve().parents[5]
OWN=Path(__file__).resolve().parent
def read(n):return json.loads((ROOT/n).read_bytes())
def digest(n):return sha256((ROOT/n).read_bytes()).hexdigest()
def pair(n):return {'path':n,'sha256':digest(n)}
old=read('theory361-search-current-v2.json');new=read('theory361-search-current-v3.json')
checks={}
def check(n,v):assert v,n;checks[n]=True
check('configuration_diff_only_documentation_revision',
      {k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}=={'documentation_revision'})
check('backend_data_guards_ports_context_and_views_unchanged',
      {k:v for k,v in old.items() if k!='documentation_revision'}=={k:v for k,v in new.items() if k!='documentation_revision'})
check('strict_zero_promotions',type(new['automatic_promotions']) is int and new['automatic_promotions']==0)
check('v3_documentation_links_exact_v2_predecessor',new['documentation_revision']['previous_configuration']==pair('theory361-search-current-v2.json'))
def recipes(n):return [l for l in (ROOT/n).read_text().splitlines() if l.startswith('./campaign-code/theory361/run-python.sh ')]
prior=recipes('theory361-search-manual-v2.md');current=recipes('theory361-search-manual-v3.md')
check('all_seven_recipe_lines_byte_identical',len(current)==7 and current==prior)
executed=read('campaign-code/theory361/review/runtime-skeptic/active-v1/actual-runtime-review-final.json')
verified={(c['entrypoint'],tuple(c['argv'])) for c in executed['commands']}
check('every_v3_recipe_has_actual_successful_v2_receipt',
      all((shlex.split(line)[1],tuple(shlex.split(line)[2:])) in verified for line in current))
check('completed_41_check_22_command_receipt_unchanged',digest('campaign-code/theory361/review/runtime-skeptic/active-v1/actual-runtime-review-final.json')=='4c1b8a6f5e6ab93d31bf65d619ebb91a61aec9af67e5115fc0a11d1ebb178f08')
manifest=read('theory361-runtime-dependencies.json');pins={r['path']:r['sha256'] for r in manifest['pins']}
check('frozen_v2_config_manual_preserved',all(digest(n)==pins[n] for n in ('theory361-search-current-v2.json','theory361-search-manual-v2.md')))
manual=(ROOT/'theory361-search-manual-v3.md').read_text()
backlog=(ROOT/'apoly/theory356_intake_backlog.py').read_text()
check('documented_request_caps_match_code','<= 4096' in backlog and 'len(tokens) <= 32' in backlog and 't.casefold() for t in shlex.split(terms)' in backlog)
check('documentation_preserves_full_question_and_explicit_request','The full question remains the commitment.' in manual and 'freeze an explicit shorter lexical request' in manual)
check('structured_obligations_not_stringified','preserve their dictionaries' in manual and 'rather than stringify them' in manual)
check('context_exactness_preserved',"if r['question'] == question" in (ROOT/'apoly/theory361_live_search_current.py').read_text())
check('candidate_optional_configuration_unchanged',digest('theory361-search-projector-candidate.json')=='acbbde713d2b9fbde6670f971046984bbd8ad73776be921b948c7a8aff3b8039')
check('graph_order_documentary_qualification_matches_saved_proof','X×M×X' in manual and 'ambient product is X×M×X' in (ROOT/'campaign-code/theory361/cm-projector-probe/projector-proof-v1.md').read_text())
ambiguous='The federated cards/original slots check assignment and' in manual
state={'schema':'Theory361DocumentationCompatibilityStatic-v1','authority':'advisory documentation review; root alone installs pointers',
    'automatic_promotions':0,'configuration':pair('theory361-search-current-v3.json'),'manual':pair('theory361-search-manual-v3.md'),
    'checks':checks,'native_closure_refreeze_required':False,
    'refreeze_reason':'Only documentation_revision differs; immutable V2 config/manual remain exact, and backend/data/guarded views/ports/source verifiers are unchanged.',
    'approval':not ambiguous,'findings':[] if not ambiguous else [{
        'kind':'documentation authority overstatement','paragraph':'advisory literature/original-slot guards',
        'reason':'Original-slot query reports source_byte_validation_performed_by_query=False and does not rehash issued physical primary sources.',
        'suggestion':'Distinguish cards/paper-lead physical-source rechecks from original-slot frozen export/provenance checks.'}],
    'recipe_lines':current,'prior_actual_receipt':pair('campaign-code/theory361/review/runtime-skeptic/active-v1/actual-runtime-review-final.json'),
    'actual_current_v3_execution':'pending root installation; only info and one bounded query will run',
    'global_current_documentation_version':read('search-current.json')['documentation_revision']['version']}
version=1
while (OWN/f'static-receipt-v{version}.json').exists():version+=1
target=OWN/f'static-receipt-v{version}.json'
target.write_text(json.dumps(state,indent=2,sort_keys=True)+'\n')
print(json.dumps({'approval':state['approval'],'checks':len(checks),'receipt':str(target.relative_to(ROOT)),'sha256':sha256(target.read_bytes()).hexdigest(),'findings':state['findings']},sort_keys=True))
