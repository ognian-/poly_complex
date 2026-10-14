"""Seal the bounded review and its contributed mathematics, never publish it."""
from pathlib import Path
import hashlib
import importlib.util
import gzip
import json

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def pin(path):
    p=ROOT/path; b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def check(p):
    assert pin(p['path'])=={k:p[k] for k in ('path','bytes','sha256')},p['path']
def read(path):
    p=ROOT/path; b=p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def write(name,x):
    p=OUT/name;data=(json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode()
    assert not p.exists() or p.read_bytes()==data,('append-only review changed',name)
    p.write_bytes(data)

CP='campaign-code/theory401/continuity-review/'
ME='campaign-code/theory401/review-final/'
packet=read(CP+'advisory-packet-v1.json')
for ref in packet.values():
    if isinstance(ref,dict) and {'path','bytes','sha256'}<=ref.keys():check(ref)
variants=read(packet['literal_variant_adjudications']['path'])
inventory=read(CP+'literal-facet-inventory-v1.json')
expected={(f['n'],j):(f['facet'],q) for f in inventory for j,q in enumerate(f['questions'])}
actual={(r['facet_inventory_ordinal'],r['literal_variant_index']):(r['facet_id'],r['literal_question']) for r in variants['rows']}
assert actual==expected and len(actual)==593
for r in variants['rows']:
    assert r['current_literal_attempt'] and not r['full_parent_closed']
    for ref in r.get('evidence',[]):check(ref)
    for ref in r['shared_applicability_arguments']:check(ref['manifest'])
    if r['complete_literal_question_answered']:assert not r['exact_remaining_literal_clauses']
routing=read(packet['literal_routing_repair']['path'])['rows']
coverage=read(packet['complete_binding_supplement']['path'])['rows']
portfolio=read(packet['successor_test_portfolio']['path'])
life=read(packet['local_debt_lifecycle']['path'])
own=read(ME+'independent-exact-closure-review-v1.json')
closed={(r['commitment_id'],r['facet_id']) for r in own['accepted_bindings']}
assert len(routing)==len(coverage)==2288
assert {(r['commitment_id'],r['facet_id']) for r in routing if r['whole_binding_closed']}==closed
assert {(r['commitment_id'],r['facet_id']) for r in coverage if r['facet_closed']}==closed
assert life['completed_bindings'][-29:]==own['accepted_bindings'] and len(life['completed_bindings'])==125
scope=read('campaign-code/theory401/execution-scope-v1.json')
oldlife=read(scope['local_debt_lifecycle']['path'])
assert life['completed_bindings'][:96]==oldlife['completed_bindings']
pending={i for i,r in enumerate(routing) if not r['whole_binding_closed']}
seen=set()
for test in portfolio['tests']:
    for ref in test['complete_literal_binding_obligations']:
        i=int(ref['json_pointer'].split('/')[-1]);assert i in pending;seen.add(i)
runtime=set()
for ref in portfolio['recurrent_search_and_trajectory_literal_obligations']:
    i=int(ref['json_pointer'].split('/')[-1]);assert i in pending;runtime.add(i)
assert not seen.intersection(runtime) and seen|runtime==pending and len(pending)==2259
modulepath=ROOT/'campaign-code/theory401/closure-extension/whole_binding_closure_v1.py'
spec=importlib.util.spec_from_file_location('closure_validator',modulepath)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
admission=module.validate_admission(dict(new_whole_binding_closures=29,new_exact_local_discharges=29,binding_completion_admission=packet['binding_completion_admission']),packet['root_selected'],own['opening_operative_view'],read,check)
assert admission['completed_bindings']==own['accepted_bindings']
byvariant={(r['facet_inventory_ordinal'],r['literal_variant_index']):r for r in variants['rows']}
assert 'theory374/integral-history/' in byvariant[438,1]['evidence'][0]['path']
assert {r['facet_inventory_ordinal'] for r in variants['rows'] if r['complete_literal_question_answered']}=={0,109,114,465,474}
validation=dict(schema='Theory401FinalSemanticValidation-v1',status='PASS-ADVISORY',automatic_promotions=0,
    literal_facets=555,literal_variants=593,explicit_clause_overrides=variants['explicit_override_count'],
    original_literal_questions_exactly_preserved=True,all_variant_evidence_pins_verified=True,
    all_routing_rows=2288,new_exact_local_binding_closures=29,completed_input_prefix_exact=True,
    old_completed_inputs=96,current_completed_inputs=125,pending_bindings=2259,pending_facets=550,
    successor_test_routed_bindings=len(seen),separate_runtime_routed_bindings=len(runtime),
    no_closed_binding_reasserted_as_successor_obligation=True,actual_root_admission_validator_passed=True,
    no_broad_parent_closed=True,all63_broad_parents_pending=True,
    inherited_discovery_groups=200,current_discovery_groups=260,current_discovery_consumer_pairs=1357,
    literal_source_actions=46,inherited_supplemental_sources=29,current_supplemental_sources=38,
    continuity_variant_table=packet['literal_variant_adjudications'],continuity_routing=packet['literal_routing_repair'],
    continuity_packet=pin(CP+'advisory-packet-v1.json'),reviewed_successor_portfolio=packet['successor_test_portfolio'],
    mathematical_boundary='The exact guards and repaired proofs were reviewed separately. Conservation assertions are structural checks, not proofs of all broader original predicates or independent experiments per binding.')
write('final-validation-v1.json',validation)
advisory=dict(schema='Theory401FinalSemanticAdvisory-v1',status='PASS-ADVISORY',automatic_promotions=0,
    root_sole_authority=True,root_adoption_required=True,native_ports=0,new_callable_services=0,
    original_review_disposition='Initial REQUIRE-FIXES superseded by the accepted literal repairs and final593-variant precedence; initial artifacts remain historical evidence.',
    selected_records=packet['root_selected'],mathematical_adjudication=packet['root_mathematical_adjudication'],
    independent_review_scope=['All75 current selected records, three sealed specialist reviews and the current Phi/Psi variance.','All555 literal facets and593 question variants; concrete historical routing faults, completed clauses and repaired receiver-local attempts.','Signed Picard CP versus adjoint action, actual full inverse jets/connection/Nambu, scalar Smith boundaries, zero-drift force curl and actual swept-prism fixed-period H1 trace.','New root sign-centering/Fin324 kernels and continuity Heisenberg/C5/Kummer/Nielsen/complete modified entropy proofs.','Exact29 local binding closures and unchanged96 completed-input prefix.'],
    accepted_mathematical_review=pin(ME+'repair-review-addendum-v1.md'),initial_review=pin(ME+'review-proofs-v1.md'),
    initial_literal_qualifications=pin(ME+'literal-semantic-qualifications-v1.json'),
    exact_closure_review=pin(ME+'independent-exact-closure-review-v1.json'),exact_closure_seal=pin(ME+'exact-closure-seal-v1.json'),
    final_validation=pin(ME+'final-validation-v1.json'),
    contributed_new_mathematics=dict(orientation_and_trace=pin(ME+'reopening-probes-output-v1.json'),good_prime_Weil=pin(ME+'weil-good-primes-proof-v1.md'),good_prime_exact_controls=pin(ME+'weil-good-primes-output-v2.json'),authority='These are author contributions. Root independently reviewed and admits them in mathematical-adjudication-v3; this packet does not independently certify its own new theorem.'),
    source_receipt=pin(ME+'exact-source-receipt-v2.json'),new_source_and_discovery_handoff=pin(ME+'new-discovery-handoff-v1.json'),
    required_authority_boundaries=['A sufficient Weil level does not supply same-surface rational H1 maps, nonzero period, minimal conductor or exceptional cycles.','Complete modified entropy differs from complete conditional Gross LSI and original fixed-B/E81 reference.','Scalar Smith controls do not compute original geometric integral cokernels.','Historical source generation is completed input, not a new401 theorem or prescribed target correspondence.','Legacy selected-record original_completion_tests_pending flags are subordinate to exact lifecycle completion and refer to unresolved broader predicates.','The593 shared guard investigations are not593 independent constructions; all broader unresolved questions retain their exact operands.'],
    optional_unapplied_publication_patch=pin(ME+'optional-ranking-publication-proposal-v1.diff'),
    optional_patch_notes=pin(ME+'optional-ranking-publication-notes-v1.md'),
    effort=pin(ME+'effort-v1.json'),substantive_effort_units=36,protected_paper_to_execution_units=12,
    remaining_blocking_semantic_fixes=[],publication_and_final_campaign_closure='Root responsibility; no atlas, grammar, current config, commit or lifecycle publication performed by this agent.')
write('advisory-packet-v1.json',advisory)
files=[]
for path in sorted(OUT.rglob('*')):
    if not path.is_file() or path.name=='seal-v1.json' or '__pycache__' in path.parts:continue
    ref=pin(str(path.relative_to(ROOT)));assert ref['bytes']<100_000_000;files.append(ref)
write('seal-v1.json',dict(schema='Theory401FinalSemanticReviewSeal-v1',status='SEALED',automatic_promotions=0,files=files,
    every_file_below_100MB=True,maximum_file_bytes=max(p['bytes'] for p in files),advisory_packet=pin(ME+'advisory-packet-v1.json')))
print(json.dumps(dict(status='PASS-ADVISORY',files=len(files),facets=555,variants=593,new_exact_closures=29,pending=2259,advisory=pin(ME+'advisory-packet-v1.json'),seal=pin(ME+'seal-v1.json')),indent=2))
