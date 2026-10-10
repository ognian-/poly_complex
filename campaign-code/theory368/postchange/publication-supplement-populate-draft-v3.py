#!/usr/bin/env python3
"""Freeze a populated NONAUTHORITATIVE supplement draft. No Source/global writes.

Only new publication-supplement-* files in this existing child directory are
written. Exact local proof/source/history evidence is retained; root decides
all admissions. This script does not invoke the inactive publication serializer.
"""
from pathlib import Path
import copy
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
CHILD = Path('campaign-code/theory368/postchange')


def canonical(x): return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
def digest(x): return hashlib.sha256(canonical(x).encode()).hexdigest()
def read(p): return json.loads((ROOT / p).read_text())
def pin(p):
    p = str(p); raw = (ROOT / p).read_bytes()
    return {'path': p, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
def freeze(name, raw):
    assert name.startswith('publication-supplement-')
    p = ROOT / CHILD / name
    assert p.parent == ROOT / CHILD
    if p.exists(): assert p.read_bytes() == raw, 'Use a successor draft version'
    else:
        with p.open('xb') as f: f.write(raw)
    return pin(CHILD / name)
def freeze_json(name, x): return freeze(name, (json.dumps(x, indent=2, sort_keys=True) + '\n').encode())
def unique_pins(ps):
    seen = set(); out = []
    for p in ps:
        key = (p['path'], p['sha256'])
        if key not in seen: out.append(copy.deepcopy(p)); seen.add(key)
    return out


SURPRISE_PATH = CHILD / 'surprise-reader-final-advisory-v2.json'
CONTACT_PATH = CHILD / 'contact-variety-final-advisory-v2.json'
CONTACT_FOLLOWUP_PATH = CHILD / 'contact-variety-followup-advisory-v4.json'
CONTEXT_PATH = CHILD / 'publication-draft-publisher-question-context-v2.json'
CARDS_PATH = CHILD / 'publication-draft-publisher-sourcecards-v1.json'
surprise = read(SURPRISE_PATH); contact = read(CONTACT_PATH)
contact_followup = read(CONTACT_FOLLOWUP_PATH)
context = read(CONTEXT_PATH); old_cards = read(CARDS_PATH)
parents = {r['commitment_id']: r for r in context['rows']}
assert len(parents) == 63 and len(old_cards['cards']) == 35
assert surprise['lead_count'] == len(surprise['leads']) == 3
assert surprise['adjudicated_by'] is None and contact['adjudicated_by'] is None
surprise_pin = pin(SURPRISE_PATH); contact_pin = pin(CONTACT_PATH)
contact_followup_pin = pin(CONTACT_FOLLOWUP_PATH)
common_proof = surprise['written_probe']
assert common_proof == pin(common_proof['path'])

contact_files = [CHILD / 'contact-variety-proof-v1.md',
    CHILD / 'contact-variety-compact-Ricci-extension-proof-v2.md',
    CHILD / 'contact-variety-history-and-global-action-v3.md',
    CHILD / 'contact-variety-independent-reconstruction-v4.md']
combined = ['# Contact algebraic carrier, compact metric extension and global action — advisory proof collection', '',
    'Nonauthoritative proof collection for root review. Original files below are retained verbatim.',
    'The first profile is the earlier incomplete open-carrier metric; the second is its separately checked compact all-a family.',
    'The third records historical antecedents, the nonisogenous old Fermat base, and the actual global nonspin moment graph.',
    'The fourth is the preferred independent compact-chart/divisor/lift route: explicit O_E(p) removes essential GAGA; at p the theta index pairing is n->1-n, while n->-n-1 applies at p-1.',
    'No source-byte pin, arithmetic descent, original native map, ambient Ricci flow, Floer functor or flow/history sensor is supplied by concatenation.', '']
for i, p in enumerate(contact_files, 1):
    combined += ['---', '', '## Retained proof variant ' + str(i) + ': ' + str(p), '',
        'Exact input SHA256: `' + pin(p)['sha256'] + '`.', '', (ROOT / p).read_text(), '']
contact_combined = freeze('publication-supplement-contact-variety-proof-draft-v3.md', '\n'.join(combined).encode())

source_probes = {
 'semigroup-difference-regularity': 'On the fixed g1 Gamma receiver test sup(u>0)||u L T_u||_(Linf->Linf) using retained finite Fourier inputs and explicit constants; the bounded f is an actual hostile to any positive spatial Holder cast.',
 'poly-log-metric-cell-adapter': 'Type a proposed original affine logarithmic/cellular-to-contact comparison before transporting the rough f; reject absent marked maps. Compare the actual log-frequency clock with the old metric homothety without declaring their carriers equal.',
 'object-jacobian-metric-gamma-rdic': 'Retain the full g1 tensor and base eigenvalues 4pi^2 n^2; test the bounded f and its channel-time spatial exponent. A determinant or all Gamma norm domains alone cannot supply a spatial/object-law adapter.',
 'rdic-normalized-diffuse-gamma': 'Separate tau_N(1)=1 from Tr_L2(T_u) and test one named normalized RDIC receiver against the actual scalar operand; a Hilbert-trace-dependent construction must fail on the proved divergent range unless it changes its stated input.',
 'ricci-normalized-spectral-trace-choice': 'Freeze ell and one Ricci h, retain actual central-zero Fourier shells, and compare the resulting divergent Hilbert trace with the fixed normalized state. Construct the remaining full spectrum instead of inferring it from gap or volume.',
 'gamma-diffuse-torus-subordination': 'Use the bounded f as an actual L-infinity input on N and one bounded M2 finite-mode input. Keep matrix-level derivative constants and an original angular/torus expectation map as separate missing operands.',
 'ricci-spectral-rdic-bridge': 'At one frozen Ricci time apply the same log-frequency estimate to retained base eigenvalues; compare with a named normalized RDIC receiver. Do not infer time-uniform constants or a nonautonomous channel.',
 'retained-splitting-parallel-transfer': 'Name the finite coefficient-indexed m2,m2,m4 arrow diagram, form one integral mapping cone and compute its Smith kernel/cokernel without dividing nonunits or identifying the even-power sign source with its target.',
 'compiler-global-retained-choice': 'Materialize the complete finite character-indexed power diagram before any geometric splitting; check all boundaries, coefficient pullbacks and the retained comparison choices. Original X/Q do not satisfy the source simply-connected DGCA theorem.',
 'poly-work2-polynomial-extension': 'Compute the literal m2/m2/m4 composition and one integral cone on original grid3 cells, then require an actual Work2 comparison arrow before transferring correction or polynomial extension; retain nonunit data and source-character changes.',
 'group-tree-path-presentation': 'Use the actual character-indexed cellular/group receiver for the selected direction, construct its named comparison with legal native presentation data and reject any coefficient/truncation identification. A typed group map is required before any tree-path or native rewrite cast.',
 'compiler-general-higher-fillers': 'Construct the full signed graph/Koszul-to-bar comparison in degrees0..4 and restrict it to actual Q. The omitted fourth image and the +2Bv original obstruction must remain visible rather than being filled by a manufactured Q cell.',
 'exterior-schreyer-general-transfer': 'On one named graph generator construct the integral signed Koszul/bar comparison including degree4, with graph-first signs and no division by2. Field-based exterior syzygy assumptions remain distinct from this integral local-system receiver.',
 'openai312-elementary-expansion': 'Test a separately named elementary-expansion/comparison proposal against H3(Q;chi)=Z^570 and H3(K(G,1);chi)=(Z/2)^570. Killing an existing top class by an extra fourth cell is not an elementary equivalence without the required paired cells/prism.'
}

source_interpretations = [
 'Actual scalar contact Gamma regularity/trace operand; prospective original/native adapter remains missing.',
 'Actual original integral character-indexed power-composition operand; prospective full cone/simple-system and geometric adapters remain missing.',
 'Actual changed-character full graph/Koszul versus truncated-Q operand; prospective local-coefficient polygraphic/bar and original higher maps remain missing.'
]


def binding(cid, interpretation, next_probe):
    p = parents[cid]
    index = next(i for i, row in enumerate(context['rows']) if row['commitment_id'] == cid)
    return {'commitment_id': cid, 'original_parent': copy.deepcopy(p['original_parent']),
        'original_question': p['question'], 'original_completion_test': p['completion_test'],
        'receiver_interpretation': interpretation, 'next_probe': next_probe,
        'parent_closed': False, 'actual_base_context': pin(CONTEXT_PATH),
        'complete_current_parent_context': {'manifest': pin(CONTEXT_PATH), 'json_pointer': '/rows/' + str(index),
            'canonical_sha256': digest(p), 'full_record_preserved': True},
        'root_current_guard_supplements': copy.deepcopy(p.get('root_current_guard_supplements', [])),
        'all_base_guards_retained': True}


source_guard_vectors = [
 {'coefficient': 'Real/complex bounded scalar function algebra L-infinity(N,Haar), normalized scalar state. L2-all-power membership alone is insufficient for the bounded von Neumann algebra input; no arbitrary noncommuting or full matrix theorem.',
  'domain': 'One actual compact N, fixed g1 or separately fixed ell,h>0, positive H and original L=Psi(H). All operator-norm Gamma power domains for the displayed bounded f; paper equation09 Campanato spaces. Global weak-star analytic/sectorial resolvent estimates remain unproved.',
  'branch': 'Unchanged positive-real original Gamma exponent Psi(s)=0.5 integral exp(-z) log(1+3s/(4z^2)) dz. No Poisson replacement, mean-finite clock, sampler, Fox-H quotient or entropy optimizer.',
  'orientation': 'Original alpha=dc-xdy, primitive central period1, full marked metric and absolute heat units; no original angular (2pi)^-2 rescaling.',
  'grading': 'For every alpha>0 choose integer k>alpha for the paper Campanato norm. Spatial Holder exponent is a different grading; 0<u<1 threshold on one explicit bounded operand only.',
  'variance': 'Generator powers and semigroup differences act on the actual scalar function/heat receiver; no original81 expectation, intrinsic-to-ambient, cell/chain or flow-sensor intertwiner supplied.',
  'effectivity': 'Written uniform summability, positive-block lower bounds and retained Fourier shells; finite code checks are not an analytic or formal proof. Full trace beyond the packet proved0<u<=2 range is a historically pending operand unless separately reviewed.',
  'functoriality': 'Fixed geometric Ricci time and fixed channel time are distinct; no uniform-in-all-Ricci-time constants, nonautonomous composition or universal all-function smoothing theorem.',
  'native_realization': 'Actual new scalar N producer only. Native original angular/deck81, complete noncommuting analytic gates, original poly/object-law maps and normalized RDIC/Fox-H receiver adapters remain missing.'},
 {'coefficient': 'Integral rank-one local systems on all original grid3 degree0..3 cells. Target sign axes0 or3; F_m chains C_(chi^m)->C_chi. Even powers change sign source to trivial; no division of nonunits.',
  'domain': 'Literal original1215-cell receiver and finite m=1,2,4 composition check. Source DGCA theorem needs pointed objectwise simply connected finite-rational-type spaces, characteristic zero, finite good EI indexing category and tensor-injectivity; X/Q fail simply connectedness.',
  'branch': 'Positive integer subdivision maps with exact floor seam carries. All-positive strict composition is a separate written proof/review, not inferred from the bounded checked powers.',
  'orientation': 'Increasing oriented axes, integral cubical boundary signs and signed coordinate-wrap carries are retained on every original cell; no auxiliary original degree4 cell.',
  'grading': 'Original chain degrees0..3; prospective finite cone/total-complex gradings must be declared before constructing their simple-system tests.',
  'variance': 'Chain maps use pulled-back source characters; cochain arrows reverse. One sign summand is not a unital DGCA because its cup square has trivial coefficients.',
  'effectivity': 'Independent exact7290 chain identities and2430 composition identities are finite computational evidence; Smith/cone/hyper-Ext/all-power conclusions require their own actual constructions or separately reviewed proof.',
  'functoriality': 'Actual finite coefficient-indexed composite, not vertex-only/constant-cohomology certification of an entire derived diagram and not an automatic Sullivan splitting.',
  'native_realization': 'Original integral cell maps are supplied; Work2, native compiler, splitting-fibre, fold-history and geometric/DGCA adapters remain missing.'},
 {'coefficient': 'Integral rank-one character of G=F570 x Z3: graph generators1 and torus(1,1,-1). No division by2. Rational full product is acyclic; Q truncation retains top rational rank570.',
  'domain': 'Actual Q=(R570 x T3)^(3) versus full K(G,1), with full graph/Koszul ranks1,573,1713,1711,570. Source polygraphic theorem has constant integral coefficients on ordinary categories/groupoids in its stated k range; local coefficients need a separate comparison.',
  'branch': 'Retain the chosen graph basis and literal sign character; ordinary augmentation and mod2 erase the +2Bv factor and cannot certify an integral or rational extension.',
  'orientation': 'Graph-first tensor differential signs and single distinct +/-2 pivot supports; original retained attaching factor is -(a3-1)Bv.',
  'grading': 'Full degree0..4 resolution versus actual degree0..3 Q. No original Q fourth cell is manufactured; the missing degree4 image is the comparison obligation.',
  'variance': 'Actual left/right module choices, local-coefficient pullback/base change, cofibrant resolution and higher comparison triangle must be retained; no variance-free homology cast.',
  'effectivity': 'Exact support reconstruction gives d-ranks1/572/1141/570 and stated homology. Index2^81 occurs only in the base-changed free universal cycle module with Bv basis, not the full signed cellular kernel/Smith receiver.',
  'functoriality': 'Fundamental group equality does not identify truncated Q with its full classifying space or provide a natural local-system polygraphic comparison. Higher prism/comparison signs remain actual obligations.',
  'native_realization': 'No faithful Heisenberg-to-G map, all-model strict higher equivalence, original affine V realization, boundary/building/arithmeticity map or unrestricted native higher filler supplied.'}
]

new_cards = []; questions = []
questions_text = [
 'On the actual compact contact original-Gamma receiver, can bounded weak-star analytic and complete matrix gates and the full Hilbert-trace threshold be constructed without casting all-order clock regularity into spatial regularity or identifying the normalized state with operator trace?',
 'Can the actual character-indexed original power-composition diagram be promoted to a fully typed integral/rational cone and simple-coefficient-system comparison while retaining even-power coefficient changes, nonunit data and all unavailable DGCA/geometric hypotheses?',
 'Can a named local-coefficient bar/polygraphic-to-graph/Koszul comparison distinguish the full G=F570 x Z3 receiver from actual truncated Q and retain the signed original +2Bv extension obstruction in a genuine higher comparison?'
]
families = ['normalized-contact-nilmanifold-fulltensor-heat',
            'character-indexed-original-poly-power', 'enriched-Q-graph-Koszul-pinch']
titles = ['Original Gamma clock versus spatial regularity and operator trace',
          'Character-indexed original power composition and derived finite diagrams',
          'Signed full group resolution versus truncated Q and original pinch']
typed_inputs = [
 ['ActualCompactMarkedContactN', 'FixedFullMetric_g_ell_h', 'OriginalGammaPsi', 'BoundedLinfScalarOperand', 'NormalizedHaarState'],
 ['OriginalGrid3IntegralCubicalCellsDegrees0to3', 'TargetSignCharacterAxis0or3', 'PulledBackCharacters', 'LiteralPowerMaps_m1_m2_m4'],
 ['ActualQ_R570xT3_3Skeleton', 'FullIntegralGraphKoszulResolutionG', 'RankOneCharacter_1_1_minus1', 'RetainedOriginalUniversalCycleBasisBv']]
outputs = ['GuardedAnalyticMatrixAndTraceComparisonObligations',
           'TypedCoefficientIndexedConeTotalComplexAndSimpleSystemComparison',
           'NamedSignedBarKoszulComparisonAndTruncationPrism']
sections = ['1, 1a and1b: bounded norm/Campanato separator, spatial threshold and zerocentral trace divergence',
            '2: original integral finite composition diagram', '3: signed full/truncated resolution and original pinch specialization']
nonclaims = [
 ['No full Linfinity weak-star analyticity/sectorial theorem.', 'No universal spatial smoothing or arbitrary complete matrix regularity theorem.', 'No original81/RDIC/Fox-H/native-cell or intrinsic-to-ambient intertwiner.', 'The source packet leaves2<u<=3 and sufficiencyu>3 open until a distinct new root proof is independently reviewed.'],
 ['No all-positive composition inferred solely from finite checks.', 'No cone/Smith/hyper-Ext result or full splitting fibre yet.', 'No unital sign-DGCA, original simply-connected space or Sullivan/Hodge cast.', 'No native Work2/fold/benchmark discharge.'],
 ['No local-system polygraphic source theorem imported.', 'No actual Q fourth cells or full signed cellular-kernel index.', 'No faithful nonabelian target/building map, native all-model equivalence or affine V realization.', 'No unrestricted parent completion.']]

for i, lead in enumerate(surprise['leads']):
    s = lead['source']; card_id = 'source-t368-supplement-' + s['paper_id']
    passages = [dict(s['primary_pin'], actually_read_ranges=copy.deepcopy(s['selected_primary_ranges_actually_read']))]
    for extra in s.get('additional_primary_pins', []):
        ranges = [r for r in s.get('selected_additional_ranges_actually_read', []) if r['path'] == Path(extra['path']).name]
        passages.append(dict(extra, actually_read_ranges=copy.deepcopy(ranges)))
    card = {'id': card_id, 'paper_id': s['paper_id'], 'title': s['title'], 'name': s['title'],
        'authors': copy.deepcopy(s['authors']), 'input_sort': 'SourceCard',
        'collection': 'reviewed-external-source-card', 'source_ref': copy.deepcopy(s['primary_pin']),
        'source': copy.deepcopy(s['primary_pin']), 'additional_primary_pins': copy.deepcopy(s.get('additional_primary_pins', [])),
        'selected_passages': passages, 'metadata_pins': copy.deepcopy(s['metadata_pins']),
        'guards': copy.deepcopy(lead['guard']) + [lead['source_theorem_authority'], s['reading_scope']],
        'receiver_adapter_obligation': lead['successor_first_construction']['action'],
        'authority': 'source-scoped-candidate', 'source_theorem_authority': lead['source_theorem_authority'],
        'source_identity': {'arxiv': s['paper_id'].split('v')[0], 'versioned_id': s['paper_id'], 'primary': s['primary_pin']},
        'provenance': {'source_packet': surprise_pin, 'json_pointer': '/leads/' + str(i) + '/source', 'source_lead_id': lead['id']},
        'semantic_executable': False, 'executable': False, 'automatic_promotions': 0,
        'native_input_inferred': False, 'adjudicated_by': None, 'root_adjudication': None,
        'text': ' '.join([s['title'], s['paper_id'], lead['bounded_receiver_local_result']] + lead['guard'] + [lead['successor_first_construction']['action']])}
    new_cards.append(card)
    common_additional = unique_pins([surprise_pin, surprise['exact_probe'], surprise['probe_code'],
        surprise['preserved_failed_probe'], surprise['previous_bounded_packet'], pin(CHILD / 'surprise-reader-expected-probe-v1.json')])
    q = {'id': lead['id'], 'source_lead_id': lead['id'], 'title': titles[i], 'question': questions_text[i],
        'origin_kind': 'source-reopening', 'status': 'pending', 'authority_class': 'pending-research-question',
        'receiver': source_interpretations[i], 'typed_inputs': typed_inputs[i], 'output_obligation': outputs[i],
        'guards': source_guard_vectors[i], 'full_source_hypotheses_and_limits': copy.deepcopy(lead['guard']),
        'source_theorem_authority': lead['source_theorem_authority'], 'source_card_ids': [card_id],
        'completion_test': 'Root-reviewed construction or sharply bounded hostile on this exact receiver, with all required maps/guards explicit; every broader registered parent remains pending.',
        'falsifier': lead['successor_first_construction']['falsifier'],
        'remaining_operand': lead['successor_first_construction']['unclosed_parent'] + ' ' + lead['successor_first_construction']['action'],
        'family_id': families[i], 'trajectory_grouping': surprise['trajectory_grouping'],
        'bounded_evidence': [{'pin': common_proof, 'authority_class': 'independently-reconstructed',
            'bounded_conclusion': lead['bounded_receiver_local_result'], 'receiver_scope': sections[i],
            'guards': copy.deepcopy(lead['guard']), 'native_input_inferred': False, 'source_theorem_imported': False}],
        'parent_bindings': [binding(cid, source_interpretations[i], source_probes[cid]) for cid in lead['parent_ids']],
        'complete_source_lead': copy.deepcopy(lead), 'source_lead_packet_ref': {'manifest': surprise_pin, 'json_pointer': '/leads/' + str(i), 'canonical_sha256': digest(lead)},
        'all_existing_and_inherited_facet_ids': copy.deepcopy(lead['existing_facet_ids'] + lead['inherited_facet_ids']),
        'complete_successor_first_construction': copy.deepcopy(lead['successor_first_construction']),
        'scoped_local_result': {'id': lead['id'] + '-local-result', 'title': titles[i] + ' — bounded local result',
            'statement': lead['bounded_receiver_local_result'], 'receiver_scope': source_interpretations[i] + ' ' + sections[i],
            'typed_inputs': typed_inputs[i], 'output_sort': outputs[i] + 'LocalEvidence',
            'guards': source_guard_vectors[i], 'nonclaims': nonclaims[i], 'debt': lead['successor_first_construction']['unclosed_parent'],
            'family_id': families[i], 'authority_class': 'proved-receiver-local',
            'proposed_authority_only': True, 'evidence_authority_before_root_review': lead['mathematical_advisory_authority'],
            'root_adjudication': None, 'adjudicated_by': None, 'proof': common_proof, 'proof_section': sections[i],
            'additional_evidence': common_additional, 'automatic_promotions': 0, 'semantic_executable': False,
            'executor': None, 'new_native_ports': 0, 'source_theorem_imported': False, 'full_parent_closed': False},
        'automatic_promotions': 0, 'semantic_executable': False, 'executor': None, 'new_native_ports': 0,
        'source_theorem_imported': False, 'full_parent_closed': False, 'adjudicated_by': None, 'root_adjudication': None}
    if i in (1, 2): q['conservative_trajectory_dependence_group'] = 'original-poly-and-enriched-Q-character-coefficient-family'
    questions.append(q)

geometry_probes = {
 'compiler-global-retained-choice': 'On the retained divisor O_E((1+iq)/2), materialize the N->L^times->P(O+L) maps and one integral singular-chain/prism comparison. Preserve flat-twist choices and declare an original X/Q or cycle-target map missing until supplied.',
 'categorical-moment-floer-adapter': 'Use the actual compact embedded global moment graph with omega_can=dtheta wedge dxi and i_X omega=-dF. Compute a named relative-spin/background repair or a degree-two pullback with changed marking before any brane/Novikov/support/counts/response adapter.',
 'object-variety-law-adapter': 'Instantiate the marked object law/transition using the actual elliptic divisor, all-integer line multipliers and unit circle inclusion; retain full connection, flat twist and primitive fibre. Dimension alone cannot identify the law.',
 'object-jacobian-metric-gamma-rdic': 'Compare full metric restrictions at a=1 and one other frozen a, their changing divisor/fibre periods, constant ambient4/pi volume and intrinsic Gamma spectra. Reconstruct the degree16 lift pullback[4,4,64]; reject a determinant-only isometry/response cast.',
 'rdic-normalized-diffuse-gamma': 'On the actual intrinsic N heat/Gamma receiver choose one bounded base mode and a candidate ambient extension. Check the generator/domain/expectation identities explicitly; normalized Haar is not original fixed81 expectation and ambient heat is not intrinsic heat.',
 'gamma-diffuse-torus-subordination': 'Retain the original Psi and absolute N heat units under the geometric inclusion. Test a named bounded Fourier operand against an actually supplied original angular/torus map; fail the adapter if only the new scalar N producer is present.',
 'ricci-spectral-rdic-bridge': 'Freeze t and a=h(t), verify the exact boundary tensor and evaluate its previously proved intrinsic spectral gap against a named normalized receiver. The compact extension family supplies no ambient Ricci-flow or heat/clock intertwiner.',
 'ricci-normalized-spectral-trace-choice': 'Compare constant ambient Kahler volume4/pi, boundary volume2sqrt(a), changing Kahler periods and intrinsic Gamma Hilbert trace at fixed channel time. Keep normalized state, Hilbert trace, gap and volume separate.',
 'metric-attachment-response': 'Check exact restrictions/closedness across both compactification charts and one changed a or degree16 pullback; retain positive fibre area as a hostile to compact global exactness and test any claimed best-approximation/response map only on its actual domain.',
 'poly-work2-polynomial-extension': 'Transport one retained primitive central commutator/history loop through the actual N inclusion and radial strong deformation retract of L^times. Construct its native Work2 or original higher comparison before transferring polynomial extension or integral correction.',
 'group-tree-path-presentation': 'Write one named loop/commutator with the actual integer Heisenberg marking and its image in the algebraic punctured bundle; test the degree-four base/degree-four fibre lift without asserting a faithful map into F570 x Z3 or a compatible algebraic group extension.',
 '376-fold-full-tail-history': 'For one named initialized recorder/history route ask for an actual flow-to-N/path observer with all heads/control/tails and lift choices. The geometric carrier and its loops alone are not a physical376 sensor; reject endpoint-only or auxiliary-clock-only injectivity casts.',
 't356-true-recorder': 'Type one true tagged source-recorder-to-marked-contact-path producer before using its algebraic carrier/history loops. Keep all-box routing, source state, initialization and whole retained history explicit; no observer map is currently supplied.',
 'cosine-metric-gamma-native-adapter': 'Compare the new marked full contact tensor with the original angular/cosine receiver only through an actual domain-preserving map and generator intertwiner. The equal-theta1/full-generator guard and missing original81 expectation persist.',
 'poly-affine-metric-distortion': 'Name an actual original cubical/affine-to-contact chain and metric comparison before transporting intrinsic norms. Check seam, orientation and full tensor distortion; the projective algebraic carrier does not identify original X/Q or affine V.',
 'compiler-general-higher-fillers': 'Construct one integral singular prism for the actual radial deformation retract and its N/W inclusions. Then require an actual original marked coefficient/higher-cell arrow; do not manufacture original Q fourth cells or unrestricted native fillers.'
}
geometry_guards = {
 'coefficient': 'Complex algebraic elliptic base/degree+1 line and real smooth contact/Kahler forms; integral marked central period and singular chains retained. Ordinary base/fibre/divisor cycles only, not higher-codimension Hodge targets or arithmetic descent overQ.',
 'domain': 'ell>0, q=ell^-2, E_q=C/(Z+iqZ), L=O_E((1+iq)/2), W=L^times and compact S=P(O+L). Compact profile F_a=2/(pi a)tanh(s), a>=1, restricts exactly to fixed finite-time contact Ricci tensors; ambient Kähler Ricci flow is not proved.',
 'branch': 'Zero flat-character choice and literal primitive fibre. Earlier open tanh(4s/pi) profile is retained as a different incomplete variant; compact all-a profile is not retrospectively substituted for it. ell1/ell2 changed-marking degree16 lift is separate.',
 'orientation': 'alpha=dc-xdy, c1(L)=[iF/(2pi)]=+[dx wedge dy] while d alpha=-dx wedge dy. Moment convention i_X omega=-dF, omega_can=dtheta wedge dxi=-d(xi dtheta), graph signs and negative carrier factor retained.',
 'grading': 'N real3, W and S complex2/real4, actual compact moment graph real5 in real10. Degree1 divisor/normal line and primitive central loop are not a standing higher Hodge tensor/cycle or original81 coefficient object.',
 'variance': 'Actual N inclusion, smooth radial retraction, W->S inclusion and degree16 isogeny/fourth-fibre lift retained. Retraction is not algebraic; isogeny pullback[4,4,64] is not g1 or a scalar multiple. No original X/Q/81/native or intrinsic-to-ambient heat arrow supplied.',
 'effectivity': 'Preferred v4 explicitly constructs O_E(p) and uses Milne elliptic-function field/Weierstrass Props2.7,3.6,3.7 from the primary-author second-edition PDF; essential GAGA is removed. General Serre GAGA remains an alternate historical route. Full-PDF byte captures failed, so reading/proof hashes are not PDF hashes; noQ model/effective arithmetic equations.',
 'functoriality': 'Actual global compact action graph is Lagrangian and nonspin. Carrier is also nonspin; ordinary closed-spin Floer source hypothesis fails. Background/relative spin, branes/Novikov/support/counts and response functor remain missing; compact fibre area forbids a global primitive.',
 'native_realization': 'One actual new geometric carrier family, with Work2 loops retained and exact intrinsic boundary metrics. No original native marked chain adapter, flow/recorder physical sensor, full initialized376 history observer, Floer/response/Hodge target or ambient heat/Gamma intertwiner.'
}
geometry_inputs = ['MarkedPrimitiveContactN_ell', 'RetainedEllipticLineDivisor_p_ell',
    'FullChernConnectionAndZeroFlatTwist', 'CompactProjectiveRuledSurfaceS_ell',
    'CompactKahlerProfile_a_ge_1', 'FrozenIntrinsicRicciTime_t', 'PeriodOneHamiltonianCircleAction']
existing_geometry_cards = ['source-t368-hamiltonian-moment-action-correspondence',
                           'source-t368-stacks-0b5z', 'source-t368-stacks-02ts']
assert set(existing_geometry_cards) <= {c['id'] for c in old_cards['cards']}
geometry_q = {'id': 'actual-contact-algebraic-compact-moment-carrier', 'title': 'Marked contact receiver on a compact algebraic Hamiltonian carrier',
    'question': 'Can the actual primitive contact algebraic carrier and its compact all-time boundary-metric/global-moment construction supply marked compiler, categorical, full-metric/Gamma/RDIC and Work2/history adapters while retaining every missing original native, spin, heat, Hodge and physical-sensor operand?',
    'origin_kind': 'receiver-local-reopening', 'status': 'pending', 'authority_class': 'pending-research-question',
    'receiver': contact['primary_construction'] + '; compact all-a profile and actual global moment graph; original native clients separate.',
    'typed_inputs': geometry_inputs, 'output_obligation': 'ActualMarkedAlgebraicHamiltonianCarrierWithGuardedNativeChainHeatFloerHistoryAdapterQuestions',
    'guards': geometry_guards, 'source_card_ids': existing_geometry_cards,
    'existing_card_binding_limits': 'Moment card supports the source action-correspondence question and its closed-spin guard; Stacks cards support ordinary Chow/localization questions only. None is relabelled as Milne/GAGA or as proof of this particular line bundle.',
    'named_unregistered_foundational_dependencies': {'primary_reading_receipt': pin(CHILD / 'contact-variety-primary-readings-v1.json'),
        'full_byte_capture_attempt': pin(CHILD / 'contact-variety-primary-bytes-v1/receipt.json'),
        'actual_imports': 'Preferred independent v4: Milne ChapterIII Props2.7/3.6/3.7 and explicit theta divisor O_E(p); root verifies2021 primary-author edition. Serre GAGA Theorem2/Prop18 is retained as alternate only. Full primary PDF byte pins remain missing and reading/proof hashes are not PDF hashes.',
        'preferred_independent_route': contact_followup_pin},
    'completion_test': 'Root-reviewed actual named adapter, or receiver-local bounded obstruction, for each attempted cross-line direction with exact coefficients/marking/domains; one carrier or loop does not close any broader parent.',
    'falsifier': 'Wrong Chern/moment sign, failure of a compact chart or exact metric restriction, primitive-fibre lift of the degree4 base isogeny, claimed spin/global exactness, claimed equality with the old degree-3 Fermat bundle, or an original heat/history map without its actual producer rejects that cast.',
    'remaining_operand': '; '.join(contact['residuals']), 'family_id': 'normalized-contact-nilmanifold-fulltensor-heat',
    'bounded_evidence': [{'pin': contact_combined, 'authority_class': 'independently-reconstructed',
        'bounded_conclusion': contact['new_actual_producer'] + ' Actual global compact moment graph is embedded Lagrangian and nonspin; historical degree-3 Fermat carrier remains distinct.',
        'receiver_scope': 'Exactly the N_ell/W_ell/S_ell and all-a>=1 family; ell1/ell2 lift is a changed marking.',
        'guards': list(geometry_guards.values()) + copy.deepcopy(contact['residuals']), 'native_input_inferred': False, 'source_theorem_imported': False}],
    'parent_bindings': [binding(cid, 'Actual marked contact algebraic/compact Hamiltonian producer; ' + parents[cid]['question'], probe) for cid, probe in geometry_probes.items()],
    'complete_contact_advisory': copy.deepcopy(contact), 'preferred_contact_followup': copy.deepcopy(contact_followup),
    'historical_inputs': copy.deepcopy(contact['historical_inputs']),
    'historical_qualification': contact['historical_qualification'],
    'scoped_local_result': {'id': 'actual-contact-algebraic-compact-moment-carrier-local-result',
        'title': 'Primitive contact algebraic line carrier, exact compact boundary family and global moment graph',
        'statement': 'The actual marked primitive N_ell is the unit circle in the degree+1 line O_E((1+iq)/2), with all integer holomorphic factors, Chern signs and radial strong deformation retract retained. The compact projective S_ell has the all-a>=1 global Hamiltonian Kahler profile restricting exactly to g_ell(t), constant ambient volume4/pi with changing divisor/fibre periods, and an actual global embedded nonspin moment Lagrangian graph. The ell1/ell2 degree4 base/fourth-fibre map is an actual degree16 algebraic lift with pullback[4,4,64], not an isometry or primitive-fibre identification. The old Fermat degree-3 ruled surface and its specified CM base remain distinct historical inputs.',
        'receiver_scope': 'Actual specified primitive contact N, elliptic line/punctured algebraic surface and compact ruled carrier overC, with frozen ell and a>=1; not original X/Q or a standing benchmark target.',
        'typed_inputs': geometry_inputs, 'output_sort': 'ScopedMarkedAlgebraicHamiltonianContactCarrierAndNonspinMomentGraph',
        'guards': geometry_guards, 'nonclaims': copy.deepcopy(contact['residuals']) + [contact['historical_qualification'], contact['sources_pin_qualification']],
        'debt': '; '.join(contact['residuals']), 'family_id': 'normalized-contact-nilmanifold-fulltensor-heat',
        'authority_class': 'proved-receiver-local', 'proposed_authority_only': True,
        'evidence_authority_before_root_review': 'Receiver-local written construction and exact finite formula receipts; named imported foundations and their byte-pin limits retained; no Lean/global/source theorem proof inferred.',
        'root_adjudication': None, 'adjudicated_by': None, 'proof': contact_combined,
        'additional_evidence': unique_pins([contact_pin, contact_followup_pin] + contact['evidence_pins'] +
            contact_followup['evidence_pins'] + [pin(CHILD / 'contact-variety-primary-bytes-v1/receipt.json')]),
        'automatic_promotions': 0, 'semantic_executable': False, 'executor': None, 'new_native_ports': 0,
        'source_theorem_imported': False, 'full_parent_closed': False},
    'automatic_promotions': 0, 'semantic_executable': False, 'executor': None, 'new_native_ports': 0,
    'source_theorem_imported': False, 'full_parent_closed': False, 'adjudicated_by': None, 'root_adjudication': None}
questions.append(geometry_q)

# This later full-spectrum statement is included only after the fresh review
# physically passed. The earlier packet and its bounded trace debt remain exact
# historical records, and neither this helper nor that review admits the draft.
trace_review_path = CHILD / 'contact-variety-Gamma-trace-review-receipt-v1.json'
trace_review = read(trace_review_path)
assert trace_review['status'] == 'PASS receiver-local written reconstruction'
assert trace_review['errors_found'] == [] and trace_review['root_adjudication'] is False
trace_proof = pin(CHILD / 'root-contact-full-Gamma-trace-proof-v1.md')
assert trace_proof in trace_review['evidence_pins']
gamma_q = questions[0]; gamma_local = gamma_q['scoped_local_result']
gamma_local['historical_bounded_statement'] = gamma_local['statement']
gamma_local['statement'] += ' A later independently reviewed root full Hermite/multiplicity reconstruction on every fixed ell,h>0 proves the full original-Gamma Hilbert trace is finite if and only if channel time u>3; all0<u<=3 diverge, including u=3. This extends rather than rewrites the earlier zerocentral0<u<=2 receipt.'
gamma_local['additional_evidence'] = unique_pins(gamma_local['additional_evidence'] + [pin(trace_review_path)] + trace_review['evidence_pins'])
gamma_local['nonclaims'][-1] = 'Earlier packet2<u<=3/u>3 debt is preserved historically; later receiver-local full-spectrum proof closes only that new local trace threshold. No time-uniform degenerating-metric bound, entropy/native/ambient map or broader parent completion follows.'
gamma_q['current_receiver_extension_after_fresh_review'] = {
    'statement': 'At every fixed ell,h>0 the full L2(N,Haar) original-Gamma channel is trace class exactly foru>3; all0<u<=3 diverge.',
    'proof': trace_proof, 'fresh_review': pin(trace_review_path),
    'historical_packet_unchanged': surprise_pin, 'root_publication_adjudication': None}
gamma_q['guards']['effectivity'] = 'Written uniform summability and positive-block estimates plus a later fresh-reviewed full central Hermite spectrum and exact multiplicities prove the complete iff u>3 Hilbert-trace threshold for fixed ell,h. The earlier source packet proved only0<u<=2 and remains unchanged. No formal proof or complete analytic source theorem inferred.'
gamma_local['guards'] = copy.deepcopy(gamma_q['guards'])
gamma_q['bounded_evidence'].append({'pin': trace_proof, 'authority_class': 'independently-reconstructed',
    'bounded_conclusion': gamma_q['current_receiver_extension_after_fresh_review']['statement'],
    'receiver_scope': 'Actual full N spectrum and unchanged Psi, ell,h>0 fixed, u>0; not normalized algebra state, ambient heat or original81 receiver.',
    'guards': ['Fixed geometry only; u is channel time, not Ricci time.', 'No uniform constants in degenerating metric, native/81/ambient/entropy adapters or broader closure.'],
    'native_input_inferred': False, 'source_theorem_imported': False})

descriptor = {'schema': 'Theory368SourceReopeningDescriptor-v2', 'draft_version': 3,
    'inactive_template': True, 'populated_nonauthoritative_draft': True,
    'adjudicated_by': None, 'root_adjudication': None, 'automatic_promotions': 0,
    'source_packet': surprise_pin, 'additional_receiver_packet': contact_pin,
    'preferred_contact_followup': contact_followup_pin,
    'complete_base_context': pin(CONTEXT_PATH), 'inherited35_source_card_inventory': pin(CARDS_PATH),
    'questions': questions, 'source_cards': new_cards,
    'late_root_result_review_gates': [
        {'reviewed_proof': trace_proof, 'completed_fresh_review': pin(trace_review_path),
         'status': 'fresh receiver-local review PASS, draft inclusion only; root publication adjudication remains null',
         'chronology': 'Earlier packet0<u<=2 proof and pending stronger ranges retained exactly; new full-spectrum local result has later origin.'},
        {'unadopted_proof_path': str(CHILD / 'root-signed-power-all-positive-proof-v1.md'),
         'gate': 'Await completed fresh independent review before adding its proof pin or changing the finite power-composition capsule to an all-positive theorem. Preserve finite7290/2430 receipts.'}],
    'authority_boundary': 'Questions pending; local capsules propose receiver-local written authority only. Root review/admission is null. This draft is not accepted by the publication gate and creates no45th frozen base scientific component.',
    'trajectory_boundary': 'Contact/Ricci/Gamma geometric derivatives retain one normalized-contact family. Signed-power and sign-Koszul evidence share a conservative coefficient dependency group and are not independent confirmations.',
    'counts': {'questions': 4, 'new_primary_source_cards': 3, 'inherited_source_cards': 35,
        'union_source_cards': 38, 'local_capsules': 4,
        'source_lead_parent_incidences': sum(len(l['parent_ids']) for l in surprise['leads']),
        'geometry_parent_bindings': len(geometry_q['parent_bindings']),
        'total_parent_bindings': sum(len(q['parent_bindings']) for q in questions),
        'base_scientific_components_unchanged': 44, 'new_native_ports': 0}}
assert descriptor['counts']['source_lead_parent_incidences'] == 16
assert descriptor['counts']['geometry_parent_bindings'] == 16
assert all(q['status'] == 'pending' and q['root_adjudication'] is None and not q['full_parent_closed'] for q in questions)
union = {'schema': 'Theory368SupplementSourceCardUnionDraft-v3', 'adjudicated_by': None,
    'root_adjudication': None, 'automatic_promotions': 0, 'inactive': True,
    'parent_inventory': pin(CARDS_PATH), 'old_prefix_count': 35, 'new_cards': 3,
    'card_count': 38, 'cards': copy.deepcopy(old_cards['cards']) + new_cards}
assert union['cards'][:35] == old_cards['cards']
union_pin = freeze_json('publication-supplement-sourcecards-draft-v3.json', union)
descriptor['complete_sourcecard_union_draft'] = union_pin
descriptor_pin = freeze_json('publication-supplement-descriptor-draft-v3.json', descriptor)

validated = {}
def validate_pins(x):
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and isinstance(x.get('sha256'), str) and len(x['sha256']) == 64:
            key = (x['path'], x['sha256'])
            if key not in validated:
                actual = pin(x['path']); assert actual['sha256'] == x['sha256'], x['path']
                if 'bytes' in x: assert actual['bytes'] == x['bytes'], x['path']
                validated[key] = actual
        for v in x.values(): validate_pins(v)
    elif isinstance(x, list):
        for v in x: validate_pins(v)
validate_pins(descriptor)
for i, lead in enumerate(surprise['leads']):
    assert [b['commitment_id'] for b in questions[i]['parent_bindings']] == lead['parent_ids']
for q in questions:
    assert len(q['guards']) == 9 and q['scoped_local_result']['proof']['path']
    for b in q['parent_bindings']:
        p = parents[b['commitment_id']]
        assert b['original_parent'] == p['original_parent'] and b['original_question'] == p['question'] and b['original_completion_test'] == p['completion_test']
validation = {'schema': 'Theory368PopulatedSupplementDraftValidation-v3',
    'status': 'PASS-nonauthoritative-data-and-provenance-only', 'descriptor': descriptor_pin,
    'sourcecard_union': union_pin, 'proof_collection': contact_combined,
    'counts': descriptor['counts'], 'evidence_pins_checked': len(validated),
    'all_three_source_lead_parent_lists_exact': True, 'old35_card_prefix_verbatim': True,
    'all32_parent_question_completion_and_actual_reference_bindings_exact': True,
    'questions_pending': 4, 'root_adjudications': 0, 'actual_mathematical_admissions': 0,
    'global_writes': 0, 'Source_owner_instances': 0, 'native_constructor_calls': 0,
    'actual_atlas_materializations': 0, 'automatic_promotions': 0,
    'late_root_full_trace_included_after_fresh_review_only': True,
    'late_root_allpower_claim_not_yet_included_pending_fresh_review': True,
    'publication_gate_intentionally_rejects_inactive_draft': True,
    'all_new_artifacts_under100MB': all((ROOT / p['path']).stat().st_size < 100_000_000 for p in [descriptor_pin, union_pin, contact_combined])}
vp = freeze_json('publication-supplement-populated-validation-v3.json', validation)
print(canonical({'descriptor': descriptor_pin, 'sourcecard_union': union_pin,
    'proof_collection': contact_combined, 'validation': vp, 'counts': descriptor['counts'],
    'evidence_pins_checked': len(validated), 'root_adjudications': 0}))
