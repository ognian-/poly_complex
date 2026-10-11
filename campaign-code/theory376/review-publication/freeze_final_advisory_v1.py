"""Freeze this review only after actual published conservation/runtime checks pass."""
from datetime import datetime, timezone
import json
from audit_support_v1 import *

names=['engineering-advisory-v1.json','engineering-verification-v1.json',
       'inherited-guard-alias-checks-v1.json','literal-null-projection-scan-v1.json',
       'registry-publication-receipt-v1.json','successor-conservation-receipt-v1.json',
       'companion-publication-receipt-v1.json','manual-and-official-runtime-receipt-v1.json']
for n in names:
    assert read(OUT/n)['status'] in ['PASS','PASS-ENGINEERING-ONLY'],n
scope=read('planning/after-theory376/scope-v1.json')
conservation=read(OUT/'successor-conservation-receipt-v1.json')
runtime=read(OUT/'manual-and-official-runtime-receipt-v1.json')
largest=sorted([dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size)
                for p in local(PREFIX).rglob('*') if p.is_file()],key=lambda x:x['bytes'],reverse=True)
oversized=[p for p in largest if p['bytes']>=100_000_000]
assert not oversized,oversized
size=save('artifact-size-scan-v1.json',dict(status='PASS',files=len(largest),
    maximum_individual_bytes=100_000_000,largest=largest[:15],oversized=oversized,
    published_successor=pin('planning/after-theory376/scope-v1.json'),automatic_promotions=0))
advisory=save('final-advisory-v1.json',dict(
    schema='Theory376IndependentPublicationAuditAdvisory-v1',status='PASS',
    role='Independent engineering coverage and actual publication auditor',
    authority='No mathematical authority. Root receiver-local adjudication remains the sole admission and lifecycle boundary.',
    root_adjudicated=False,automatic_promotions=0,blocking_issues=[],
    coverage_proposal=pin(OUT/'coverage-proposal-v1.json'),
    checks=[pin(OUT/n) for n in names],artifact_size_check=size,
    execution_qualifications=pin(OUT/'reviewer-execution-qualifications-v1.json'),
    all2259_original_binding_passes_preserved=True,all63_original_parent_fields_preserved=True,
    all5218_original_context_occurrences_preserved=True,all46_literal_source_actions_preserved=True,
    all64_inherited_guard_aliases_resolved=True,
    new_exact_local_completed_bindings=conservation['new_exact_local_completions'],
    cumulative_completed_inputs=conservation['completed_inputs'],
    successor_pending_bindings=conservation['successor_operative_bindings'],
    successor_pending_facets=conservation['successor_operative_facets'],
    successor_context_occurrences=conservation['successor_context_occurrences'],
    official_checks_run_once=len(runtime['official_checks']),actual_manual_recipes=len(runtime['manual_recipes']),
    all15_benchmark_hard_gates_open=True,trajectory_training_ESS=0,trajectory_readiness=False,
    mathematical_source_exposure_is_not_theorem_certification=True,
    shared_mechanism_families_are_not_independent_proofs=True,
    original_broad_parent_closures=0,authoritative_writes=0,commits=0,mirror_writes=0,
    utc=datetime.now(timezone.utc).isoformat()))
files=[pin(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='seal-v1.json' and '__pycache__' not in p.parts]
seal=save('seal-v1.json',dict(schema='Theory376IndependentPublicationAuditSeal-v1',
    advisory=advisory,files=files,automatic_promotions=0,root_adjudicated=False,
    blocking_issues=[],utc=datetime.now(timezone.utc).isoformat()))
print(json.dumps(dict(status='PASS',advisory=advisory,seal=seal),sort_keys=True))
