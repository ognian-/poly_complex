"""Bounded successor sequencing advice; root adoption confers no new theorem."""
from pathlib import Path
from hashlib import sha256
import json
import runpy

R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
D = 'campaign-code/theory380/'
api = runpy.run_path(str(R / D / 'continuity-prep/read_inventory_v1.py'))
a = api['Adapter']()


def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())


def read(p):
    return json.loads((R / p).read_bytes())


def write(name, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False) + '\n').encode()
    assert len(raw) < 100_000_000
    f = O / name
    assert not f.exists() or f.read_bytes() == raw
    f.write_bytes(raw)


records_path = D + 'root/selected-records-draft-v1.json'
records = read(records_path)['records']
assert len(records) == 25
specs = [
 ('signed-work2', [8],
  [('work2-original-nonuniform-radius','t361-work2-unbalanced-uniform'),('work2-original-nonuniform-radius','t371-nonzero-star-Work2-full-phase-frontier')],
  'Fix the same four compact periods and the signed adjacent puncture family (a,b,-a,-b), first in a mixed-sign rectangle. Construct exact primal and dual certificates at candidate integer-sector vertices and prove sector coverage before extending the phase formula.',
  'A sign-changing star sum and a retained nearest-integer tie are hostile controls; a bounded sector search is not the continuum optimum.',
  'A new signed integer sector or changed weighted norm reopens the phase partition. Keep dense84 phases and all minimizer orbits pending.'),
 ('multiplicative-higher-coherence', [9,13],
  [('compiler-general-higher-fillers','t368-general5-apex6-choice-coherence'),('poly-work2-polynomial-extension','t365-original-cubical-exterior-question')],
  'Form the explicit associativity defect of the admitted binary power homotopy on three integral cochains, with all three sign characters. Solve its next homotopy equation on the original addressed complex; separately construct an augmentation-compatible X3-to-exterior chain map before transporting products.',
  'Use odd/even powers and a nonzero seam defect; do not replace the original punctured complex by the exterior augmentation resolution.',
  'A degree-three operation with retained face and Koszul signs triggers a cone/A-infinity test. Higher coherence and Whitehead/Postnikov realization remain separate.'),
 ('non-top-integral-correction', [14],
  [('t356-affine-native-chain','t372-frontier-entire-native-degree2-integral-filling-correction')],
  'Use degree two of the original three-skeleton, where the next coboundary is nonzero. Supply a rational cochain whose actual degree-three coboundary is integral, construct an integral correction preserving that coboundary, and compare its coefficient norm to centered rounding.',
  'Require an example where coefficientwise rounding violates the coboundary condition. The completed top-degree sharp1/2 bound is an input, not a new correction experiment.',
  'A marked next differential and a nontrivial integral-coboundary constraint trigger source19 execution; retain the original integral lift and all minimizer choices.'),
 ('higher-lie-matching', [10],
  [('compiler-general-higher-fillers','t369-positive-weight-Lie-resolution-labelled-cylinder')],
  'Compute the next nonzero normalized joint-face kernel above weight7 after adjoining all six existing degree-three fillers, then construct its actual matching map and check both labelled cylinder endpoints.',
  'Distinguish a rational kernel basis, an integral lattice and an original geometric attachment; testing a single extra cycle does not establish completed acyclicity.',
  'New kernel generators or integral torsion reopen matching and augmentation-section obligations.'),
 ('general-integral-exterior-module', [13],
  [('exterior-schreyer-general-transfer','t366-general-integral-exterior-resolution')],
  'Choose a nonaugmentation marked exterior module already allowed by the original question; compute the first syzygy over Z, its saturation and the semilinear power comparison with explicit changed generators.',
  'A torsion quotient or nonunit Smith factor must remain visible; a field Schreyer computation cannot certify integral exactness.',
  'An actual integral presentation with the source Groebner/PBW hypotheses checked triggers the source-to-module adapter.'),
 ('original-recorder-from-real-eml', [11,22],
  [('376-fold-full-tail-history','t366-initialized-rational-checkpoint-decoder'),('dispatch-recorder-native-compiler-adapter','t371-persistent-recorder-whole-partial-domain-inverse')],
  'Give explicit retained state registers and encoder/decoder maps between the original initialized tag/rho receiver and the real Hénon transition, or isolate an exact obstruction on two distinct initialized tails. Compare the actual Hamiltonian forcing and all seam neighborhoods.',
  'Erasing a history coordinate, using fresh random refinement or preserving determinant1 does not supply the original inverse, state or metric.',
  'An initialized native register assignment with whole-tail inverse and supplied forcing triggers the compiler/Fold transport.'),
 ('native-jets-and-supported-gluing', [6,22],
  [('376-eml-affine-jet','t368-later-actual-ruled-surface-nonlinear-third-jet-quotient'),('376-object-retained-transition','t369-actual-ruled-surface-full-weight5-jet-and-ramification')],
  'Bind ordinary first/second/third derivative registers to the EML object language, then compute the transition on overlapping charts of the actual supported ruled open, retaining the72 v1 a1 term and the dlog change of trivialization.',
  'A local ordinary-jet formula is not a global invariant section; test the missing base fibre, boundary residues and full metric rather than only the top symbol.',
  'A genuine overlap cocycle and native derivative-register map reopen global jet/response comparison.'),
 ('conditional-rational-gamma', [15,16],
  [('gamma-stein-charts','t376-retained-Gamma-Poisson-chart-metric-fibres-remaining-operand'),('gamma-stein-charts','t361-original-clock-actual-law-cell')],
  'Extend retained conditional sampling from integer to a changed rational-shape list, first at common rate. Use the admitted fixed-bit independent-Gamma envelopes to certify normalized fractions and total preservation, including a small-denominator event bound; treat unequal rates as a separately normalized tilted simplex law.',
  'Conditioning on successful output is not exact sampling; preserve ideal fair-bit assumptions, fallback and failure probability. Supplied total does not restore forgotten original masses or labels.',
  'A certified rational conditional kernel with changed and hostile public inputs triggers the object-law adapter; original deterministic Fold inversion remains separate.'),
 ('original-branch-rdic-variational', [17],
  [('gamma-relative-optimal-entropy','t365-full-metric-variational-question'),('gamma-native-finite-ancilla','t369-original81-accessible-character-BKM-corners')],
  'Optimize the actual smooth branch test family with exact scalar log enclosures, then test a noncommuting ancillary family against its E3 reference. Keep the full original upper bound and branch-only lower bound distinct; next add an admissible angular perturbation in the actual generator core.',
  'Use faithful states approaching a boundary and compare BKM lambda with small-perturbation entropy2lambda; do not declare an optimum from finite sampling.',
  'A rigorous lower bound on the original angular/core sector or a better admissible state reopens the complete RDIC constant.'),
 ('smooth-two-sided-cp-domain', [19],
  [('rdic-normalized-diffuse-gamma','t372-frontier-analytic-finite-defect-and-reverse-Lipschitz-hostiles'),('object-jacobian-metric-gamma-rdic','t366-common-selected-geometric-entropy-adapter')],
  'Replace the cell inclusion by an actual heat-smoothed positive state-preserving map. Compute both compositions, both original geometric Lipschitz bounds and the generator-domain defect on the same Fourier input, at each declared amplification.',
  'Heat smoothing may destroy the finite-side exact retraction. Keep that defect, operator-norm Lipschitz constants and the original variable-density measure explicit.',
  'Two controlled original-domain directions, not forward approximation alone, trigger the source C1 approximate-order theorem.'),
 ('radial-memory-retained-process', [20],
  [('cosine-metric-gamma-native-adapter','t367-cosine-nonlumpability-shared-clock'),('object-jacobian-metric-gamma-rdic','t368-rank-six-Fermat-law-tensor-with-fibres')],
  'Construct the actual joint radial/simplex process and its retained-clock interface, then compare a two-time observable with the compressed family. Investigate the boundary A=2 using cutoffs before claiming a second derivative.',
  'Preserve weak versus strong generator domains and dependence of the random clock; equal stationary marginals do not supply a Markov quotient.',
  'A joint-clock/core map or a justified lower-shape domain classification reopens original response transport.'),
 ('contact-critical-boundary', [18],
  [('ricci-spectral-rdic-bridge','t368-contact-Ricci-exact-spectral-trajectory'),('ricci-normalized-spectral-trace-choice','t370-analytic-contact-critical-multiscale-product-law')],
  'Analyze the missing beta=1/2 toral row regime with all q labels retained and compare its normalized law to a separately specified fixed-lattice Ricci trajectory; keep A_u until the actual u-to3 limit.',
  'A family of varying lattice markings is not itself a Ricci flow, and local curvature equality does not identify the normalized spectral state.',
  'A marked period/state/core map or a solved fixed-lattice Ricci ODE triggers native RDIC comparison.'),
 ('original-damped-stein-foxh', [15,21],
  [('gamma-stein-jump','t369-original-infinite-mean-independent-damped-jump-discrepancy'),('foxh-positive-heat-producer','t370-original-clock-uniform-atomic-tail-inverse-Mellin-producer')],
  'Prove absolute integrability of the original infinite-mean law for the damped independent-leg observers, obtain a finite Gram limit with explicit tail error, and test the original Mellin branch/strip before any Fox-H representation.',
  'Equal-rate fusion must leave the observer Gram unchanged while erasing ordered chart history; bounded fractional coupling does not control entropy or unrestricted Mellin tails.',
  'A certified original-law tail/domain estimate triggers reusable observer execution; an actual positive heat parameter set triggers the Fox-H branch test.'),
 ('cm11-integral-cycle-and-cochain', [0,1,23,24],
  [('compiler-cm-primitive-field-extension','369-frontier-CM11-physical-marking-and-target-bridge'),('hodge-kuga-satake-tensor','370-geometry-CM11-special-target-correspondence')],
  'Mark the polarization/endomorphism Poincare divisor classes in the chosen local Tate basis and compare their integral span with the rank-five invariant lattice at2 and the23-primary jump atp67. In parallel supply a geometric cochain Frobenius model whose H2 operator is the admitted matrix before lifting its retained comparisons.',
  'The rank45 mod2 fixed space is not the integral cycle lattice; distinguish retained-residue affine directions from an unconditioned kernel and H1 pullback from its Tate dual.',
  'An explicit divisor-to-Tate lattice map or chain-level Frobenius comparison triggers cycle saturation and prescribed target tests. Rational divisor generation alone supplies neither.'),
 ('cm15-new-h1-surface', [5],
  [('compiler-cm-primitive-field-extension','370-geometry-CM15-nonproduct-surface-rational-maps'),('hodge-kuga-satake-tensor','370-geometry-CM15-explicit-exceptional-rational-cycle')],
  'Choose a nonample cyclic branch system with a demonstrably nonzero H1(L^-i), or a different actual surface, and construct the four specified rational H1 maps. Compute their ordered cup on that surface before the switch/cycle recipe.',
  'Smooth ample covers and blowups retain the completed zero-cup obstruction. A genus-two curve or complex period witness alone cannot supply a surface H4 witness.',
  'New rational H1 with the required CM labels and a nonzero ordered four-cup reopens CM15; preserve both switches,12 directions,index625,isogeny2025 and integral5 gluing.'),
 ('cubic-divisor-outside-ajv', [3],
  [('hodge-cubic329-producer-growth','t368-geometry-affine-V-positive-Chow-vanishing-residual'),('hodge-cubic329-target-membership','t365-standing-target-literal-operand-question')],
  'Produce an independently marked divisor on F(X) outside AJ(V), with equations or an independently certified target class, then apply the inverse cylinder and compute exact pairings against h2 and S.',
  'The existing scroll and Plucker divisor recipes span only V. Betti equality does not assert Chow rational equivalence, effectivity, Q descent or integral inversion at2/3.',
  'A new Fano divisor/target beyond the two-dimensional declared lattice triggers an actual new cubic surface cycle.'),
 ('cm19-new-proper-seed', [4],
  [('compiler-cm-primitive-field-extension','t376-CM19-one-nontautological-proper-seed-question')],
  'Leave the six tested rotation families and construct a proper mixed CH2 seed or a genuinely different H1 carrier, pinning its CM action and the prescribed simple factor before tensoring.',
  'A matching dimension or one eigenbucket is insufficient; retain the center/maximal-field argument for proper isogeny factors and all target coefficient/spin/metric guards.',
  'An independently identified proper factor or mixed cycle outside the bounded excluded families reopens the CM19 producer.'),
 ('original-circle-floer-quilt', [2,20],
  [('categorical-moment-floer-adapter','t365-closed-periodic-moment-Floer-question')],
  'Construct the original higher-dimensional diagonal-S1 response at a regular level, its induced brane/spin/local-system data and first disk or quilt comparison. Compare with the new independent-torus response through an actual correspondence.',
  'Do not replace S1 by T^n, infer source-induced choices from selected opposite signs, or identify equality of moment laws with an operator or Floer map.',
  'An original-carrier brane and continuation/quilt counts trigger the categorical response adapter.'),
 ('relative-jacobian-closure-maps', [7],
  [('compiler-genus2-jacobian-gluing','t367-genus2-three-CH2-closure-maps'),('compiler-global-retained-choice','t366-genus2-universal-boundary-monodromy')],
  'Extend the rigidified varying Poincare family to one actual universal boundary stratum and construct a declared closure-cycle map with its branch-swap and stability labels, then compare the required six/fifteen targets.',
  'A constant nodal curve with varying sheaf is not the universal curve or all boundary closures; retain base twists and the nonseparating extension as separate inputs.',
  'A proper family with actual closure cycles and equivariance reopens the full genus-two compiler comparison.'),
 ('supported-log-boundary-and-exceptional-periods', [6,7],
  [('compiler-multi-rees-degeneration','369-frontier-multi-Rees-valid-compactification'),('compiler-multi-rees-degeneration','t370-ordered-double-cover-multiplicity')],
  'Test a valid alternate compactification or boundary treatment for the supported ruled chart whose actual K+D equals pullback[P]. Separately insert the new genus-two exceptional cover into a proper semistable total space and compute its marked nearby-cycle map.',
  'The literal current compactification is not log Calabi-Yau. Removing the base branch divisor by even parity does not remove the covering exceptional curve; its H1 is not a surface four-cup.',
  'An actual common-open log-CY/Rees family or a semistable total-space period map triggers the original multi-Rees comparison.'),
 ('property-t-lattice-correspondence', [12],
  [('discrete-lie-boundary-building','t369-nonextendable-SL3-subgroup-sign-and-induced-rank7')],
  'On the actual characteristic-zero property-T lattice receiver, construct one finite-index twisted correspondence with subgroup indices, cocycle and an explicit boundary/building map. Use Heisenberg contact parity only as a separate retained-choice control.',
  'A nilpotent subgroup embedding or integral contact lift is not the required reductive lattice map; keep subgroup nonextension and induced-module guards.',
  'An actual finite-index subgroup/cocycle pair with equivariant boundary data triggers the source arithmeticity route.'),
 ('original-filtered-solid-comparison', [23,24,1],
  [('prismatic-filtered-native-receiver','t371-finite-DVR-to-actual-prismatic-tower'),('prismatic-filtered-native-receiver','t369-nonsplit-finite-filtered-minor-specialization')],
  'Supply one actual original filtered/prismatic cochain complex with geometric Frobenius and the retained lower comparison. Bind every filtration stage to the finite correction solver, prove compatibility across levels, and then separately check the tensor/limit conditions for the requested solid realization.',
  'A cohomology matrix or fixed-rank ordinary inverse limit does not identify a geometric chain map or justify solid tensor exchange. A chosen residue requires descendants at every level.',
  'An actual chain/Frobenius/filtration map with the required finite-free or derived hypotheses triggers the original receiver comparison.')
]

tests = []
for ident, indices, pairs, experiment, hostile, trigger in specs:
    refs = []
    for cid, fid in pairs:
        entry = a.entries[cid, fid]
        assert entry['operative_assignment_required']
        payload = a.binding_payload(cid, fid)
        refs.append(dict(commitment_id=cid, facet_id=fid,
            original_question_ref=a.parents[cid]['question_record'],
            inherited_binding_ref=entry['inherited_operative_record'],
            current_theory379_receiver_ref=payload['latest_theory379_receiver']['latest_coverage_ref'],
            all_context_refs=payload['all_context_refs']))
    proofs = set()
    for i in indices:
        if i < 8:
            proofs.update([D+'geometry/primary-proofs-v1.md',D+'geometry/receiver-source-proofs-v1.md',D+'review-geometry/review.md'])
        elif i < 15:
            proofs.update([D+'integral-history/primary-proofs-v1.md',D+'review-integral/review.md'])
            if i == 13: proofs.add(D+'integral-history/integral-exterior-proof-v1.md')
            if i == 14: proofs.update([D+'integral-history/quantitative-correction-proof-v1.md',D+'review-integral/top-degree-correction-v1.md'])
        elif i < 23:
            proofs.update([D+'analytic/primary-proofs-v1.md',D+'review-analytic/review.md'])
        else:
            proofs.update([D+'root/retained-lift/proof-v1.md',D+'review-integral/review.md'])
    tests.append(dict(id=ident, consumes_record_ids=[records[i]['id'] for i in indices],
        original_selected_clause_refs=[dict(manifest=pin(records_path),json_pointer='/records/'+str(i)) for i in indices],
        declared_parent_question_refs=[a.parents[cid]['question_record'] for cid in sorted({c for i in indices for c in records[i]['parents']})],
        proof_and_review_pins=[pin(p) for p in sorted(proofs)],
        review_qualifications_override_unqualified_primary_or_draft_wording=True,
        existing_bindings=refs, experiment=experiment, hostile_controls=hostile,
        missing_producer_and_reopening_trigger=trigger, status='advisory-next-attempt-not-executed',
        completed_clauses_are_inputs=True, broader_parents_remain_open=True,
        automatic_promotions=0))

reviews = [D+'review-'+lane+'/review-v1.json' for lane in ['geometry','integral','analytic']]
seals = [D+'geometry/final-seal-v1.json', D+'analytic/seal-v1.json',
         D+'integral-history/final-seal-v1.json', D+'root/retained-lift/primary-seal-v1.json']
verified = 0
for path in seals:
    seal = read(path)
    for item in seal.get('files', seal.get('artifacts', [])):
        f = Path(item['path'])
        if not f.is_absolute(): f = R / f
        b = f.read_bytes()
        assert len(b) == item['bytes'] and sha256(b).hexdigest() == item['sha256'], str(f)
        verified += 1
assert {rid for t in tests for rid in t['consumes_record_ids']} == {r['id'] for r in records}
reviewed_ids = set()
for path in reviews:
    d = read(path)
    for r in d.get('records', d.get('candidates', [])):
        reviewed_ids.add(r.get('id',r.get('record_id')))
assert reviewed_ids == {r['id'] for r in records}
pins = [pin(records_path),pin(D+'root/mathematical-adjudication-draft-v1.md')]
pins += [pin(p) for p in reviews+seals]
write('next-tests-v1.json',dict(schema='Theory380AdvisorySuccessorTests-v1',
    authority='Sequencing advice only; root must adopt and preserve final mathematical qualifications.',
    inputs=pins, complete_shared_scope=a.documents['opening_scope'],
    complete_assignment_bundle=api['BUNDLE'], counts=a.counts(),
    complete_frontier_required=dict(parents=63,facets=557,bindings=2298,literal_source_actions=46,
        historical_contexts=5307,completed_whole_inputs=86,new_scoped_clause_inputs=25),
    tests=tests, new_parent_ids=[],new_facet_ids=[],whole_binding_closures=0,
    sequencing_is_not_scope_reduction=True,all_other_literal_obligations_remain_mandatory=True,
    protected_effort=dict(minimum_fraction='1/4',actual_implementation_required=True,
        candidate_portfolio=['multiplicative-higher-coherence','non-top-integral-correction',
            'general-integral-exterior-module','conditional-rational-gamma',
            'smooth-two-sided-cp-domain','original-circle-floer-quilt','original-filtered-solid-comparison'],
        administrative_preparation_credit=0),automatic_promotions=0))
write('validation-v1.json',dict(status='PASS',tests=len(tests),all25_reviewed_records_consumed=True,
    exact_existing_binding_refs=sum(len(t['existing_bindings']) for t in tests),
    new_parent_or_facet_ids=0,full_frontier_carried_by_pin=True,
    sealed_primary_files_verified=verified,loaded_documents_verified=a.verify(),
    mathematical_execution_claimed=False,automatic_promotions=0))
print(json.dumps(dict(status='PASS',tests=len(tests),records=25,
    existing_binding_refs=sum(len(t['existing_bindings']) for t in tests),sealed_primary_files_verified=verified)))
