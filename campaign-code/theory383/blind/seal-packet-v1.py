"""Seal the blind advisory packet after reading actual bounded outputs."""
from pathlib import Path
import datetime, hashlib, json, subprocess, sys

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(name,obj):
    with (OUT/name).open('x') as f:
        json.dump(obj,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')

frozen=json.loads((OUT/'prospective-questions-v1.json').read_text())
actual=json.loads((OUT/'actual-queries-v1.json').read_text())
guards=json.loads((OUT/'guard-sentinels-v1.json').read_text())
notes={
    'classical-hodge':dict(
        hypothesis='A same-object Chow correspondence with nonzero exceptional cycle components and the correct rational filtered comparison could narrow the standing Hodge residual.',
        observations=[
            'The first result t378-CM15-actual-H1-maps-and-completeintersection-fourcup-separator supplies actual smooth projective source families but proves their selected four-cups vanish. It retains the fixed source embedding lines and ordered (1,1,c,c) slots.',
            'The exposed CM11 four-kernel result supplies a genuine scoped CH2 cycle with opposite-pair support. Its target marking and prescribed correspondence remain separate operands; this is not full target-class coverage.',
            'The displayed topological, integral-cohomological and recorder records do not construct the named rational Chow-to-filtered-period map.'],
        exact_missing_producers=[
            'A nondivisor Albanese surface class or actual ball/theta H1 images with a nonzero ordered exceptional four-cup for the named CM15 target; twelve exceptional cycles and integral gluing remain pending.',
            'An executable coefficient-correct CycleClassMap, a full-target AlgebraicCycleFamily, and a same-variety FilteredPeriodComparison, with any claimed effectivity separately witnessed.'],
        falsifiers=['A proposed complete-intersection construction still has zero exceptional four-cup on the fixed source lines.',
            'A complex-only, topological or local period match fails the rational same-object cycle/filtration tests.',
            'A negative-degree class claimed effective fails the prospectively frozen P1 control.'],
        reopening='A new same-target algebraic cycle or marked comparison must pass rationality, codimension and filtered comparison checks; it must demonstrably shrink one of the three named residuals.'),
    'categorical-kahler':dict(
        hypothesis='A supported local jet construction may become relevant only after an explicit global, same-carrier geometric response and nonlinear moment comparison is supplied.',
        observations=[
            'The first result t381-analytic-actual-ruled-third-jet-cocycle-full-EML-expressions supplies full ordinary third-jet chart compatibility in the declared full EML signature; its cubic jet expressions are completed inputs.',
            'The all-order invariant-jet obstruction remains scoped to global reparametrization-invariant polynomial jets on the specified elliptic ruled surface. It does not rule out supported or different-carrier constructions.',
            'Hamiltonian and local shearing records retain global original form, period, metric, native derivative-register and force obligations; they do not supply the conjecture-specific natural arrow.'],
        exact_missing_producers=[
            'A complete OffDiagonalResponse on the conjecture carrier, with a GeometricMorphism and SameObjectComparison preserving all object data.',
            'The global source operation/derivative-register dictionary and nonlinear moment law with native naturality; local chart cocycles and finite jets are insufficient.',
            'When using the displayed ruled construction, retain supported-domain conditions, actual overlap multiplication/division and global original form, metric and period maps.'],
        falsifiers=['Equal positive Hessian diagonals with different mixed derivatives defeat diagonal-to-full-response inference.',
            'A local finite jet that fails an overlap/naturality square cannot discharge the global native-arrow gate.',
            'A same-dimension changed carrier cannot replace a typed same-object comparison.'],
        reopening='An actual same-carrier off-diagonal construction with native naturality or a precise receiver-local obstruction would trigger deeper work; merely retrieving another local jet does not.'),
    'discrete-lie':dict(
        hypothesis='A genuine action-compatible cellular comparison could connect the exposed group-level constructions to the standing client only after the original lattice, field and global boundary/building receiver are matched.',
        observations=[
            'The first result t382-original-graph-contact-Nielsen-moves retains strict group and based-homotopy carrier equivariance for its declared nonfaithful Heisenberg quotients. Its changed quotient sends the torus generator to a commutator and kills that H1 class.',
            'The integral Heisenberg lift provides a scoped contact-parity criterion, not a reductive arithmetic boundary/building map.',
            'The rank-one cellular/prism result is a genuine scoped construction on the actual grid skeleton; the displayed higher-rank, local-descent and original-comparison residuals remain.',
            'The current manual also declares a separately callable Q2 arithmetic-building service. Its supplied literal arithmetic receiver does not identify the original Work2 group or supply complex toric framing. It was not executed.'],
        exact_missing_producers=[
            'Chosen cellular/cochain and higher coherent maps comparing the original graph/action with the intended receiver, preserving original H1, cup products and stabilizers.',
            'A MeasurableBoundaryMap, panel/opposition-compatible GlobalBuildingMorphism, and RigidityRealization for the named original lattice and field.',
            'For the explicit arithmetic-building service, a justified original-group and framing adapter before any transfer to the original client.'],
        falsifiers=['The one-point orbit sets of trivial and C2 actions agree while automorphism-group orders differ; quotient equality loses required action data.',
            'A map killing the retained original H1 class fails a claimed H1-preserving comparison.',
            'One apartment, a nilpotent quotient or bounded Cartan defect cannot alone certify all overlap and rigidity hypotheses.'],
        reopening='A faithful or explicitly justified original-action adapter, measurable boundary map or exact panel-gluing certificate with lattice/field hypotheses could trigger a deep attack.'),
    'condensed-perfectoid':dict(
        hypothesis='The existing finite-perfect solid exchange could support a comparison only after the actual geometric tower and before-specialization exchange hypotheses are independently constructed.',
        observations=[
            'The first result t381-projective-Nygaard-iteration-solid-perfect-exchange is an existing positive theorem for iteration after crystalline specialization, fixed finite geometric dimension/cut and finite-perfect solid W coefficients.',
            'It explicitly retains A_inf specialization-limit exchange, nonsplit geometric prismatic tower maps and perfectoid descent. Its W[1/p] separator rejects unrestricted coefficient extension.',
            'Finite p-adic integer-lift and derived nullhomotopy services solve supplied bounded linear receivers. They do not produce the actual geometric Frobenius, filtration or infinite-tower comparison.'],
        exact_missing_producers=[
            'Original geometric filtered/Frobenius maps for the nonsplit prismatic tower, plus a native finite-free comparison with all source hypotheses.',
            'A before-crystalline-specialization A_inf exchange map with valid completeness/continuity hypotheses, and effective descent to the specified perfectoid tower.',
            'Any enlarged nonperfect coefficient class needs a new exact exchange theorem; finite-perfect W-module exchange does not supply it.'],
        falsifiers=['An ordinary tensor/product interchange admitting the sequence (1/n!) without a common denominator fails the exact algebraic control.',
            'Cohomology or Smith-profile agreement alone cannot produce the required cochain maps and homotopies.',
            'A proposed use of after-specialization exchange as an A_inf or perfectoid descent theorem violates the displayed coefficient and receiver guards.'],
        reopening='Actual nonsplit geometric maps together with a verified A_inf base-change/limit or perfectoid-descent comparison would be a structural trigger; the already-pinned finite-perfect theorem is inherited evidence.'),
}
decisions=[]
for c in frozen['clients']:
    client=c['client_id']
    output=json.loads((OUT/(client+'-query-v1.json')).read_text())['result']['reviewed_frontier']
    gate_after=[]
    for o in c['obligations']:
        gate_after.append(dict(obligation_id=o['id'],before='open',after='open',expected_type=o['expected_type'],
            missing_discharge_test=o['discharge_test'],authority_delta='none'))
    decisions.append(dict(client_id=client,baseline_spec=c['spec'],
        semantic_spec_digest=c['semantic_spec_digest'],question=c['question'],
        actual_output=pin(OUT/(client+'-query-v1.json')),
        displayed_ids=[m['id'] for m in output['matches']],
        query_result_bounds=dict(library_records=output['library_records'],eligible_records=output['eligible_records'],display_limit=6),
        decision='no-new-deep-trigger-in-bounded-blind-packet',
        no_change_receipt='Standing client/specification, guards and all hard obligations are unchanged. This packet introduces no frontier delta or new producer.',
        deep_attack=False,changed_typed_inputs=[],hard_gate_receipts=gate_after,
        residual_before=c['normalized_residuals'],residual_after=c['normalized_residuals'],
        type_guards=c['type_guards'],forbidden_relaxations=c['forbidden_relaxations'],
        bounded_conclusion='None of the six displayed records supplies a new discharge certificate for this client. This is not a no-path theorem or an exhaustive atlas judgement.',
        authority='advisory blind receiver reading; inherited record authority is preserved',**notes[client]))

write('advisory-v1.json',dict(schema='Theory383BlindFourClientAdvisory-v1',
    repository_commit=frozen['repository_commit'],campaign='Theory383',automatic_promotions=0,
    status='frozen-blind-advisory',fresh_role='four-client blind sentinel',
    prospective_questions=pin(OUT/'prospective-questions-v1.json'),actual_queries=pin(OUT/'actual-queries-v1.json'),
    input_pins=pin(OUT/'input-pins-v1.json'),guard_sentinels=pin(OUT/'guard-sentinels-v1.json'),
    methodological_observation='All four natural-language questions have all658 records eligible because the literal overlap ranker retains common tokens. Top6 is exposure only; relevant records may be below the display cap. Questions were not retuned after seeing results.',
    receiver_layers=dict(reviewed_written_records=658,native_Source_rules=427,native_Source_interfaces=439,
        separately_callable_services=41,services_executed=0,native_ports_added=0,native_Source_instances=0),
    decisions=decisions,hard_gates_open=15,hard_discharges=0,
    affected_dependency_closure='No Theory383 frontier consumed; all standing receiver specs unchanged.',
    candidate_common_adapter='Same-object comparison with preserved coefficients/actions/filtration is a shared research pattern, not a common typed executable adapter.',
    authority_classes_preserved=['candidate','source-scoped','computational','independently reconstructed','proved','formally verified'],
    nonclaims=['No atlas or grammar mutation','No automatic promotion','No proof of any whole-client conjecture',
        'No absence theorem from ranking or display cap','No source theorem imported','No native input inferred'],
    literature_exposure=False,conditioned_exposure=False,
    original_parent_questions_remain_pending=True))

pins=json.loads((OUT/'input-pins-v1.json').read_text())['files']
for p in pins:assert pin(ROOT/p['path'])==p,p['path']
assert sum(len(c['hard_gate_receipts']) for c in decisions)==15
assert all(c['residual_before']==c['residual_after'] for c in decisions)
assert len(actual['queries'])==4 and guards['hard_gates_open']==15
assert all(o['status']=='open' for o in guards['standing_gates'])
write('validation-v1.json',dict(schema='Theory383BlindValidation-v1',input_pins_verified=len(pins),
    prospective_before_queries=all(frozen['frozen_at_utc']<q['started_at_utc'] for q in actual['queries']),
    reviewed_queries=4,all_queries_succeeded=True,hard_gates_open=15,residuals_unchanged=True,
    exact_guard_controls=4,automatic_promotions=0,native_Source_instances=0,
    mathematical_service_executions=0,corpus_reads=0,conditioned_reads=0,
    query_ranking_limitation_explicit=True,python_version=sys.version,
    authority='artifact consistency and exact local controls; no mathematical authority promotion'))
artifacts=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file()]
write('seal-v1.json',dict(schema='Theory383BlindSeal-v1',sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    repository_commit=frozen['repository_commit'],automatic_promotions=0,
    packet=pin(OUT/'advisory-v1.json'),input_manifest=pin(OUT/'input-pins-v1.json'),
    artifacts=artifacts,blind=True,literature_exposure=False,conditioned_exposure=False,
    all_input_pins_unchanged=True,authority='advisory packet; root alone adjudicates and publishes'))
print(json.dumps(dict(packet=pin(OUT/'advisory-v1.json'),seal=pin(OUT/'seal-v1.json'),
    queries=4,guards=4,hard_gates_open=15,hard_discharges=0),indent=2))
