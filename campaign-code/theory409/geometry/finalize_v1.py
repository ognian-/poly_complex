"""Validate and seal this advisory lane. Root alone adopts mathematical claims."""
import ast
import hashlib
import json
from pathlib import Path

D = Path(__file__).parent
def load(p):
    return json.loads(p.read_text())
def pin(p):
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def save(name, obj):
    (D/name).write_text(json.dumps(obj, indent=2) + '\n')

excluded = {'validation-v1.json', 'evidence-manifest-v1.json', 'advisory-packet-v1.json', 'seal-v1.json'}
inputs = [p for p in D.iterdir() if p.is_file() and p.name not in excluded]
cache = {}
pins_checked = 0
def walk(x):
    global pins_checked
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and isinstance(x.get('sha256'), str):
            p = Path(x['path'])
            if p not in cache:
                cache[p] = pin(p)
            assert cache[p]['sha256'] == x['sha256'], ('changed pinned input', str(p))
            if 'bytes' in x:
                assert cache[p]['bytes'] == x['bytes']
            pins_checked += 1
        for v in x.values():
            walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)

parsed = []
for p in sorted(inputs):
    if p.suffix == '.json':
        walk(load(p)); parsed.append(p.name)
    if p.suffix == '.py':
        ast.parse(p.read_text(), filename=str(p))

records = load(D/'proposed-records-v1.json')['records']
assert len(records) == 27 and len({r['ordinal'] for r in records}) == 27
assert all(not r['full_original_predicate_closed'] and r['automatic_promotions'] == 0 for r in records)
coverage = load(D/'coverage-validation-v1.json')
for key, value in {'tests':27, 'owned_literal_bindings':609, 'literal_variants':241, 'source_consumers':139, 'discovery_consumers':744, 'watched_producers':1003}.items():
    assert coverage[key] == value
effort = load(D/'effort-ledger-v1.json')
assert effort['actual_estimated_total'] == 68
assert effort['actual_estimated_paper_implementation'] == 23
assert 4 * effort['actual_estimated_paper_implementation'] >= effort['actual_estimated_total']

runs = [
 ('probe_actual_W_v1.py', ['actual-W-completed-boundary-output-v1.json']),
 ('probe_transitions_excess_v1.py', ['actual-W-conormal-transition-output-v1.json', 'octic-mixed-intersection-output-v1.json', 'raw-W-integral-correction-output-v1.json']),
 ('probe_CM11_Bloch_chain_v1.py', ['CM11-Bloch-chain-output-v1.json']),
 ('probe_conic_family_v1.py', ['conic-joint-padic-family-output-v1.json']),
 ('probe_source_adapters_v1.py', ['twisted-target-equations-output-v1.json', 'CM15-new-donor-output-v1.json', 'cubic-no-quadrics-output-v1.json', 'conductor-tangent-output-v1.json', 'A5-frobenius-operator-guard-output-v1.json', 'moment-nonexact-local-output-v1.json']),
 ('probe_CM19_equianharmonic_v1.py', ['CM19-equianharmonic-output-v1.json']),
 ('probe_original_C11_nygaard_v1.py', ['original-C11-Nygaard-linear-output-v1.json']),
 ('consume_root_NS_v1.py', ['root-NS-producer-consumption-v1.json']),
]
save('validation-v1.json', {
 'schema':'Theory409GeometryValidation-v1', 'status':'PASS',
 'json_files_parsed': len(parsed), 'python_AST_checks':len(list(D.glob('*.py'))),
 'pinned_reference_occurrences_verified':pins_checked, 'distinct_pinned_files_verified':len(cache),
 'exact_coverage':coverage, 'effort_ratio':23/68,
 'executed_evidence':[{'script':pin(D/s), 'command':('python ' if s.startswith('consume_') else './campaign-code/theory361/run-python.sh ') + str(D/s), 'assertions_completed':True, 'outputs':[pin(D/o) for o in os]} for s,os in runs],
 'validation_scope':'The listed mathematical scripts completed during research and emitted these assertion-checked outputs. This finalizer validates syntax, hashes, counts and interfaces; it does not replay geometric proof or substitute for independent review.',
 'resolved_implementation_failures':['Sage matrix/list conversion in the conductor probe', 'Sage ideal quotient API in the pencil probe', 'Sage integer JSON serialization in the Bloch-chain probe', 'String-valued root lattice index normalized at the changed-producer interface'],
 'native_services':0, 'formal_proofs':0, 'automatic_promotions':0,
})
save('evidence-manifest-v1.json', {
 'schema':'Theory409GeometryEvidenceManifest-v1',
 'baseline_commit':'24bf27ac18db694a66bf528c7911f9c60059a505',
 'files':[pin(p) for p in sorted(inputs)] + [pin(D/'validation-v1.json')],
 'authority':'advisory exact computation and written derivation; independent review pending',
 'mathematical_programs_are_research_evidence':True,
 'source_mirror_read_only':True, 'authoritative_atlas_mutations':0, 'git_commits':0,
})
save('advisory-packet-v1.json', {
 'schema':'Theory409GeometrySealedAdvisory-v1',
 'status':'ready-for-independent-review-and-root-adjudication',
 'baseline_commit':'24bf27ac18db694a66bf528c7911f9c60059a505',
 'role':'fresh exact-source and atlas-adapter reader, mathematical attacker',
 'main_derivation':pin(D/'geometry-derivations-v1.md'),
 'manifest':pin(D/'evidence-manifest-v1.json'),
 'validation':pin(D/'validation-v1.json'),
 'proposed_records':pin(D/'proposed-records-v1.json'),
 'root_NS_consumer':pin(D/'root-NS-producer-consumption-v1.json'),
 'priority_review_questions':[
  'Verify actual same-W completed image rings, finite module resolutions, local Ext2 and the exact separation from four408 regular charts.',
  'Verify generic degrees3 and8, contractions3h and4h, F1/F2 orientation, integral correction and the unimodular-splitting implication.',
  'Verify the cubical graph prechain admissibility, proper push,55-term integral boundary identity, and F243/F3 trace orientation4T.',
  'Verify original-rank10 Nygaard domain and integral operator proof; preserve the separation from total syntomic and full95.'
 ],
 'strongest_new_operands':[
  'Six same-W completed normalization modules: quotient lengths1/4 and finite selfExt2 torsion lengths2/6.',
  'Actual55-term CM11 prechain with trace boundary4T, leaving the oriented etale detector evaluation pending.',
  'Integral raw-W algebraic correction and reviewed-producer-conditional full integralHodge40 implication.',
  'All8 original conic labels in one Q4177; actual relative-conic order3 coefficient monodromy.',
  'Twisted Weil-restriction equations/principal polarization, plus a geometrically impossible direct Smith correspondence route.',
  'Bounded new CM15 donor, equianharmonicCM19, cubic-quadric, conductor-tangent, nonexact-Floer, original-C11 and thick-octic passes.'
 ],
 'remaining_original_predicates':'All27 whole original predicates remain pending in this advisory packet. Exact literal, variant, source, discovery and watched handoffs retain their full clauses; local results do not close broader parents.',
 'mathematical_limits':[
  'No full global normalization/Ext/Atiyah/reduced-obstruction gluing or original Cech/state comparison.',
  'No common complex family marking or complete relative18/special84/original134 transport.',
  'No explicit odd-isogeny map/degree/pullback polarization, universal non-tautological-cycle exclusion, or physical Floer response map.',
  'No oriented CM11 etale cochain evaluation, total crystalline/derived-Witt receiver, or global octic24 refined-column proof.',
  'Root actual174-divisor catalog and integral40 service are consumed with independent-review-pending guard; two named individual conic ideals remain pending.'
 ],
 'coverage':coverage,
 'effort':pin(D/'effort-ledger-v1.json'),
 'trajectory_export':pin(D/'trajectory-export-v1.json'),
 'recurrent_lane_scope':'Root owns the frozen blind benchmark and campaign-level policy evaluation. This packet supplies fresh source/surprise passes, typed family trajectories and exact changed/hostile receiver probes. No learned training or service registration is claimed.',
 'automatic_promotions':0, 'root_adoption_required':True,
})
sealed = [p for p in D.iterdir() if p.is_file() and p.name != 'seal-v1.json']
save('seal-v1.json', {
 'schema':'Theory409GeometryAdvisorySeal-v1',
 'status':'sealed-advisory-awaiting-independent-review',
 'files':[pin(p) for p in sorted(sealed)],
 'scope':'Only campaign-code/theory409/geometry; this seal is excluded from its own manifest.',
 'automatic_promotions':0,
})
print(f'PASS sealed geometry advisory: {len(sealed)} files, {pins_checked} pinned references, {len(cache)} distinct inputs,27 ordinals,68/23 effort')
