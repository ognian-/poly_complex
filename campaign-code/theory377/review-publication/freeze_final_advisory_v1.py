"""Seal independent publication audit only after every real check passed."""
from audit_support_v1 import *
import json

receipts={name:read(PREFIX+'review-publication/'+name) for name in [
    'registry-publication-receipt-v1.json','successor-conservation-receipt-v1.json',
    'companion-publication-receipt-v1.json','manual-and-official-runtime-receipt-v1.json',
    'artifact-size-scan-v1.json','final-review-seal-supplement-v1.json',
    'actual-trajectory-export-receipt-v1.json','reference-family-correction-receipt-v1.json',
    'residual-guard-target-receipt-v1.json']}
assert all(r['status'] in ('PASS','PASS-ENGINEERING-ONLY') for r in receipts.values())
pub=read('theory377-scoped-math-publication-v1.json')
successor=receipts['successor-conservation-receipt-v1.json']
runtime=receipts['manual-and-official-runtime-receipt-v1.json']
handoff=read(PREFIX+'root/residual-handoff-v1.json')
bindings={(b['commitment_id'],b['facet_id']) for r in handoff['rows'] for b in r['existing_bindings']+r['cross_line_guard_bindings']}
primary_bindings={(b['commitment_id'],b['facet_id']) for r in handoff['rows'] for b in r['existing_bindings']}
advisory=save('final-advisory-v1.json',dict(schema='Theory377IndependentPublicationFinalAdvisory-v1',status='PASS',
    role='Independent engineering and research-continuity auditor',blocking_issues=[],
    scope='Exact registry reconstruction, append-only input conservation, residual/lifecycle preservation, source pins, current manual recipes and official scheduling checks. Root alone adjudicates mathematical claims.',
    publication=pin('theory377-scoped-math-publication-v1.json'),
    receipts=[pin(PREFIX+'review-publication/'+name) for name in receipts],
    current_scoped_results=pub['scoped_mathematical_records'],new_pending_questions=pub['pending_new_questions'],
    residual_result_rows=len(handoff['rows']),distinct_existing_residual_and_cross_guard_bindings=len(bindings),
    distinct_primary_residual_bindings=len(primary_bindings),
    original_parents=successor['original_parents'],all_original_parents_pending=True,
    previous_completed_inputs=successor['previous_completed_inputs'],new_local_completions=successor['new_exact_local_completions'],
    completed_inputs=successor['completed_inputs'],successor_operative_bindings=successor['successor_operative_bindings'],
    successor_operative_facets=successor['successor_operative_facets'],
    historical_contexts=successor['old_contexts'],original_source_actions=successor['original_source_actions'],
    actual_manual_commands=len(runtime['manual_recipes']),actual_official_checks=len(runtime['official_checks']),
    original_prospective_plans_preserved=True,actual_analytic_supplement_bound=True,
    literal_guard_null_aliases_preserved=True,shared_family_counts_are_not_independent_proofs=True,
    authority_boundaries=dict(root_adjudicated=False,automatic_promotions=0,source_theorem_imports_inferred=0,
                              original_parent_completions_inferred=0,new_native_ports_inferred=0),
    audit_native_search_replays=0,audit_arithmetic_cli_calls=2,authoritative_mutations=0,commits=0))
files=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v1.json']
seal=save('seal-v1.json',dict(schema='Theory377IndependentPublicationAuditSeal-v1',status='FROZEN-ENGINEERING-ADVISORY',
    advisory=advisory,files=files,automatic_promotions=0,root_adjudicated=False))
print(json.dumps(dict(status='PASS',advisory=advisory,seal=seal)))
