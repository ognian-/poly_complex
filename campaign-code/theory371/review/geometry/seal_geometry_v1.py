"""Seal advisory review; never edits the primary packet or root records."""
import hashlib
import json
from pathlib import Path

R=Path('/home/ogi-agent/github/poly_complex')
O=Path(__file__).resolve().parent
G=R/'campaign-code/theory371/geometry'

def read(p):return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p);b=p.read_bytes()
    return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

exact=read(O/'exact-checks-v1.json')
for p in exact['input_pins']:
    q=pin(R/p['path']);assert q['bytes']==p['bytes']and q['sha256']==p['sha256']
candidates=read(G/'candidates-v3.json')
assert len(candidates['scoped'])==8 and len(candidates['pending'])==10
source=read(G/'primary-literal-source-before-constructor-v1.json')
surface=next(x for x in source['source_packets']if x.get('file',{}).get('path','').endswith('03-surface.tex'))
q=pin((R/surface['file']['path']).resolve())
assert q['bytes']==surface['file']['bytes']and q['sha256']==surface['file']['sha256']
lines=Path(q['path']).read_text().splitlines();block=surface['actual_literal_read'][0]
assert lines[block['start_line']-1:block['end_line']]==block['literal']
reasons={
't371-CM15-complete-twelve-rational-exceptional-targets':
 'Independent translated-sign exhaustion and all12 physical trace rows reproduce 33/21/12, the 8/4 orbits and orientation-sensitive anti-trace descent. Inherited physical marking is explicit; no exceptional CH2 class or native standing target follows.',
't371-CM15-joint-exceptional-lattice-index625':
 'All12012 actual target entries reconstructed; exact T/Tb identities and determinant-one B minor prove joint saturation. Small T Smith1^8,5^4 gives index625, confined to the eight-support orbit; separately saturated orbit sum has allSmith1.',
't371-primitive-X15-all-power-divisor-compiler':
 'Actual polynomial-image factor/type and translated-sign rank4 satisfy the norm-one rational-envelope proof. Pairing opposite independent characters proves all-power rational divisor cycle-class generation and 4n^2. Rational Lefschetz(1,1), actual restricted polarization and transported CM endomorphisms are explicit premises; no integral/Chow/native claim accepted.',
't371-CM15-actual-factor-addition-isogeny2025':
 'Independent actual S polynomial kernels, raw image Smith1, saturated bases, projectors and summed lattice give ranks2,4,8, denominators5,3,15 and Smith1^10,3,3,15,15. The native complex torus lattice quotient gives degree2025; no integral product decomposition.',
't371-cubic329-quadratic-unit-class-seed-controls':
 'Independent literal cubic power-basis evaluator and freshly differentiated full9-variable Jacobian reproduce complete affine-kernel child sets for all seven changed rows, all finite counts and pi7 failures/survivors. Hensel square-unit normal forms are mathematically correct; necessary frozen +1 failures are inspected without replay. No general Eisenstein/residue or infinite branch conclusion.',
't371-global-cubic-inverse-full-third-jet':
 'Independent successive coefficient equations reproduce the full third jet and origin nonlinear term. The pinned actual3411-node finite real EML producer remains a premise, not a native geometric adapter. Scoped real/characteristiczero result passes; the frozen proof boundary sentence about necessarily using divided powers requires the append-only qualification recorded below.',
't371-CM15-lower-factor-universal-module-multiplicity':
 'Restricting rank-one K15 modules along inflated odd CM signs gives four K3 copies or two K5 copies. Constancy of Hodge type above each Kd embedding makes basis/trace projections rational Hodge maps after transported CM actions. Source03 requires an actual common smooth connected projective surface and nonzero ordered period, none supplied.',
't371-CM15-actual-restricted-factor-polarizations':
 'Independent physical alternating Gram restrictions have types(5),(3,3),(1,1,3,15), kernelorders25,81,2025 and zero crossfactor blocks. Type-entry product2025 agrees with actual addition degree. X15 duality retains the finite kernel; no exceptional cycle or standing output.'}
rows=[]
for candidate in candidates['scoped']:
    rows.append(dict(candidate_id=candidate['id'],status='PASS',
        scoped_statement=candidate['statement'],accepted_authority='independently reconstructed exact computations and reviewed written scoped mathematics; root adjudication required',
        reason=reasons[candidate['id']],guards=candidate['guards'],remaining_operand=candidate['remaining_operand'],
        broader_parent_closed=False,automatic_promotions=0))
halo=read(G/'conditioned-halo-v1.json')
assert halo['hard_gate_count']==7
for c in halo['clients']:
    assert c['residual_before']==c['residual_after']and c['hard_discharges']==0 and not c['native_client_changed']
trajectory=read(G/'trajectory-advisory-v1.json')
assert trajectory['admissible_training_effective_sample_size']==0 and not trajectory['learned_ranking_executed']and not trajectory['readiness_gate']
advisory=dict(schema='Theory371FreshSkepticalGeometryReview-v1',status='PASS-WITH-APPEND-ONLY-BOUNDARY-QUALIFICATION',
    role='fresh bounded skeptical geometry reviewer',automatic_promotions=0,root_only_adjudication=True,
    review_scope='changed Theory371 geometry; full12 CM15 targets, integral/actualfactor/polarization proofs, changedquadraticunit trees, fulljet actualproducer, literal coverage and lossless storage migration',
    baseline=pin(R/'theory371-baseline.json'),
    candidate_pin=pin(G/'candidates-v3.json'),proof_pins=[pin(G/'proofs-v1.md'),pin(G/'polarization-proof-v1.md')],
    per_candidate=rows,
    pending_candidate_review=[dict(candidate_id=c['id'],status='PASS-PENDING',question=c['question'],
        remaining_operand=c['remaining_operand'],broader_parent_closed=False)for c in candidates['pending']],
    boundary_attack=dict(status='FAIL-OF-OVERSTRONG-FROZEN-SENTENCE;SCOPED-REAL-THEOREM-PASS',
        location='geometry/proofs-v1.md section7 lastparagraph',
        failed_statement='The factorial/characteristiczero guard prevents transport to characteristics2 or3 without a divided-power construction.',
        falsifier='Direct coefficient recursion in Y+Y^3=X uses only inverseD, D=1+3h^2. In characteristic3, D=1 and coefficients(a1,a2,a3-a1^3) satisfy the cubic equation through degree3 without divided powers.',
        exact_append_only_qualification='The Taylor differentiation proof is characteristic zero; no real global EML assertion is transported to positive characteristic. A separate formal coefficient-recursion argument is required there.',
        root_disposition='Root agreed to preserve frozen primary proof and adopt append-only real/characteristiczero qualification, carrying the separate invertibleD formal recursion route as a pending reopened facet.',
        primary_frozen_evidence_mutated=False,scoped_real_jet_unchanged=True),
    exact_checks=pin(O/'exact-checks-v1.json'),review_notes=pin(O/'review-notes-v1.md'),
    coverage=exact['literal_coverage'],archive=exact['lossless_before_archive'],
    source03=dict(primary_file=q,packet=pin(G/'primary-literal-source-before-constructor-v1.json'),
        literal_range=[block['start_line'],block['end_line']],pinned_literal_equals_primary_prefix=True,
        common_smooth_connected_projective_surface_required=True,
        four_rational_Hodge_maps_and_nonzero_ordered_period_required=True,
        algebraic_exceptional_CH2_or_surface_maps_supplied=False),
    inherited_inputs_not_replayed=['physical oriented adjacent-cycle marking','pure-unit +1 failed trees','actual finite EML DAG and peer Lean kernel'],
    native_benchmark=dict(unchanged_hard_gates=7,new_native_outputs=0,exceptional_CH2=False,broader_parent_closures=0),
    trajectory=dict(status='evaluated; no learned training',admissible_training_effective_sample_size=0,
        readiness_gate=False,companion_receipts_are_not_independent=True),
    input_pins=exact['input_pins']+[pin(R/'campaign-code/theory371/root/assignment-geometry-v1.json'),
        pin(R/'campaign-code/theory371/root/operative-inventory-v1.json'),
        pin(R/'campaign-code/theory371/root/source-actions-geometry-v1.json'),
        pin(R/'campaign-code/theory371/root/independent-joint-lattice-v1.json'),
        pin(R/'campaign-code/theory371/root/independent-joint-target-binding-v2.json'),
        pin(G/'conditioned-halo-v1.json'),pin(G/'trajectory-advisory-v1.json')],
    review_scripts=[pin(O/'check_geometry_v1.py'),pin(__file__)],
    authoritative_repo_mutations=0,source_mirror_mutations=0,Git_mutations=0,
    residuals='All10 pending geometry questions and all16 originalparents remain pending; actual exceptional cycles/common-surface maps, fullintegralH4 gluing, cyclepushpull and native target/metric/object adapters remain operands.')
(O/'advisory-v1.json').open('x').write(json.dumps(advisory,ensure_ascii=False,indent=2)+'\n')
seal=dict(schema='Theory371SkepticalGeometryReviewSeal-v1',status='SEALED',automatic_promotions=0,
    advisory=pin(O/'advisory-v1.json'),exact_checks=pin(O/'exact-checks-v1.json'),
    notes=pin(O/'review-notes-v1.md'),candidate_pin=advisory['candidate_pin'],proof_pins=advisory['proof_pins'])
(O/'seal-v1.json').open('x').write(json.dumps(seal,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status=advisory['status'],scoped_passes=8,pending=10,seal=pin(O/'seal-v1.json'))))
