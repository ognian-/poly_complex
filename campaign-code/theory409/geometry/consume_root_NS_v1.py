"""Changed-producer guard check; this does not redo root's geometric proof."""
import hashlib
import json
from pathlib import Path

D = Path(__file__).parent
R = D.parent / 'root' / 'marking'

def read(p):
    return json.loads(p.read_text())

def pin(p):
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

actual_path = R / 'second-conic-actual-output-v2.json'
orbit_path = R / 'second-conic-orbit-output-v2.json'
actual, orbit = read(actual_path), read(orbit_path)
catalog_path = R / 'integral-cycle-catalog-v1.json'
service_path = R / 'integral40-service-output-v1.json'
catalog, service = read(catalog_path), read(service_path)
raw = read(D / 'raw-W-integral-correction-output-v1.json')
assert actual['status'] == orbit['status'] == 'PASS'
assert actual['containment'] and actual['smooth_conic']
assert actual['prime_saturated_multiplicity_one']
assert actual['all_degree6_residue_functionals_equal']
assert actual['quadratic_kernel_dimension'] == 1
assert actual['cubic_kernel_dimension'] == 4
assert actual['original22'] == orbit['orbit'][0]['original22']
assert len(orbit['orbit']) == orbit['distinct_classes'] == 12
assert int(orbit['known_plus_mixed_index_in_primitive_NS']) == 1
assert orbit['quotient_smith'] == [1] * 18
assert raw['algebraic_correction_integral'] and raw['transverse_index'] == 1
assert orbit['all_actual_equations_by_declared_automorphisms']
assert catalog['full_primitive_NS_generated'] and int(catalog['known_cycle_index']) == 1
assert len(catalog['generators']) == 174
assert service['status'] == 'PASS' and service['valid_cases'] == 48
assert service['malformed_or_nonHodge_rejections'] == 9 and service['output_mutation_rejected']
out = {
    'schema': 'Theory409GeometryRootNSConsumer-v1',
    'status': 'guarded-consumer-compatible',
    'actual_conic_producer': pin(actual_path),
    'orbit_lattice_producer': pin(orbit_path),
    'full_174_divisor_catalog': pin(catalog_path),
    'root_integral40_service_validation': pin(service_path),
    'raw_W_correction': pin(D / 'raw-W-integral-correction-output-v1.json'),
    'actual_seed_equals_orbit_seed': True,
    'actual_seed_field_degree': actual['field_degree'],
    'orbit_index_in_primitive_NS': 1,
    'inherited_orbit_equations_materialized_flag': orbit['all_actual_equations_by_declared_automorphisms'],
    'inherited_candidate_guard_preserved': orbit['guard'],
    'current_changed_input': 'Root has produced actual equations and all primitive residues for the very seed used by the twelve-image index-one orbit computation.',
    'consumer_implication': 'After independent acceptance of root actual conic and its stated automorphism action, the equations for all images generate NS(S). The integral raw-W correction and inherited primitive transverse pair then generate all integral Hodge40 by the unimodular NS(A)=U splitting.',
    'expected_integral_rank': 2 + 18 * 2 + 2,
    'remaining_root_guards': ['Independent review of root geometric reconstruction and marked automorphism action', 'Full ideal catalog and marked integral134 service evidence are produced and remain root-owned, awaiting independent review', 'Signed divisor recipes for the two old named targets do not produce their single irreducible conic ideals'],
    'other_original_receivers_closed': False,
    'independent_reconstruction_of_root_geometry': False,
    'substantive_effort_credit': 0,
    'automatic_promotions': 0,
}
(D / 'root-NS-producer-consumption-v1.json').write_text(json.dumps(out, indent=2) + '\n')
print('PASS changed root seed matches index-one orbit; integral40 implication remains root-review-pending')
