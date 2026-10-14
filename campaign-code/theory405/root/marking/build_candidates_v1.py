from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).parent
def pin(p):
    p=Path(p); raw=p.read_bytes()
    return dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest())
def freeze(name,o):
    target=D/name
    assert not target.exists()
    target.write_text(json.dumps(o,indent=2)+'\n')

prior=json.loads(Path('campaign-code/theory404/root/selected-records-input-v2.json').read_bytes())['records'][88]
row=dict(schema='Theory405RootMarkingCandidate-v1',ordinal=89,
    id='t405-original-pham-kernel-projector',
    title='Original Pham algebraic kernel and transcendental projector from certified symmetry isolation',
    lane='root-marking',automatic_promotions=0,root_adjudication_required=True,independent_review_required=True,
    actual_receiver='Literal Theory396 rank16 primitive K inside the20 transported Pham cycles on the fixed rho18 K3; the same reduced centered correspondence C to Eplus times Eomega.',
    statement='Actual tau and order4 g symmetries, the existing certified period matrix and an independently integral action premise determine the complete primitive algebraic kernel12 in the original marking. Its exact rank4 self-adjoint transcendental projector has denominator4. The full primitive T lattice has determinant2304 and Smith4,4,12,12, fixing the actual C-transpose image index at3. A separately callable service returns exact decompositions; thirteen controls pass.',
    remaining_operand='Actual named18 divisor-to-Pham comparison, elliptic Betti4-by16 matrix of C, full compact gluing, closed product-cycle coordinates, compatible family marking and polynomial output for arbitrary original marked H4.',
    next_exact_test='Intersect one actual named conic or divisor with the explicit original kernel basis to determine its literal coordinates; use the computed T lattice and index3 correspondence to determine one actual elliptic Betti column of C, then compose with full40 equations. Retain the conic pencil and special84/octic branches.',
    guards=['An actual integral action is essential to integer isolation; an approximate period zero alone does not establish algebraicity.',
            'The full kernel and projector use the original marking; an arbitrary lattice isometry cannot identify named divisor equations.',
            'Exact and interval computations plus written geometric proof have distinct authority. Selective Lean proves only reusable integer-isolation and conditional kernel implications.',
            'The rational projector has denominator4; the algebraic-plus-transcendental integral sum has index256 in K. The full compact gluing matrix remains missing.'],
    parents=prior['parents'],test_ordinals=[23,29,78,88,89],source_action_ordinals=prior.get('source_action_ordinals',[]),
    evidence=[pin(D/n) for n in ['original-symmetry-lattice-v1.json','original-second-symmetry-v1.json','lattice-consequences-v1.json','source-consumption-v1.json','decomposition-service-validation-v1.json','lean-boundary-receipt-v1.json','derivations-v1.md']],
    callable_services=['t405-original-pham-decomposition'],native_composable=False,full_parent_closed=False,status='CANDIDATE-PENDING-FRESH-REVIEW')
freeze('proposed-records-v1.json',dict(schema='Theory405RootMarkingProposedRecords-v1',automatic_promotions=0,records=[row]))
contract=dict(schema='Theory405PortableMechanismCandidate-v1',automatic_promotions=0,
    id='known-integral-action-from-certified-separating-periods',
    inputs=['An independently existing actual endomorphism of the exact integral receiver and marking.',
            'A rigorously enclosed separating period matrix M with determinant excluding zero.',
            'An exact pullback action on the specified de Rham forms, giving an enclosed right side Y.',
            'Every entry of M inverse times Y lies in one open unit interval about an integer.'],
    conclusion='The matrix of the independently existing integral action equals the isolated integer matrix.',
    missing_producer_guard='Without independently established existence and integrality, do not round or promote a numerical period kernel to a geometric operation.',
    hostile_controls=['A noninteger n+1/4 lies in the same half interval but does not equal n.',
                      'A singular period matrix does not identify action on its kernel.',
                      'A changed receiver or marking does not inherit the old geometric action premise.'],
    actual_instantiation=pin(D/'original-second-symmetry-v1.json'),
    formal_boundary=pin(D/'lean-boundary-receipt-v1.json'),proof=pin(D/'derivations-v1.md'),
    native_composable=False,status='REVIEW-CANDIDATE')
freeze('portable-mechanism-candidate-v1.json',contract)
feedback=dict(schema='Theory405RootMarkingDiscoveryFeedback-v1',automatic_promotions=0,
    questions=pin(D/'questions-before-probes-v1.json'),
    searches=[pin(D/n) for n in ['search-original-symmetry-v1.json','search-original-conics-v1.json','search-source-braid-v1.json']],
    proposal='Use actual symmetries retained by the original transport. After tau leaves four missing directions, use g and certified periods to recover its independently integral action.',
    probes=[pin(D/n) for n in ['original-symmetry-lattice-v1.json','original-second-symmetry-v1.json','lattice-consequences-v1.json']],
    surprise='Certified analytic periods determine an exact algebraic projector in the original marking when a known integral geometric action supplies discreteness. All twelve kernel directions become explicit.',
    bounded_negative='This does not recover named divisor equations from annihilating periods; the elliptic Betti comparison and ordered conic matrix remain.',
    next_watch='Actual divisor intersection chains or elliptic push Betti coordinates can now compose with the original projector and full40 equations.',
    cross_line_dependence=['Pham/poly integral marking','Gamma/Beta endpoint and rigorous period continuation','actual geometric correspondence and symmetries','retained lattice gluing and index guards'],
    source_receipt=pin(D/'source-consumption-v1.json'),new_novelty_claim=False)
freeze('discovery-feedback-v1.json',feedback)
print('Root marking candidates frozen for fresh review')
