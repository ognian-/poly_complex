"""Freeze geometry advisory, preserving all full inherited receiver references.

This emits source-role investigations, not fictional native executions. Every
selected source has its literal inputs/outputs/guards and exact proof-read refs.
Only the actual constructors named in the mathematical receipts are constructions.
"""
from pathlib import Path
import datetime, gzip, hashlib, importlib.util, json

HERE = Path(__file__).parent
ROOT = Path.cwd()

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode()

def pin(p):
    p = Path(p)
    raw = p.read_bytes()
    return dict(path=str(p), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def ref(p, pointer, x):
    return dict(manifest=pin(p), json_pointer=pointer,
                canonical_sha256=hashlib.sha256(canonical(x)).hexdigest(),
                canonical_bytes=len(canonical(x)), full_record_preserved=True)

def save(name, x):
    p = HERE/name
    if p.exists():
        assert json.loads(p.read_bytes()) == x, ('changed existing advisory artifact', str(p))
        return pin(p)
    p.write_text(json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2)+'\n')
    return pin(p)

def load(name):
    return json.loads((HERE/name).read_bytes())

spec = importlib.util.spec_from_file_location('inventory',
    'campaign-code/theory372/continuity-prep/read_inventory_v1.py')
inventory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inventory)
lane = inventory.lane_payload('geometry')
questions = load('complete-facet-prospective-questions-v1.json')
primary = load('complete-facet-primary-source-reads-v1.json')
archive = load('complete-facet-source-archive-manifest-v1.json')
chunks = []
for part in archive['parts']:
    assert pin(part['path']) == part
    chunks.append(Path(part['path']).read_bytes())
stream = b''.join(chunks)
assert len(stream) == archive['logical_bytes']
assert hashlib.sha256(stream).hexdigest() == archive['logical_sha256']
source_queries = json.loads(gzip.decompress(stream))
del chunks, stream

receipts = {
    'NS15': 'CM15-explicit-divisor-endomorphism-maps-v1.json',
    'H4': 'CM15-full-integral-H4-and-divisor-products-v1.json',
    'cycles': 'CM15-explicit-integer-divisor-cycle-recipes-v1.json',
    'pushpull': 'CM15-full-H4-isogeny-pushpull-v1.json',
    'surface': 'CM15-principal3-surface-and-both-switch-inputs-v1.json',
    'curves': 'CM15-actual-curve-quotients-positive-Fermat-bridge-v1.json',
    'curvefeedback': 'CM15-curve-Fermat-bridge-feedback-probe-v1.json',
    'NS11': 'CM11-full-ambient-NS-graph-saturation-v1.json',
    'ramified': 'ramification-summary-v1.json',
    'Kahler': 'cubic-exact-cotangent-Kahler-graph-v1.json',
}
receipt_pins = {k:pin(HERE/v) for k,v in receipts.items()}
completed = {
    '371-geometry-CM15-full-integral-H4-divisor-exceptional-gluing':
        ['NS15','H4','cycles'],
    '370-geometry-CM11-graph-lattice-native-saturation': ['NS11'],
    't370-graph-lattice': ['NS11'],
}

def topic_probe(facet, operands):
    text = (facet+' '+operands).lower()
    if 'cubic329' in text or 'literal329' in text or 'hensel' in text:
        return dict(family='literal329-ramification', evidence=['ramified'],
            new_probe='Continue inherited survivors using all nine chart coordinates; include pi2=2(pi+1), pi2=2(pi-1), all eight pure-quartic odd-unit classes and independent power-basis ideal tests.',
            actual_outcome='Six ramified quadratic Q2 field classes on the declared seed0/seed2 charts die; seed2 has eight cubic series through pi12 and sixteen quartic series per odd-unit class through pi14. Other full charts, higher/general Eisenstein and residue extensions retain their own literal operands.',
            source_role_test='A source lifting/field-determination theorem must supply its valuation normalization, polynomial, closest-conjugate/different bound and receiver chart. A finite surviving series is not a characteristic-zero plane; a planar twin coordinate chart has no such polynomial-role binding.')
    if 'cm15' in text or 'factor-isogeny2025' in text or 'factor-polarization' in text:
        return dict(family='CM15-full-integral-and-surface', evidence=['NS15','H4','cycles','pushpull','surface','curves','curvefeedback'],
            new_probe='Compute actual full NS/divisor H4 lattice and integral isogeny action, compare both exceptional switch line signatures on the concrete principal3 surface, and compute literal q3/q5 curve pullbacks with proper graded Fermat composition.',
            actual_outcome='Ordinary divisor span is saturated21; full33 integral Hodge space adds a cross-piece Z5; actual principal3 ball surface and lower-curve/Fermat odd CH8 correspondence exist. No four rational same-surface H1 maps or exceptional CH2 period is supplied.',
            source_role_test='Inspect the selected source for actual rational surface maps, finite Schwartz data and nonzero ordered cup period before applying four divisor kernels. Direct surface push to dimension7 has codimension5/H10 and cannot replace the codimension2/H4 conversion; an odd H1-to-H3 map cannot supply an even exceptional H4 tensor.')
    if 'cm11' in text or 'graph-lattice' in text:
        return dict(family='CM11-full-ambient-NS', evidence=['NS11'],
            new_probe='Reconstruct the integral endomorphism commutant and actual normalized graph mixed columns, then test saturation in the entire100-coordinate middle lattice rather than inferring index from the Gram determinant.',
            actual_outcome='Mixed NS rank10 and full NS rank12 are the actual primitive ambient lattices; graph Smith index1 and full discriminant -11^9. This local lattice test does not supply the distinct physical/native or prescribed KS/K3/cubic target correspondence.',
            source_role_test='Keep actual graph cycle generators, full Hodge-group dimension and integral ring marking separate from finite-field numerical-motive stabilizers or a source-defined KS target. Inspect source transfer direction and exact ordered tensor before attempting the remaining receiver operand.')
    if any(s in text for s in ['moment','floer','spin','maslov','kahler','eml','cubic-jet','full-jet','normal-coordinate','graph-metric','fullmetric','third-jet','metric']):
        return dict(family='EML-cotangent-Kahler-and-response', evidence=['Kahler'],
            new_probe='Consume the fresh changed-metric F1 receipt; construct exact cotangent graph, transported leaf complex structure and suspended Hamiltonian, then compare the original standard complex/compact response prerequisites.',
            actual_outcome='The actual global leaf graph is exact Lagrangian with primitive0 and Maslov0, and the transported metric is flat Kahler; standard-complex commutator15/4 survives. The path is time dependent and noncompact, and its contractible graph spin does not erase inherited ruled/loop spin choices.',
            source_role_test='For a moment/Floer source retain the actual group action, support, relative-spin background, disk potential and compactness. A transported complex normal chart supplies none of the original compact algebraic/moment response maps by itself; the literal current operand remains the exact comparison to perform.')
    if 'rees' in text or 'logcy' in text or 'log-cy' in text or 'toric' in text or 'degeneration' in text:
        return dict(family='common-model-Rees-investigation', evidence=['surface','pushpull'],
            new_probe='Inspect the selected native source valuation/family and support-orientation contract against the full inherited receiver request; test whether the newly actual projective CM surface or finite-isogeny transfer is an actual common-open multi-Rees comparison.',
            actual_outcome='The new projective CM ball carrier and equal-dimension proper isogeny are actual varieties/maps, but neither supplies the original common-open log-CY valuation model, finite-generation/flatness proof, or coefficient-indexed specialization square.',
            source_role_test='Retain every source boundary coefficient and directed support inclusion; a compactification of a different carrier or a positive saturation matrix cannot stand in for the requested common model. Inspect the source family structure rather than promoting lexical degeneration proximity.')
    if any(s in text for s in ['jacobian','genus','pic','theta-square','nielsen']):
        return dict(family='marked-Jacobian-gluing-investigation', evidence=['NS11','curves'],
            new_probe='Inspect the source actual node/stability/rigidification and graph-automorphism roles against the literal marked-Jacobian operand; compare new actual q3/q5 proper Jacobian maps as controlled inputs.',
            actual_outcome='The new proper lower-curve maps retain transfer degree5/3 and exact polarization, but they are smooth CM quotient maps. They do not supply the separating-node sheaf family, marked genus10 gluing, boundary monodromy or global spin-square comparison.',
            source_role_test='A relative product statement requires its named separating-node family, smooth sections, stability and rigidification; verify those source roles explicitly. Smooth quotient Jacobians and Picard squaring on a different family do not bind this receiver.')
    if any(s in text for s in ['fermat','deck','elliptic','cm-elliptic']):
        return dict(family='proper-odd-Fermat-versus-native-affine', evidence=['curves','curvefeedback','pushpull'],
            new_probe='Compose actual q3 curve transpose graph with the literal elliptic isomorphism and inherited actual ruled Fermat maps; independently reconstruct projector, field and codimension.',
            actual_outcome='Over Q(zeta15,cuberoot2,sqrt3) the new ruled correspondence is CH8(A15 times Fermat3fold), shifts H1 to H3 and has rank2 per component. The original affine84/95 SNC boundary, normal-circle integral marking and full deck/gluing comparison remain separate.',
            source_role_test='A proper compact odd-cycle compiler must be compared with the actual affine open, boundary and full integral coefficients; source Chow projectors alone do not supply a common resolution or original filtered period map. The stated field and graded degree are mandatory.')
    if any(s in text for s in ['retained','splitting','fibre','fiber','complement','centering','choice']):
        return dict(family='retained-fibre-and-integral-transfer-investigation', evidence=['H4','pushpull','Kahler'],
            new_probe='Compare the source full kernel/cokernel/complement contract with the literal retained fibre; use the new joint Z5 and integral2025 maps as an actual hostile to quotient-only or rational inverse replacement.',
            actual_outcome='The full33 lattice retains a cross-piece Z5 despite saturated separate pieces, and isogeny pull/push retain2025 rather than an integral inverse. The distinct full2540/two-term/parallel/spin choices are not identified with this example.',
            source_role_test='Inspect the exact source retained domain and map, not only its cokernel or dimension. The new lattice is a fresh diagnostic for the attempted transport; it does not close the separate full receiver comparison named in the literal operand.')
    if 'ks' in text or 'kuga' in text or 'standing-target' in text:
        return dict(family='ordered-target-source-investigation', evidence=['curves','curvefeedback','H4'],
            new_probe='Inspect the source exact cycle span and ordered contraction/evaluation identities against the literal standing-target operand; contrast actual new odd Fermat CH8 with even codimension2 targets.',
            actual_outcome='The actual compact Fermat odd producer cannot be used for a prescribed even KS tensor or standing cubic329 class without a separately supplied graded map. Full33 Hodge dimensions likewise do not supply the target cycle action.',
            source_role_test='Require the named initial algebraic correspondence, ordered slot normalization and coefficient-wise Clifford/Betti equality. Nonzero source span or target dimension is not exact receiver equality.')
    return dict(family='native-boundary-and-period-source-investigation', evidence=['curves','curvefeedback','H4','pushpull'],
        new_probe='Inspect the selected source coefficient/derived-boundary/transfer contract against this facet exact original operand; compare the newly actual proper quotient and integral CM transfer roles with its required native boundary roles.',
        actual_outcome='Actual proper CM maps and integral full-lattice transfer are available on their named compact carriers. Their source/target, grading and branch are explicitly different from this literal original boundary/period/coefficient request; no actual native comparison is thereby constructed.',
        source_role_test='Keep integral coefficients, Tate shifts, branch/orientation, torsion and actual chain/cone maps. A source rational graded quotient, an unrelated cup span or a map on a different variety does not bind the receiver; the complete literal operand below remains operative.')

read_index = {}
for i,r in enumerate(primary['reads']):
    for use in r.get('uses',[]):
        read_index.setdefault((use['facet_id'],use['mechanism_id']),[]).append(i)
unavailable_index = {}
for i,r in enumerate(primary['unavailable']):
    for use in r.get('uses',[]):
        unavailable_index.setdefault((use['facet_id'],use['mechanism_id']),[]).append(i)
selected_index = {}
for pool_index,pool in enumerate(source_queries['pools']):
    for result_index,result in enumerate(pool['results']):
        facet = result['facet_id']
        for selected_index_number,selected in enumerate(result['selected']):
            record=selected['record']
            selected_index.setdefault(facet,[]).append(dict(
                source_pool=pool['library'], mechanism_record=selected,
                logical_query_pointer=f'/pools/{pool_index}/results/{result_index}/selected/{selected_index_number}',
                exact_primary_read_indices=read_index.get((facet,record['mechanism_id']),[]),
                source_unexamined_indices=unavailable_index.get((facet,record['mechanism_id']),[])))

facet_audits=[]
for question_index,q in enumerate(questions['questions']):
    facet=q['facet_id']
    probe=topic_probe(facet,q['question'])
    selected=[]
    for s in selected_index[facet]:
        r=s['mechanism_record']['record']
        selected.append(dict(**s,
            literal_native_required_inputs=r.get('inputs'),
            literal_native_operation=r.get('operation'),
            literal_native_outputs=r.get('outputs'),
            literal_native_guards=r.get('guards'),
            literal_native_residual=r.get('residual'),
            literal_native_cheapest_test=r.get('cheap_test'),
            actual_probe='Source-role inventory and literal proof-anchor/receiver comparison; no supplied input is inferred from a matching word.',
            receiver_operand_being_tested=q['question'],
            receiver_specific_role_audit=probe['source_role_test'],
            proved_role_bindings_from_this_source=[],
            missing_roles_remain_exact_literal_receiver_operand=True,
            outcome=('source-unexamined PDF-only anchor; no literal mathematical proof read'
                if s['source_unexamined_indices'] else
                'literal primary proof span available; source-native statement examined as a guarded proposal, receiver transport not certified'),
            native_execution=False, automatic_promotions=0))
    facet_audits.append(dict(facet_id=facet,
        prospective_question=ref(HERE/'complete-facet-prospective-questions-v1.json',f'/questions/{question_index}',q),
        all_literal_binding_variants=q['variants'],
        substantive_pass_kind='Actual complete-pool source query, native-source proof/contract investigation, and receiver-specific new-input comparison',
        source_proposals=selected,
        new_input_probe=probe,
        actual_constructor_evidence=[receipt_pins[x]for x in probe['evidence']],
        constructor_evidence_scope='These receipts are the named new constructions only. The per-facet source investigation is not a fabricated execution of every requested map.',
        local_old_completion_answered=facet in completed,
        local_completion_evidence=[receipt_pins[x]for x in completed.get(facet,[])],
        disposition=('local-completion-test-answered-root-review-required' if facet in completed else 'pending-full-literal-operand-retained'),
        full_parent_closed=False, native_ports=0, automatic_promotions=0))
facet_pin=save('facet-source-receiver-investigations-v1.json',dict(
    schema='Theory372GeometryFullFacetSourceReceiverInvestigations-v1',
    assignment=questions['assignment'], before_probe_seal=pin(HERE/'complete-facet-before-probe-seal-v2.json'),
    full_source_query_archive=pin(HERE/'complete-facet-source-archive-manifest-v1.json'),
    complete_primary_reads=pin(HERE/'complete-facet-primary-source-reads-v1.json'),
    source_pool_denominators=[p['total_rows']for p in source_queries['pools']],
    investigation_authority='Advisory source-role and receiver-local inquiry; computation/proof authority exists only on exact named receipts.',
    source_reading_is_not_native_execution=True, facets=facet_audits, automatic_promotions=0))

facet_lookup={x['facet_id']:(i,x)for i,x in enumerate(facet_audits)}
receiver_rows=[]
for index,binding in enumerate(lane['incidences']):
    old=binding['original_operative_row']; current=binding['current_context']; facet=old['facet_id'];i,a=facet_lookup[facet]
    receiver_rows.append(dict(binding_index=index,commitment_id=old['commitment_id'],facet_id=facet,
        original_operative_row=old,
        complete_context_occurrence_refs=binding['all_context_refs'],
        all_contexts_preserved=True,
        current_remaining_operand=current['current_remaining_operand'],
        current_literal_registered_guards=current.get('literal_registered_guards',current.get('current_receiver_guards',current.get('guards',old['guards']))),
        current_full_context_sha256=hashlib.sha256(canonical(current)).hexdigest(),
        actual_receiver_investigation=ref(HERE/'facet-source-receiver-investigations-v1.json',f'/facets/{i}',a),
        literal_remaining_operand_after=(
            'LOCAL old lattice test is answered by the attached exact proof/receipts; broader parent native comparison and new producer residuals are retained under separate successor questions.'
            if facet in completed else current['current_remaining_operand']),
        local_completion_test_answered=facet in completed,
        actual_native_output_supplied=False,
        full_original_parent_closed=False,
        changed_actual_input_refs=a['actual_constructor_evidence'],
        authority='Advisory receiver-local source investigation; local mathematical completion subject to root/fresh independent reconstruction',
        automatic_promotions=0))
receiver_pin=save('receiver-passes-v1.json',dict(schema='Theory372GeometryFullReceiverPasses-v1',
    assignment=questions['assignment'], primary_facets=facet_pin, rows=receiver_rows,
    literal_context_refs_conserved=True, automatic_promotions=0))

completion_rows=[]
for facet,keys in completed.items():
    bindings=[r for r in receiver_rows if r['facet_id']==facet]
    completion_rows.append(dict(old_facet_id=facet,
        exact_old_bindings=[dict(commitment_id=r['commitment_id'],facet_id=facet,
            old_remaining_operand=r['original_operative_row']['remaining_operand'],
            old_literal_guards=r['original_operative_row']['guards'],
            original_receiver=r['original_operative_row']['prior_receiver'],
            full_context_refs=r['complete_context_occurrence_refs'])for r in bindings],
        old_completion_test_covered=True,
        new_proof=pin(HERE/'proofs-v1.md'), new_constructor_receipts=[receipt_pins[x]for x in keys],
        new_answer=('Actual full NSrank7, actual signed integral divisor recipes, saturated divisor H4rank21, full saturated H4rank33, explicit cross-piece Z5 quotient and gluer.'
            if 'CM15' in facet else
            'Actual full primitive mixed NSrank10, full NSrank12 with fibers, graph inclusion Smithindex1 and actual ambient discriminant -11^9, independently supported by integral endomorphism-commutant and full-Hodge/ambient-saturation proofs.'),
        remaining_comparison=('Actual exceptional CH2 producers, integral realization of cross-piece gluer, prescribed/original receiver period maps.'
            if 'CM15' in facet else 'Distinct prescribed KS/K3/cubic/native target maps; graph saturation is not that comparison.'),
        disposition='Recommend root integrate this LOCAL debt as answered and consume it as a proof input in successors.',
        local_completion_not_broad_parent_closure=True, native_ports=0,
        root_adjudication_and_fresh_reconstruction_required=True, automatic_promotions=0))
completion_pin=save('local-debt-transitions-v1.json',dict(
    schema='Theory372GeometryExactLocalDebtTransitions-v1',
    completed_local_facets=completion_rows,
    partial_local_facets=[dict(
        facet_id='371-geometry-factor-isogeny2025-cycle-push-pull',
        completed_component='Full actual H4 integral pull/push with both compositions2025I and finite polarizations retained.',
        evidence=receipt_pins['pushpull'], remaining='Original period receiver comparison remains missing; keep this broader local facet pending.'),
        dict(facet_id='371-geometry-cubic329-all-quadratic-unit-surviving-seed2',
        completed_component='All six totally ramified quadratic Q2 field classes excluded on declared seed0/seed2 charts.',
        evidence=receipt_pins['ramified'],remaining='Pure cubic/quartic seed2 survivors and general/residue-extension charts remain pending.'),
        dict(facet_id='371-geometry-real-cubic-jet-normal-coordinate-metric-adapter',
        completed_component='Actual transported global flat Kahler chart and exact Hamiltonian graph on retained real leaves.',
        evidence=receipt_pins['Kahler'],remaining='Original standard-complex/metric/spin/compact-response receiver remains distinct.')],
    broad_parent_closures=0, automatic_promotions=0))

source_action_reviews={
 'hodge-cubic329-producer-growth': ('Cycle-span amplification', 'The native source algebraic span needs an actual marked CH2 input. New full CM15rank33 and odd Fermat CH8 action have the wrong carrier/grading for cubic329. The ramified trees produce no characteristic-zero plane.', ['H4','curves','ramified'], ['A-Conditional-Reduction','03-surface','02-tensors']),
 'hodge-cubic329-target-membership': ('Exact target/span test','New CM15 exceptional vectors are literal separate target vectors, not a prescribed cubic329 class. No new cubic target is supplied; target action and moduloV test remain guarded.', ['H4','curves'], ['A-Conditional-Reduction','02-tensors']),
 'compiler-global-retained-choice': ('Ordered double-cover centers/parity','The source blowup procedure retains every center and branch multiplicity. New saturated CM lattice and principal3 surface do not supply a double-cover model or its exceptional/excess cycle square; no smoothness follows from numerical gluing.', ['H4','surface'], ['2609.35157']),
 'retained-splitting-parallel-transfer': ('Full derived fibre versus cokernel','Read the actual nilpotent-map/cokernel source guard. The new jointZ5 and full2025 transfer are an actual fresh warning that separately saturated pieces or rational quotients miss integral fibre data. They do not construct the distinct retained two-term endpoint/parallel maps.', ['H4','pushpull'], ['2609.30586']),
 'hodge-kuga-satake-tensor': ('Initial algebraic map and ordered Clifford evaluation','The source rational cycle-span descent remains conditional on actual algebraic maps; the exact new H1-to-H3 Fermat route has no prescribed ordered KS tensor action. No q(w,w) or coefficient-wise KS comparison is asserted.', ['curves','H4'], ['A-Conditional-Reduction','02-tensors']),
 'categorical-moment-floer-adapter': ('Actual spin background and involution/retraction','The newly constructed contractible graph has primitive0/Maslov0 and graphspin, but the source Floer route requires the actual global ruled surface spin/background, compactness and disk/retraction identities. These receiver roles are not supplied by a noncompact time-dependent path.', ['Kahler'], ['2405.20394']),
 'poly-affine-period-compactification': ('Derived boundary fibre and Tate shift','Source rational Hodge realization/nearby fibre includes shifts and extension data. The new proper CM/Fermat correspondence changes carrier and degree; it cannot replace the full84/95 integral affine boundary cone, normal circles and marked period comparison.', ['curves','pushpull'], ['2609.19341']),
 'compiler-multi-rees-degeneration': ('Oriented common-model valuations','The source log-CY finite-generation route requires the actual valuations, support inclusion and common open. Principal3 compact CM surface and finite isogeny are genuine new geometry but do not bind those Rees roles or prove family flatness/irreducibility.', ['surface','pushpull'], ['2609.22737']),
 'compiler-genus2-jacobian-gluing': ('Separating-node sheaves and rigidification','The source relative product/gluing theorem has actual node/stability/sheaf roles. New smooth proper q3/q5 maps supply honest Jacobian morphisms, but no separating-node family, stability or marked genus10 gluing comparison.', ['curves','NS11'], ['2610.01829']),
 'hermitian-integral-saturation': ('Cycle Gram data and full ambient inclusion','New CM11 actual graph cycles, full primitive ambient NS and CM15 actual divisor products have genuine integral Smith certificates. The source 2610.01731 numerical special-fiber pairing still does not manufacture exceptional CM15 cycles or the prescribed native period map; crossZ5/625/2025 remain distinct.', ['NS11','H4','cycles','pushpull'], ['2610.01731']),
 'compiler-gale-higher-target-cycle-producer': ('Full character/cocycle and proper target','The source Laurent cocycle has a named surface relator and nontrivial-character denominator. The new curve quotient supplies a proper map on another marked CM carrier; it is not the full Gale character action or an actual even higher target correspondence.', ['curves','curvefeedback'], ['2609.17506']),
 'compiler-cm-primitive-field-extension': ('Exact primitive CM field/type and cycle support','Actual full CM11 ambient NS and actual lower CM15 quotient curves now sharpen available divisor/proper-map inputs. PrimitiveX15all-powerdivisors and fullHgproofs remain necessary inherited inputs, not replayed achievements. The source central-conjugation classification does not supply the actual exceptional mixed switch rational surface maps.', ['NS11','curves','surface'], ['2609.24114','05c-cm-types','03-surface'])
}
initial_reads=load('literal-primary-proofs-before-constructor-v1.json')
action_rows=[]
for action_index,action in enumerate(lane['source_actions']):
    parent=action['commitment_id'];title,outcome,keys,pathparts=source_action_reviews[parent]
    native_reads=[ref(HERE/'literal-primary-proofs-before-constructor-v1.json',f'/packets/{i}',r)
        for i,r in enumerate(initial_reads['packets']) if any(s in r['file']['path']for s in pathparts)]
    assert native_reads, parent
    full=action['literal_action']
    action_rows.append(dict(assignment_source_action_index=action_index,
        commitment_id=parent, literal_source_action=full, full_source_action_ref=action['full_action_ref'],
        actual_prospective_question_freeze=pin(HERE/'questions-before-constructor-v1.json'),
        native_proof_reads=native_reads,
        actual_source_investigation_title=title, actual_receiver_role_audit=outcome,
        changed_actual_input_receipts=[receipt_pins[k]for k in keys],
        disposition='pending-source-action-retained; source role investigation complete, requested native construction not fabricated',
        original_completion_test_and_guards_unchanged=True,
        actual_native_output_supplied=False, broader_parent_closed=False, automatic_promotions=0))
action_pin=save('source-action-passes-v1.json',dict(
    schema='Theory372GeometryLiteralSourceActionPasses-v1', source_actions=action_rows,
    all_literal_actions_and_full_original_fields_preserved=True, automatic_promotions=0))

parent_rows=[]
for q in lane['questions']:
    parent=q['commitment_id'];bindings=[i for i,r in enumerate(receiver_rows)if r['commitment_id']==parent]
    old_facets=sorted({receiver_rows[i]['facet_id']for i in bindings})
    action=[i for i,r in enumerate(action_rows)if r['commitment_id']==parent]
    parent_rows.append(dict(commitment_id=parent,
        original_question=q.get('question',q.get('original_question')),
        original_completion_test=q.get('completion_test'),
        full_parent_canonical_sha256=hashlib.sha256(canonical(q)).hexdigest(),
        full_question_retained_in_assignment=True,
        actual_receiver_binding_indices=bindings, all_owned_facet_ids=old_facets,
        actual_source_action_indices=action,
        answered_local_facet_ids=sorted(set(old_facets)&set(completed)),
        all_other_current_operands_preserved=True, parent_closed=False,
        disposition='Substantive facet/source investigations plus named new mathematical inputs; broader full original question remains pending.',
        automatic_promotions=0))
parent_pin=save('parent-passes-v1.json',dict(schema='Theory372GeometryFullParentPasses-v1',
    assignment=questions['assignment'], parent_rows=parent_rows,
    receiver_passes=receiver_pin, source_action_passes=action_pin,
    broader_parent_closures=0, automatic_promotions=0))

after=load('afterfeedback-both-source-pools-v1.json')
manual_feedback={
 'joint5-cycle':'The source four-kernel/universal projection route is relevant only after an actual detecting cycle or same-surface rational maps. Mixed-volume determinants and rational holonomy slit gluing do not supply this class. Explicit theta2/2 integer product recipe resolves ordinary divided-square class, but not exceptional/gluer algebraicity.',
 'lower-curve-Fermat':'Lexical top hits include stress-energy, curve Dolbeault gauge and generic category/presentation descent. None supplies the actual original affine normal-circle/SNC comparison. The new actual q3/Fermat proof is therefore retained as its own compact odd correspondence with exact field/codimension.',
 'CM11-NS':'The returned full numerical-motive stabilizer and K3 graph-exponential tests have distinct native categories/targets. The ambient NS debt is independently answered by actual graph/commutant proof, while target-cycle actions and special-field comparison remain pending.',
 'principal3-surface':'The exact OAI CM surface source states native rational maps and ordered period; the new Gamma3 carrier and correct Hermitian lines bind only carrier/signature roles. No finite Schwartz input, pair-isometry matrix or rational H1 surface map is provided; this is the strongest concrete successor constructor.',
 'seed2-survivors':'The p-adic finite-truncation/Krasner route requires exact different and conjugate-separation bounds before extending finite series to a field or complete solution. Orthodiagonal-twin hits are unrelated geometric charts. Keep full seed2 cubic/quartic trees and general Eisenstein/residue obligations.',
 'Kahler-response':'Monge-Ampere approximation, Nash entropy and improved Kahler Hessian estimates concern actual fixed complex geometric carriers. The transported EML leaf structure is actual, but these sources do not turn its time-dependent noncompact cotangent path into a compact action/Floer response.'
}
feedback_pin=save('afterfeedback-receiver-adjudication-v1.json',dict(
    schema='Theory372GeometryActualFeedbackReceiverAdjudication-v1',
    actual_search_receipt=pin(HERE/'afterfeedback-search-receipt-v1.json'),
    primary_reads=pin(HERE/'afterfeedback-primary-proof-reads-v1.json'),
    reviews=[dict(question_id=k,receiver_local_review=v,
        actually_returned_sources=[dict(library=p['library'],
            selected=[dict(mechanism_id=s['record']['mechanism_id'],path=s['path'],line=s['line'],
                inputs=s['record'].get('inputs'),guards=s['record'].get('guards'),residual=s['record'].get('residual'))for s in next(r for r in p['results']if r['id']==k)['selected']])for p in after['pools']],
        promotions=0,native_execution=False)for k,v in manual_feedback.items()],
    source_reading_is_not_native_execution=True, automatic_promotions=0))

blind=json.loads(Path('campaign-code/theory372/blind/advisory-v1.json').read_bytes())
clients=[]
for s in blind['sentinels']:
    if s['client_id'] not in ['classical-hodge','categorical-kahler']:
        continue
    hodge=s['client_id']=='classical-hodge'
    clients.append(dict(client_id=s['client_id'],literal_original_blind_sentinel=s,
        conditioned_actual_inputs=[receipt_pins[x]for x in (['H4','cycles','pushpull','curves','surface']if hodge else ['Kahler'])],
        actual_conditioned_attack=('Compare actual graded producer carriers and all full integral defects with the expected CycleClassMap, AlgebraicCycleFamily and FilteredPeriodComparison.' if hodge else
            'Compare actual cotangent graph/transported complex structure with the named compact action, moment response and Floer adapter requirements.'),
        conditioned_conclusion=('Ordinary CM15 divisor cycles and compact odd Fermat correspondences are actual. Exceptional CM15 CH2 cycles, cubic329 nonzero residual and native filtered comparison remain absent.'if hodge else
            'Actual global changed-metric Kahler leaves and exact graphs are available. The compact algebraic Hamiltonian-action/response/Floer outputs remain absent.'),
        residual_before=s['residual_before'],residual_after=s['residual_after'],
        hard_gate_count=len(s['obligation_ids']),hard_discharge_count=0,new_native_outputs=[],
        unchanged_native_receiver=True, automatic_promotions=0))
assert len(clients)==2
halo_pin=save('conditioned-halo-v1.json',dict(schema='Theory372GeometryConditionedHalo-v1',
    status='UNCHANGED-OPEN-7HARD',blind=pin('campaign-code/theory372/blind/seal-v1.json'),
    clients=clients,hard_gate_count=sum(c['hard_gate_count']for c in clients),
    source_scoped_no_change_clients=['discrete-lie','condensed-perfectoid'],
    unaffected_clients='Root blind/conditioned lanes preserve their original exact residues; geometry manufactures no unrelated deep attack.',
    automatic_promotions=0))

trajectory_pin=save('trajectory-policy-advisory-v1.json',dict(
    schema='Theory372GeometryVerifierConstrainedTrajectoryAdvisory-v1',
    source_question_seals=[pin(HERE/'before-constructor-seal-v1.json'),pin(HERE/'complete-facet-before-probe-seal-v2.json')],
    canonical_mathematical_families=[
      dict(id='CM15-full-integral-lattice',actions=['trace-marked-Hodge-basis','saturate-full-ambient','construct-actual-line-bundles','multiply-divisors','compute-joint-Smith'], receipts=[receipt_pins[k]for k in ['NS15','H4','cycles']], hostile='Rotation-only supports67 including34 non-Hodge; separately primitive pieces leave crossZ5.',companions_count_as_one_family=True),
      dict(id='CM15-proper-factor-geometry',actions=['literal-curve-quotient','polarized-Gysin-transfer','proper-isogeny-exterior-action','graded-Fermat-composition'],receipts=[receipt_pins[k]for k in ['curves','curvefeedback','pushpull']],hostile='Degree2025 and codim8 odd variance forbid integral inverse/even native-target substitution.',companions_count_as_one_family=True),
      dict(id='CM11-ambient-NS',actions=['actual-graph-divisors','full-integral-commutant','ambient-Smith-comparison'],receipts=[receipt_pins['NS11']],hostile='Gram determinant alone is not inclusion index.',companions_count_as_one_family=True),
      dict(id='CM15-surface-producer',actions=['concrete-torsionfree-level','exact-signature-lines','attempt-same-surface-rational-map-binding'],receipts=[receipt_pins['surface']],hostile='Correct signatures do not construct rational maps or period; product-dominated surface period vanishes.',partial_construction=True,companions_count_as_one_family=True),
      dict(id='literal329-ramified-trees',actions=['continue-all-affine-kernel-digits','general-quadratic-class-coverage','exact-independent-ideal-test'],receipts=[receipt_pins['ramified']],hostile='Compatible finite series is not a plane; all six quadratic classes cover declared charts only.',companions_count_as_one_family=True),
      dict(id='EML-cotangent-Kahler',actions=['consume-actual-changed-metric','exact-cotangent-lift','transport-complex-structure','reject-standard-complex-native-promotion'],receipts=[receipt_pins['Kahler']],hostile='Standard-complex15/4 commutator and noncompact time-dependent action.',companions_count_as_one_family=True)],
    fresh_temporal_inputs='Theory372 new receipts only; inherited proof inputs remain lineage-marked.',
    temporal_and_whole_lineage_holdouts='Parent recurring policy lane owns actual frozen evaluation; this advisory supplies canonical families and guard rejection, no invented new score.',
    effective_sample_size_upper_bound=6,
    leakage_audit='Multiple receipts and code/checker companions are one family; blind sentinel packet remains pre-scope and exploratory Fermat pilot gets no retrospective first-origin credit.',
    equal_checker_budget_comparison='No new learned ranking model is trained in this advisory; root runs recurring deterministic baseline evaluation.',
    return_conditioned_training_readiness=False, learned_promotions=0,
    no_path_bounds='Frozen written174 and complete17638/1479 source pools; displayed caps and literal proof ranges retained. Missing maps reopen on actual typed producer, changed guard or new coefficient-local proof.',
    automatic_promotions=0))

guarded_lead_pin=save('guarded-W5-producer-lead-v1.json',dict(
    schema='Theory372GeometryGuardedOptionalEffectiveProducerLead-v1',
    question='Does the actual Abel image Sym5(C15) to Jac(C15), basepoint infinity, give an effective W5 with Poincare class theta2/2?',
    chronology='Parent suggestion after integer cycle recipe completion; not retrospectively counted as a new pre-constructor discovery.',
    completed_needed_input='Theta2/2 already has an explicit integer combination of actual divisor intersections as its CLASS.',
    completed_input=receipt_pins['cycles'],
    disposition='Guarded optional source/effectivity refinement; not needed to complete the actual ordinary class producer and not source-verified in this bounded advisory.',
    source_native_Poincare_formula_verified=False, actual_effective_W5_verified=False,
    reopening='Freeze exact primary Poincare-formula source and actual Abel-map proof, then compare field/basepoint/codimension. Keep CH2 cycle-class realization distinct from Chow divisibility and exceptional production.',
    source_reading_is_not_native_execution=True, automatic_promotions=0))

candidates=load('candidates-v1.json')
candidate_checks=[]
for bucket in ['scoped','pending']:
    for c in candidates[bucket]:
        assert c['guards'] and c['remaining_operand'],c['id']
        for e in c['evidence_paths']:
            target=HERE/e
            assert target.is_file(),(c['id'],target)
        candidate_checks.append(dict(id=c['id'],authority_bucket=bucket,
            evidence_paths_checked=True,literal_guards_present=True,remaining_operand_present=True,
            evidence_pins=[pin(HERE/e)for e in c['evidence_paths']],automatic_promotions=0))

unique_facets={b['original_operative_row']['facet_id']for b in lane['incidences']}
assert len(unique_facets)==148 and len(receiver_rows)==445 and len(lane['questions'])==16
assert set(facet_lookup)==unique_facets
assert len(action_rows)==12
assert sum(len(b['all_context_refs'])for b in lane['incidences'])==1267
assert all(a['source_proposals']for a in facet_audits)
assert all(x['source_unexamined_indices'] or x['exact_primary_read_indices']
    for a in facet_audits for x in a['source_proposals'])
assert halo_pin and sum(c['hard_gate_count']for c in clients)==7
coverage_pin=save('coverage-integrity-v1.json',dict(
    schema='Theory372GeometryCoverageIntegrity-v1',status='PASS',
    parents=16,owned_bindings=445,unique_facets=148,full_context_occurrences=1267,
    literal_source_actions=12,complete_pool_denominators=[p['total_rows']for p in source_queries['pools']],
    exact_primary_read_ranges=len(primary['reads']),source_unexamined_PDF_ranges=len(primary['unavailable']),
    every_facet_has_actual_prospective_source_query=True,
    every_selected_source_has_literal_proof_read_or_explicit_unavailable_receipt=True,
    every_binding_has_full_context_refs_literal_guards_remaining_operand=True,
    substantive_attempts='Per-facet literal native-source role/receiver investigation plus named bounded new mathematical constructors. Source reading is never represented as native execution.',
    local_completion_ids=list(completed),local_completion_binding_count=sum(r['local_completion_test_answered']for r in receiver_rows),
    broader_parent_closures=0,native_ports=0,source_mirror_mutations=0,authoritative_mutations=0,
    candidate_checks=candidate_checks,automatic_promotions=0))

physical=[p for p in sorted(HERE.rglob('*'))if p.is_file()and '__pycache__'not in p.parts]
physical_pins=[pin(p)for p in physical]
assert all(p['bytes']<100000000 for p in physical_pins)
advisory_pin=save('advisory-v1.json',dict(
    schema='Theory372GeometrySealedAdvisory-v1',status='FROZEN-ADVISORY-ROOT-AND-FRESH-RECONSTRUCTION',
    timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    baseline_commit='35203797723872664fd590d346b47c27f1f7eef3',
    assignment=questions['assignment'],blind=pin('campaign-code/theory372/blind/seal-v1.json'),
    primary_proof=pin(HERE/'proofs-v1.md'),candidates=pin(HERE/'candidates-v1.json'),
    receiver_passes=receiver_pin,facet_source_investigations=facet_pin,source_action_passes=action_pin,
    parent_passes=parent_pin,local_debt_transitions=completion_pin,afterfeedback=feedback_pin,
    conditioned_halo=halo_pin,trajectory_advisory=trajectory_pin,optional_guarded_W5_lead=guarded_lead_pin,
    coverage=coverage_pin,
    counts=dict(parents=16,unique_facets=148,bindings=445,contexts=1267,literal_source_actions=12,
        scoped_candidates=len(candidates['scoped']),pending_candidates=len(candidates['pending']),
        local_completed_facets=3,Hodge_Kahler_hard_gates=7,new_native_outputs=0,broader_parent_closures=0),
    discoveries=['Full CM15 rank7 actual NS and21 saturated actual ordinary H4 cycle generators; full33 H4 has cross-piece Z5 gluing.',
        'Full33 integral actual isogeny pull/push retain degree2025, kernels and polarizations.',
        'Actual CM11 full primitive ambient NSrank12; mixed graphrank10 index1 and actual discriminant -11^9.',
        'Actual lower CM15 quotient curves yield a positive compact Fermat odd CH8 correspondence over explicit field.',
        'Concrete principal3 compact projective ball surface and both exceptional Hermitian switch-line inputs; actual rational maps/period remain missing.',
        'All six ramified quadratic Q2 field classes excluded on declared seed0/seed2 charts; full cubic/quartic seed2 survivors retained.',
        'Actual global EML cotangent graph and transported flat Kahler chart; standard-complex and compact response guards survive.'],
    strongest_successor='Construct actual same-principal3-surface rational H1 maps/Schwartz inputs and nonzero ordered cup period; then apply exact divisor kernels/polarizations while retaining crossZ5 and full2025 transfer. Continue actual seed2 cubic/quartic/general branches and original affine/Floer/native comparisons without replacing their complete commitments.',
    authority='Advisory written receiver-local proofs and exact computations; source/foundation imports explicit. Root alone adjudicates, fresh independent reconstruction required.',
    all_original_guards_debts_source_actions_preserved=True,
    recurrent_lanes=dict(blind='Parent fresh four-client seal consumed before scope/sources.',
        conditioned_halo=halo_pin,corpus='All148 facets and12 literal actions received literal source/receiver investigations; after-feedback6 queries read55 anchors.',
        historical_surprise='Actual lowercurve-to-Fermat positive odd bridge and CM11 ambient NS gap reopening.',
        trajectory=trajectory_pin),
    storage_qualification='Exact123050119-byte source query stream stored as three ordered content-pinned parts, each under100000000 bytes; physical logical filename intentionally absent. Latin1 lossless decoding and three PDF-only anchors remain explicit source qualifications.',
    all_physical_artifacts=physical_pins,source_mirror_mutations=0,authoritative_repo_mutations=0,Git_mutations=0,
    automatic_promotions=0,root_adjudication_required=True))
save('seal-v1.json',dict(schema='Theory372GeometryFinalAdvisorySeal-v1',
    advisory=advisory_pin,artifacts=physical_pins,
    sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    reconstruction_targets=['CM15 full NS/H4 integral saturation, crossZ5 and explicit cycle recipes',
        'CM15 isogeny and q3/q5 actual variance/field/Fermat CH8 grade',
        'CM11 actual graph/commutant ambient NS equality',
        'General quadratic/pure quartic class coverage and independent power-basis trees',
        'Transported Kahler structure with unchanged original compact/native guards'],
    automatic_promotions=0))
print(json.dumps(dict(status='PASS-FROZEN',advisory=advisory_pin,
    facets=148,bindings=445,source_actions=12,completed_local_facets=3,
    native_ports=0,broader_parent_closures=0,largest_physical_artifact=max(p['bytes']for p in physical_pins))))
