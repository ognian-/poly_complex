#!/usr/bin/env python3
"""Seal this review-only producer and append feedback without touching owners."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path('/home/ogi-agent/github/poly_complex')
OUT = ROOT / 'campaign-code/theory369/review/integral/twirl'

def pin(path):
    data = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)), 'bytes': len(data), 'sha256': sha256(data).hexdigest()}

def check(record):
    path = ROOT / record['path']
    assert path.stat().st_size == record['bytes'], record['path']
    assert sha256(path.read_bytes()).hexdigest() == record['sha256'], record['path']

def main():
    exact = json.loads((OUT / 'exact-receipt-v1.json').read_text())
    feedback = json.loads((OUT / 'source-guard-feedback-before-construction-v1.json').read_text())
    for record in exact['source_guard_freezes'] + [exact['actual_integral_coefficient_input'], exact['constructor'], exact['full_exact_data']]:
        check(record)
    check(feedback['literal_original_clock_input'])
    check(feedback['source_retrieval'])
    for source in feedback['sources']:
        check(source['pin'])

    successor = ROOT / 'campaign-code/theory369/review/integral/candidate-successor-signed-twirl-v1.json'
    proof_pin = pin(OUT / 'finite-UCP-Gamma-entropy-proof-v1.md')
    exact_pin = pin(OUT / 'exact-receipt-v1.json')
    source_pins = [source['pin'] for source in feedback['sources']]
    query_pins = [pin(path) for path in sorted(OUT.glob('*-source-query-v1.json.gz'))]
    frozen_pins = exact['source_guard_freezes']
    local_proof_authority = 'receiver_local_derivation_advisory_for_root_adjudication'
    result = {
        'schema': 'Theory369SignedRank7TwirlProducerAdvisory-v1',
        'status': 'LOCAL_PRODUCER_COMPLETED_ROOT_PROMOTION_REQUIRED',
        'authority': local_proof_authority,
        'root_accepted_execution_of_previously_frozen_question': True,
        'initial_pending_proposal_preserved': pin(successor),
        'source_origin': {'target_design_supplied_by_parent_before_supplementary_search': True,
                          'first_origin_search_success_claimed': False,
                          'questions_proposals_and_guard_feedback_frozen_before_exact_enumeration': True,
                          'source_pools_preserved': query_pins,
                          'source_theorems_automatically_promoted': 0},
        'pins': {'proof': proof_pin, 'exact_receipt': exact_pin,
                 'full_operators_twirls_cayley': exact['full_exact_data'],
                 'constructor': exact['constructor'],
                 'builder': pin(Path(__file__)), 'preconstruction_freezes': frozen_pins,
                 'literal_Gamma_clock': feedback['literal_original_clock_input'],
                 'actual_coefficient_input': exact['actual_integral_coefficient_input'],
                 'primary_source_ranges_read': feedback['sources']},
        'producer': {
            'id': 'theory369-receiver-local-signed-rank7-finite-twirl-Gamma',
            'coefficient_module': 'Ind_K^{SL3(F2)}(sign(lower2x2 action on F2^2 minus zero)), rank7 over Z then C',
            'declared_unital_algebra': 'A=M7(C)=End_C(C tensor signed integral coefficient module)',
            'unit': 'I7', 'state': 'tau7=Tr/7',
            'actual_group': 'SL3(F2), all168 independently reconstructed',
            'rho': 'rho(g)e_v=chi(r_gv^-1 g r_v)e_gv, actual signed unitary matrices',
            'conditional_expectation': 'E=(1/168)sum_g Ad_rho(g)=tau7(.)I7',
            'fixed_algebra': 'C I7',
            'heat_generator': 'H=Id-E, spectrum0 multiplicity1 and1 multiplicity48 on L2(A,tau7)',
            'heat_semigroup': 'P_t=exp(-t)Id+[1-exp(-t)]E',
            'literal_clock': 'Psi(lambda)=1/2 integral_0^infinity e^-x log(1+3lambda/(4x^2)) dx',
            'Gamma_generator': 'Psi(H)=Psi(1)(Id-E)',
            'Gamma_semigroup': 'Q_u=exp[-uPsi(1)]Id+[1-exp[-uPsi(1)]]E',
            'actual_marginal_at_ancilla_R': 'theta=omega composed with (Id_R tensor E)',
            'complete_entropy': 'D_Araki(omega composed with (Id_R tensor Q_u)||theta)<=exp[-uPsi(1)]D_Araki(omega||theta)',
            'guards': ['complex finite matrix algebra M7, normalized trace and declared scalar expectation',
                       'all normal states and arbitrary von Neumann ancilla, Araki joint convexity explicitly imported',
                       'positive probability clock is an inherited literal input',
                       'finite quotient of SL3(Z); Gamma(2) acts trivially',
                       'changed algebra carrier; signed module alone is not a CP algebra',
                       'no transfer to original81/fullG/group von Neumann algebra/building or native checker'],
        },
        'exact_evidence': {k: exact[k] for k in (
            'all_binary_matrices_examined', 'invertible_matrices',
            'actual_coset_representatives_mod2_matched', 'full_signed_operator_compositions',
            'full_unsigned_operator_compositions', 'actual_schreier_cocycle_compositions',
            'signed_unitarity_operators', 'unsigned_unitarity_operators', 'distinct_signed_operators',
            'finite_signed_kernel_order', 'signed_character_histogram', 'unsigned_character_histogram',
            'signed_character_norm_squared', 'unsigned_character_norm_squared',
            'signed_unsigned_character_inner_product', 'actual_signed_matrix_unit_twirls',
            'actual_unsigned_matrix_unit_twirls', 'projection_clock_compositions')},
        'hostile_controls': [
            {'name': 'same finite group, unsigned carrier', 'outcome': 'non-scalar fixed algebra span(P,I-P); E0(P)=P while E(P)=I/7',
             'strict_scalar_entropy_refuted': 'pure density P stays invariant, D(P||I/7)=log7'},
            {'name': 'integral faithfulness', 'outcome': 'E12(2)!=identity but rho(E12(2))=I7'},
            {'name': 'signed module positivity', 'outcome': 'CP map is declared only after passing to End_C; no positive unital algebra structure is inferred on the lattice'},
            {'name': 'source induction assumptions', 'outcome': 'different stabilizer/central-character theorem not applied; actual finite operators decide'},
            {'name': 'Gamma clock normalization', 'outcome': 'only literal original Psi and Psi1 used; rational controls do not numerically replace it'},
        ],
        'authority_decomposition': [
            {'claim': '168 actual finite operators, compositions, characters and49 matrix-unit twirls', 'authority': 'independently_reconstructed_exact_computational'},
            {'claim': 'unitary representation, irreducibility, UCP conditional expectation, projection spectral and mixture identities', 'authority': local_proof_authority},
            {'claim': 'positive probability clock with stated literal Laplace transform', 'authority': 'inherited_input_from_pinned_analytic_clock'},
            {'claim': 'complete normal-state entropy bound', 'authority': 'receiver_local_proof_using_explicitly_imported_Araki_joint_convexity'},
            {'claim': 'formal Lean verification', 'authority': 'none'},
        ],
        'unchanged_clients': {
            'discrete_Lie': 'rank7 finite coefficient producer supplied; original building, boundary, arithmeticity/native residual gates not discharged',
            'condensed_perfectoid': 'no change; no infinite tower, solid tensor, exact limit or cokernel/kernel replacement supplied',
            'Hodge': 'no change; no rational cycle producer or period-to-cycle certificate supplied',
            'categorical_Kahler': 'no change; no categorical/Floer response adapter supplied',
            'original81_RDIC': 'no algebra/state/generator bridge supplied',
        },
        'successor_questions': [
            {'id': 'signed-rank7-CP-receiver-to-standing-algebra',
             'question': 'Construct a declared CP correspondence from this finite coefficient End receiver to one standing actual algebra, retaining unit, state, expectation, generator and quotient guards.',
             'status': 'pending; no map supplied here',
             'reopening': 'an actual positive unital coefficient/algebra producer with compatible expectation and literal generator'},
        ],
        'automatic_promotions': 0, 'native_checker_calls': 0,
        'authoritative_atlas_writes': 0, 'authoritative_grammar_writes': 0,
        'standing_benchmark_gates_discharged': 0, 'broader_parents_closed': 0,
        'source_mirror_writes': 0,
    }
    advisory_path = OUT / 'advisory-v1.json'
    advisory_path.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    probe_feedback = {
        'schema': 'Theory369SignedRank7QuestionProposalProbeFeedback-v1',
        'question_proposal_guard_freezes': frozen_pins,
        'actual_probe': exact_pin, 'actual_derivation': proof_pin,
        'result': 'SIGNED_FINITE_UCP_GAMMA_PRODUCER_PASS_WITH_CHANGED_CARRIER_AND_QUOTIENT_GUARDS',
        'original_proposal_status_after_root_execution_authorization': 'local concrete receiver constructed; authoritative promotion still root only',
        'search_origin': result['source_origin'],
        'primary_source_feedback': feedback['sources'],
        'hostile_feedback': result['hostile_controls'],
        'residual': result['successor_questions'],
        'native_checker_calls': 0, 'automatic_promotions': 0,
    }
    probe_path = OUT / 'question-proposal-probe-feedback-v1.json'
    probe_path.write_text(json.dumps(probe_feedback, indent=2, sort_keys=True)+'\n')
    own_files = [pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name != 'manifest-v1.json']
    assert max(p['bytes'] for p in own_files) < 100_000_000
    manifest = {'schema': 'Theory369SignedRank7TwirlReviewManifest-v1',
                'files': own_files,
                'source_inputs': source_pins + [feedback['literal_original_clock_input'], exact['actual_integral_coefficient_input']],
                'all_files_below_100MB': True, 'automatic_promotions': 0,
                'local_pin_checks': 'PASS', 'mirror_writes': 0, 'global_writes': 0}
    (OUT / 'manifest-v1.json').write_text(json.dumps(manifest, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'advisory': pin(advisory_path),
                      'proof': proof_pin, 'feedback': pin(probe_path),
                      'manifest': pin(OUT / 'manifest-v1.json'),
                      'local_files': len(own_files), 'all_files_below_100MB': True}, sort_keys=True))

if __name__ == '__main__':
    main()
