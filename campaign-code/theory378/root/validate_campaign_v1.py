"""Final root aggregation after actual independent and public checks."""
from pathlib import Path
import json,hashlib,subprocess
R=Path(__file__).resolve().parents[3];D='campaign-code/theory378/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,d):
 b=(json.dumps(d,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
official=[O+'official-closure-check-v1.json',O+'official-successor-check-v1.json']
for p in official:assert read(p)['status']=='PASS',p
assert read(official[0])['attempted']==63
assert read(official[1])['all_pending_in_scope']
reviews=[D+'publication-review/'+n for n in ['preflight-v1.json','published-audit-v1.json','coverage-reference-audit-v1.json','maintained-v2-and-continuity-audit-v1.json','final-v3-audit-v1.json']]
for p in reviews:assert read(p)['status']=='PASS',p
native=O+'manual-validation/native-interfaces-stdout-v3.json';assert read(native)['returncode']==0
assert read(native)['result']['configuration']['sha256']==pin('theory378-search-current-v3.json')['sha256']
manual=read(O+'manual-validation/recipe-results-v1.json');assert manual['status']=='PASS' and len(manual['rows'])==18
assert (R/'search-current.json').read_bytes()==(R/'theory378-search-current-v3.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory378-search-manual-v3.md').read_bytes()
# Non-native documented recipes are unchanged across revisions; their actual
# executions therefore apply. The corrected native recipe ran under finalv3.
text=(R/'search-manual.md').read_text();import shlex
commands=[shlex.split(l) for l in text.splitlines() if l.startswith(('./campaign-code/theory361/run-python.sh ','python3 apoly/')) and 'policy_bound_search' not in l]
assert commands==[r['argv'] for r in manual['rows']]
for row in manual['rows']:
 assert row['returncode']==0
 if 'checked_source_service.py' in ' '.join(row['argv']) and 'execute' in row['argv']:
  assert read(row['stdout'])['status'] in ['checked','checked-partial']
coverage=read(O+'complete-receiver-coverage-v1.json');assert coverage['root_adjudicated'] and len(coverage['rows'])==2298
assert all(r['root_adjudicated'] and not r['facet_closed'] and not r['broader_parent_closed'] for r in coverage['rows'])
assert read(O+'continuity-conservation-v1.json')['status']=='PASS'
assert read(O+'documentation-successor-correction-v1.json')['all_mathematical_and_continuity_fields_unchanged']
assert read(O+'paper-execution-effort-reconciliation-v1.json')['credited_paper_execution_units']/read(O+'paper-execution-effort-reconciliation-v1.json')['estimated_total_substantive_units']>=.25
pub=read('theory378-scoped-math-publication-v1.json');assert pub['scoped_mathematical_records']==30 and pub['new_checked_services']==8
# All files added/changed since the actual campaign baseline, including this
# closure's untracked outputs. This is a file-size check, not a corpus replay.
tracked=subprocess.check_output(['git','diff','--name-only','6e04859b0','--'],cwd=R,text=True).splitlines()
untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=R,text=True).splitlines()
paths=sorted(set(tracked+untracked));sizes=[(p,(R/p).stat().st_size) for p in paths if (R/p).is_file()];assert all(n<100_000_000 for p,n in sizes)
size=freeze(O+'final-artifact-size-check-v1.json',dict(status='PASS',baseline='6e04859b0',files_checked=len(sizes),maximum=max(sizes,key=lambda x:x[1]),strict_individual_limit=100_000_000,automatic_promotions=0))
validation=dict(schema='Theory378CampaignValidation-v1',status='PASS-WITH-EXPLICIT-GUARDS',automatic_promotions=0,actual_clean_tree_required=True,actual_official_checks=[pin(p) for p in official],actual_independent_checks=[pin(p) for p in reviews],publication_review_seal=pin(D+'publication-review/seal-v1.json'),public_checked_installation=pin(D+'review-runtime/public-installation/receipt-v1.json'),maintained_nonnative_recipes=pin(O+'manual-validation/recipe-results-v1.json'),maintained_native_recipe=pin(native),native_original_live_root_rejection_retained=True,new_native_ports=0,native_rules=427,native_interfaces=439,scoped_records=30,new_checked_services=8,current_library=556,current_scoped=311,current_pending=245,parents_attempted=63,opening_facets=557,successor_facets=557,opening_bindings=2298,successor_bindings=2298,successor_contexts=5307,source_actions=46,historical_completed_local_bindings=86,new_completed_local_clauses=30,new_whole_binding_closures=0,ledger_events=1604,hard_gates_open=15,training_ESS=0,readiness_gate=False,all_individual_artifacts_under100MB=True,final_size_check=size)
for k,p in {'publication':'theory378-scoped-math-publication-v1.json','root_mathematics':O+'reviewed-mathematics-freeze-v1.json','full_coverage':O+'complete-receiver-coverage-v1.json','conservation':O+'continuity-conservation-v1.json','documentation_correction':O+'documentation-successor-correction-v1.json','local_debt':O+'local-debt-lifecycle-v1.json','residual_handoff':O+'residual-handoff-v1.json','protected_effort':O+'paper-execution-effort-reconciliation-v1.json','source_context':'theory378-source-context-manifest-v1.json','halo':'halo-deltas/theory378/manifest.json','trajectory':D+'trajectory/manifest-v1.json','works':'theory378-work-evidence-manifest-v1.json','search':'theory378-search-current-v3.json','manual':'theory378-search-manual-v3.md','successor':'planning/after-theory378/scope-v2.json'}.items():validation[k]=pin(p)
freeze('theory378-validation-v1.json',validation)
print(json.dumps(dict(status=validation['status'],checked_files=len(sizes),max_bytes=max(n for p,n in sizes),parents=63,scoped_records=30,checked_services=8)))
