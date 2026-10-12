"""Fresh Theory384 postpublication audit; advisory and read-only outside this directory."""
from pathlib import Path
from fractions import Fraction
import json,subprocess
import serializer_audit_v1 as a
D=a.D
literal_pin=a.literal_pin
# Baseline alias pin is historical; it is intentionally replaced at activation.
def historical_literal_pin(path,prefix_bytes=None):
 if path=='research-frontier-current.json':
  capture=a.read(D+'continuity-prep/predecessor-capture-v1.json')
  raw=subprocess.run(['git','show',capture['repository_commit']+':'+path],cwd=a.ROOT,check=True,stdout=subprocess.PIPE).stdout
  return dict(path=path,bytes=len(raw),sha256=a.sha256(raw).hexdigest())
 return literal_pin(path,prefix_bytes)
a.literal_pin=historical_literal_pin

def role(name,prior=False):return a.read(f'campaign-code/theory{383 if prior else 384}/root/input-versions-v1.json')['inputs'][name]['path']
def resolve(ref,cache):
 p=ref.get('manifest',ref)['path']
 if p not in cache:cache[p]=a.read(p)
 x=cache[p]
 for s in ref.get('json_pointer','').split('/')[1:]:
  s=s.replace('~1','/').replace('~0','~');x=x[int(s)]if isinstance(x,list)else x[s]
 return x

def integrated_guards(report):
 frozen=a.read(D+'integration-audit/review-v1.json');checks=a.read(frozen['checks']['path'])
 report.check('fresh_integration_31_checks_PASS',frozen['status']==checks['status']=='PASS' and checks['passed']==checks['total']==31)
 report.pins(frozen,'integration_audit');report.pins(checks,'integration_inputs')
 selected=a.read(role('selected_records'))['records'];published=a.read('atlas-deltas/theory384/reviewed-records-v1.json')['records']
 report.check('all32_published_statements_guards_residuals_sourceanchors_exact',selected==published and len(selected)==32)
 family=a.read(role('record_assembly'))['families']
 report.check('32_clauses_grouped_into28_conservative_families',set(family)=={r['id']for r in selected}and len(set(family.values()))==28)
 version=a.read(D+'root/input-versions-v1.json')
 report.check('seven_current_roles_root_adopted',set(version['inputs'])=={'selected_records','residual_decisions','residual_handoff','reviewed_mathematics','local_debt_lifecycle','record_assembly','successor_portfolio'}and version['root_adjudicated']and version['automatic_promotions']==0)
 report.pins(version,'role_map')
 cfg=a.read('theory384-search-current-v1.json');pub=a.read('theory384-scoped-math-publication-v1.json')
 report.check('published_config_and_report_use_exact_role_map',cfg['root_input_versions']==pub['root_input_versions']==a.pin(D+'root/input-versions-v1.json'))
 source=a.read('theory384-source-context-manifest-v1.json');asm=a.read(role('record_assembly'))
 report.check('source_context_preserves_exact_root_inputs',all(source[k]==v for k,v in asm['source_context'].items())and source['mirrors_read_only']and source['after_feedback_retained']and source['automatic_promotions']==0)
 ep=source['paper_execution_effort_receipt'];eff=a.read(ep)
 total=sum(Fraction(str(q['substantive_units']))for q in eff['rows']);protected=sum(Fraction(str(q['protected_paper_implementation_units']))for q in eff['rows'])
 report.check('actual_protected_effort_at_least_quarter',eff['status']=='PASS' and total==Fraction(str(eff['total_substantive_units']))and protected==Fraction(str(eff['protected_implementation_units']))and protected/total==Fraction(eff['protected_fraction'])>=Fraction(1,4)and source['paper_execution_effort_evidence']==a.pin(ep))
 report.check('integration_audit_earns_zero_protected_credit',all(q['protected_paper_implementation_units']==0 for q in eff['rows']if q['lane']=='integration-and-final-publication-audit'))
 report.pins(eff,'effort_reconciliation')
 runtime=a.read(D+'review-runtime/review-v1.json')
 report.check('fresh_runtime166_calls15_new_services_no_old_replay',runtime['status']=='PASS' and runtime['actual_public_invocations']==166 and runtime['all_services_discovered']==70 and runtime['new_services_tested']==15 and runtime['inherited_service_records_unchanged']==55 and runtime['inherited_service_replays']==runtime['automatic_promotions']==0)
 ev=a.read(D+'review-runtime/trajectory/evaluation-v1.json');ps=ev['policy_results']
 report.check('trajectory_equal_checker_budget_and_useful_partials',len(ps)==2 and len({x['checker_budget_per_question']for x in ps.values()})==1 and all(x['checker_calls']==48 and x['hostile_abstentions']==16 and x['useful_partials']==3 for x in ps.values()))
 report.check('trajectory_holdouts_unscored_no_training_or_gain',not ev['training_performed']and not ev['learned_model_used']and not ev['ranking_gain_claimed']and not ev['reinforcement_readiness']and ev['training_effective_sample_size']==0 and ev['temporal_holdout']['status']==ev['whole_lineage_holdout']['status']=='UNSCORED' and bool(ev['bounded_no_path']['reopen_on']))
 report.pins(runtime,'fresh_runtime');report.pins(ev,'fresh_trajectory')

def successor(report):
 portfolio=a.read(role('successor_portfolio'));tests=portfolio['tests'];old=a.read(role('successor_portfolio',True))['tests'];selected=a.read(role('selected_records'))['records'];ids={r['id']for r in selected}
 report.check('38_successor_tests_carry_all33_predecessor_tests_and32_clauses',len(tests)==38 and len(old)==33 and {r for t in tests for r in t['consumes_record_ids']}==ids and {r for t in tests for r in t['predecessor_test_ids']}=={t['id']for t in old})
 report.check('successor_root_pins_exact_admitted_inputs',portfolio['root_adjudicated']and portfolio['adjudicated_by']=='root'and portfolio['automatic_promotions']==0 and portfolio['current_admitted_records']==a.pin(role('selected_records'))and portfolio['current_residual_decisions']==a.pin(role('residual_decisions')))
 cache={}
 report.check('successor_selected_and_prior_test_references_resolve',all({resolve(q,cache)['id']for q in t['original_selected_clause_refs']}==set(t['consumes_record_ids']) and [resolve(q,cache)['id']for q in t['predecessor_tests']]==t['predecessor_test_ids'] for t in tests))
 report.check('successor_tests_are_unexecuted_and_guarded',portfolio['all_other_literal_obligations_remain_mandatory']and portfolio['sequencing_is_not_scope_reduction']and portfolio['whole_binding_closures']==0 and all(t['status']=='advisory-next-attempt-not-executed'and t['automatic_promotions']==0 and t['broader_parents_remain_open']and t['completed_clauses_are_inputs']and t['experiment']and t['hostile_controls']and t['missing_producer_and_reopening_trigger']for t in tests))
 assignment=a.read(portfolio['whole_view_assignments']['path']);inventory=a.read(assignment['inventory']['path'])['incidences'];assigned=[(p['commitment_id'],i)for p in assignment['parent_assignments']for i in p['complete_operative_incidence_indices']];wanted={(r['commitment_id'],i)for i,r in enumerate(inventory)if r['operative_assignment_required']}
 report.check('successor_assigns_every2298_binding_and63_parents',len(assigned)==len(set(assigned))==len(wanted)==2298 and set(assigned)==wanted and len(assignment['parent_assignments'])==63)
 report.check('successor_assigns_all46_literal_source_actions',len(assignment['source_action_assignments'])==46 and {x['inventory_ordinal']for x in assignment['source_action_assignments']}==set(range(46)))
 nxt=a.read('planning/after-theory384/scope-v1.json')
 report.check('published_successor_pins_portfolio_and_role_map',nxt['theory384_root_input_versions']==a.pin(D+'root/input-versions-v1.json')and nxt['root_theory384_successor_test_portfolio']==a.pin(role('successor_portfolio')))
 report.check('fifth_campaign_remains_in_active_goal',not nxt['goal_complete']and not nxt['goal_scope_achieved']and nxt['multi_campaign_goal_status']=='active-through-Theory385')
 report.pins(portfolio,'successor_portfolio');report.pins(assignment,'successor_whole_assignment')
 quals=a.read(D+'review-analytic/binding-source-qualifications-v1.json')
 report.check('all165_additive_source_qualifications_carried_into_successor',portfolio['additive_analytic_source_qualifications']==a.pin(D+'review-analytic/binding-source-qualifications-v1.json') and portfolio['source_qualification_counts']==dict(total=165,entropy_energy=68,weak_star=97) and len(quals['qualifications'])==165)
 report.check('K3_E512_source_chapters_are_explicit_successor_debt',portfolio['source_chapter_plan']==a.pin(D+'successor-prep/k3-source-chapter-plan-v1.json') and 'No all-K3 theorem is admitted' in portfolio['source_precision_qualification'])
 chapter=a.read(portfolio['source_chapter_plan']['path']);raw=(a.ROOT/chapter['source']['path']).read_bytes();lines=raw.splitlines(keepends=True)
 report.check('all8_K3_chapter_source_spans_match_actual_bytes',len(chapter['chapters'])==8 and a.sha256(raw).hexdigest()==chapter['source']['sha256'] and all(a.sha256(b''.join(lines[q['start_line']-1:q['end_line']])).hexdigest()==q['span_sha256']for q in chapter['chapters']))


def source_cli(report):
 cfg=a.read('theory384-search-current-v1.json');q=cfg['corpus_card_retrieval'];review=a.read(D+'review-runtime/source-cli/review-v1.json')
 text=json.dumps(q,sort_keys=True);manual=(a.ROOT/'theory384-search-manual-v1.md').read_text()
 report.check('standalone_corpus_cli_is_published_and_pinned',a.pin('apoly/corpus_card_search.py') in list(q.values()) and a.pin(D+'review-runtime/source-cli/review-v1.json') in list(q.values()) and review['status']=='PASS-WITH-SCOPED-RETRIEVAL-AUTHORITY')
 report.check('manual_documents_literal_corpus_cli_command', 'apoly/corpus_card_search.py' in manual and '--library literature/october-2026-high-value' in manual and 'Nygaard' in manual)
 report.check('corpus_cli_authority_remains_advisory',q['automatic_promotions']==0 and q['native_checker_calls']==0 and q['default_native_route_changed']is False and q['original_slots']is False and q['reviewed_atlas_arm']is False and q['source_claims_proved']is False)
 report.check('manual_retains_exact_card_vs_lexical_paper_distinction','arXiv' in manual and 'lexical' in manual and 'source' in manual)
 report.pins(q,'published_source_cli');report.pins(review,'independent_source_cli_review')
 roots=a.read(D+'review-publication/readonly-source-roots-review-v1.json')
 report.check('v3_readonly_openai_math_root_independently_guarded',roots['status']=='PASS' and roots['writes_restricted_to_repository'] and roots['corpus_mutated']is False)
 report.pins(roots,'readonly_source_roots')

def main():
 report=a.Audit()
 for name,fn in [('publication',a.publication_checks),('deltas',a.delta_checks),('services',a.service_and_manifest_checks),('continuity',a.continuity_checks),('integrated_guards',integrated_guards),('successor',successor),('source_cli',source_cli)]:report.section(name,lambda f=fn:f(report))
 inputs=[literal_pin(q) for q in ['theory384-scoped-math-publication-v1.json','atlas-deltas/theory384/reviewed-records-v1.json','atlas-deltas/theory384/checked-source-services-v1.json',D+'root/input-versions-v1.json',D+'root/complete-receiver-coverage-v1.json',role('successor_portfolio'),'planning/after-theory384/scope-v1.json','theory384-search-current-v1.json','theory384-search-manual-v1.md',D+'review-runtime/review-v1.json',D+'review-publication/readonly-source-roots-review-v1.json']]
 result=dict(schema='Theory384IndependentPublicationAudit-v1',inputs=inputs,status='PASS'if report.checks and all(report.checks.values())and not report.errors else 'FAIL',checks=report.checks,errors=report.errors,verified_unique_pins=len(report.seen),code=[literal_pin(str(Path(__file__).relative_to(a.ROOT))),literal_pin(str(Path(a.__file__).relative_to(a.ROOT)))],automatic_promotions=0,authoritative_files_mutated=False,mathematical_admission=False,mathematical_services_replayed=0,boundary='Independent publication, guard and continuity audit; no mathematical authority or proof replay. Official closure remains root responsibility.')
 (a.OUT/'published-audit-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps(dict(status=result['status'],checks=len(report.checks),failed=[k for k,v in report.checks.items()if not v],errors=report.errors,unique_pins=len(report.seen)),indent=2))
 return 0 if result['status']=='PASS'else 1
if __name__=='__main__':raise SystemExit(main())
