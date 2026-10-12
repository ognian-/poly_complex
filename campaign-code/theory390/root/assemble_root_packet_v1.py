"""Freeze mathematical candidates and explicit residuals; no atlas admission."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def pin(path):
    p = Path(path)
    if not p.is_absolute(): p = ROOT / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def write(name, value):
    (HERE / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


portfolio = json.loads((ROOT / 'campaign-code/theory389/root/successor-test-portfolio-v1.json').read_text())
common = [pin(HERE / 'root-derivations-v1.md'), pin(HERE / 'source-readings-v1.json')]
data = {
    56: (
        'Exact positive retained chain sections on changed actual gasket and cube metrics have rational primal/dual KKT certificates. The gasket stage1 tangent has dimension135 and75 active zero slacks; positivity has strictly positive cost. The changed cube has zero cost. A unique negative section gives a separate exact infeasibility certificate.',
        ['positive_chain_service_v1.py', 'experiments/gasket-0-first-output-v1.json', 'experiments/gasket-0-last-output-v1.json', 'experiments/gasket-1-first-output-v1.json', 'experiments/changed-cube-stage3-output-v1.json', 'experiments/service-validation-v1.json'],
        'A certified finite constrained optimum is supplied; no general feasibility decision, integral/equivariant section, arbitrary-depth theorem or full original-generator map.',
        'Use the forced support condition p0*S0=I with nonnegative stochastic p0 to reduce the next gasket positivity problem to pure-owner columns, then compute a changed active face and a composition associator with exact energy defect.',
        ['schur-2609.34751']),
    60: (
        'Actual addressed Work2 coordinate cubes admit rational Walsh scale chain summands; every positive scale is acyclic. The integral symmetric synthesis lattice has total index2^(N*3^(N-1)) and H0 image2^N Z. The pinned27-cell metric is compatible; changed axes and dimensions are computed.',
        ['cube_scale_attachment_v1.py', 'cube_scale_service_v1.py', 'experiments/actual-cube-scale-attachment-v1.json', 'experiments/cube-service-changed-output-v1.json', 'experiments/service-validation-v1.json'],
        'This is an actual subcomplex, but not the full85/95 compact attachment. The positive-scale acyclicity differs from interval-Cantor H0 detail. Rational and integral lattices remain distinct.',
        'Attach two actual adjacent addressed cubes along their common face; test whether the local scale filtrations glue, compute any boundary commutator and the integral Mayer-Vietoris/H0 correction before extending to the full attachment.',
        ['lang-1998']),
    61: (
        'On the actual torus coarse image, the unique original-metric orthogonal projector has incoming/outgoing cochain defects of rank2 at two changed parameters. Averaging the metric over the actual C3 action repairs both adjoints on a changed receiver. A new marked metric-compression checker proves B-K A^-1 K positive semidefinite, its rank and equality criterion, including actual gasket examples.',
        ['torus_metric_repair_v1.py', 'compression_metric_service_v1.py', 'experiments/torus-metric-repair-output-v1.json', 'experiments/compression-gasket-output-v1.json', 'experiments/service-validation-v1.json'],
        'Original G plus fixed coarse image plus orthogonality is obstructed in these cases. Changed metric repair supplies no original Psi realization. Compression is finite positive-definite linear algebra, with no inferred numerical-range or infinite-domain theorem.',
        'Compute the minimal positive translation-invariant metric correction under an explicitly chosen norm and compare its compression defect with the original signed chain retraction; test an actual inclusion under each metric before any operator-domain transfer.',
        ['schur-2609.34751', '2609.16708v1']),
    63: (
        'Three specified retained tag computations give an actual asynchronous product cube and an integral chain isomorphism to the addressed Work2 cube. Conditional expectations and all64 degree-zero Walsh products transport. The three-level exact entropy has coarse-dependent third Hessian15/104; Haar/Walsh indices128/4096 are retained.',
        ['tag_cube_entropy_v1.py', 'experiments/actual-tag-cube-entropy-v1.json', 'experiments/tag-component-0-v1.json.gz', 'experiments/tag-component-1-v1.json.gz', 'experiments/tag-component-2-v1.json.gz'],
        'Commutation follows from disjoint complete state components. This is not a diamond in one deterministic machine, a physical invariant law, or a higher-cup/A-infinity map.',
        'Compute the Alexander-Whitney cup and its first chain-homotopy coherence through the actual product inclusion, then test a genuinely shared recorder component to expose the first noncommuting square and its retained correction.',
        ['lang-1998']),
    66: (
        'For the actual completed direct sum c0(N,Zp), continuous duplication/sum satisfies SR=2I, while chosen-child splitting remains noninvariant. The diag(2,5) complex retains independent2/5-primary H0. The declared product of binary augmentation and actual CM11 NS norm has invariant functional image exactly10Z and10Zp after coefficient completion.',
        ['completed_trace_square_v1.py', 'experiments/completed-trace-square-v1.json', 'lean-positive-trace-v3.txt'],
        'The c0 and flatness/derived-completion proof is receiver-specific. The geometric tensor product is declared, not an original H1/cycle comparison. Source trace injectivity never supplies integral symmetric splitting.',
        'Test a nonsplit completed two-term extension carrying both retained actions, compute its connecting map before and after2/5 completion, and compare a supplied actual geometric trace square without dividing a nonunit.',
        ['2609.30851v1', '2609.34312', '2609.35404'])
}

records = []
for ordinal, (statement, evidence, guards, successor, sources) in data.items():
    test = portfolio['tests'][ordinal - 1]
    records.append(dict(
        id=test['id'], ordinal=ordinal, campaign='Theory390', automatic_promotions=0,
        root_adjudication_required=True, statement=statement,
        authority_class='exact-computation-and-written-receiver-local-proof-pending-review',
        evidence=[pin(HERE / p) for p in evidence] + common,
        literal_completion_predicate={k:test[k] for k in ('bounded_success','next_exact_test','success_criteria')},
        literal_completion_advisory='Finite receiver clauses supplied; original broader facets remain open.',
        consumes_record_ids=test['consumes_record_ids'],
        current_qualified_input_statements=test['root_qualified_input_statements'],
        inherited_guards=test['inherited_hostile_controls'], guards=[guards],
        remaining_operand=guards, missing_registered_producer=test['missing_registered_producer'],
        changed_producer_or_guard=statement,
        changes=dict(lineages=['RDIC','Cantor-Haar','Work2','fold','compiler','condensed-perfectoid'],
                     watchers_requiring_later_pass=test['missing_registered_producer']['registered_commitment_ids']),
        whole_binding_coverage_from_this_test_alone=False, broader_parent_closed=False,
        native_composable=False, next_exact_test=successor,
        atlas_disposition_proposed='published-typed-result-pending-root', source_ids=sources))
write('per-test-results-v1.json',dict(schema='Theory390RootPerTestResults-v1',count=5,records=records,automatic_promotions=0))
services = []
for name, schema, statement, exemplar in [
    ('positive_chain_service_v1.py','PositiveChainSectionInput-v1','Exact constrained graded section optimum, bounded inconclusive result, or unique-section infeasibility certificate.','experiments/edge-input-v1.json'),
    ('compression_metric_service_v1.py','MetricCompressionDefectInput-v1','Exact marked compression defect, reduction/equality and rank criterion.','experiments/compression-gasket-input-v1.json'),
    ('cube_scale_service_v1.py','ActualCubeScaleInput-v1','Actual addressed1..3-dimensional Work2 cube boundary, scales and integral indices.','experiments/cube-service-changed-input-v1.json')]:
    services.append(dict(service_id='t390-'+name.removesuffix('_service_v1.py').replace('_','-'),
                         implementation=pin(HERE/name), input_schema=schema,
                         statement=statement, example_input=pin(HERE/exemplar),
                         validation=pin(HERE/'experiments/service-validation-v1.json'),
                         native_composable=False, automatic_promotions=0,
                         proposed_authority='separately-callable-exact-checker-pending-review'))
write('service-proposals-v1.json',dict(schema='Theory390RootServiceProposals-v1',services=services,automatic_promotions=0))
source_all = json.loads((ROOT/'campaign-code/theory389/successor-review/source-followups-v1.json').read_text())
actions=[]
for sourceid, ordinals, application, residual in [
    ('lang-1998',[60,63], 'Changed actual marked coordinate cubes and three-recorder product; exact XOR multiplication, full signed boundaries and separate Haar/Walsh indices computed.', 'Higher-cup coherence, shared-state noncommuting transitions and original physical measure remain missing.'),
    ('schur-2609.34751',[56,61], 'Source equality-constrained Schur mechanism is an explicitly limited input to an independently proved cone KKT certificate, with positive state laws on changed gasket/cube metrics and exact active multipliers.', 'A whole original positive/state generator intertwiner and integral/equivariant optimizer remain missing.')]:
    old=next(s for s in source_all['additional_source_followups'] if s['id']==sourceid)
    actions.append(dict(id=sourceid,inherited_literal_action=old,actual_application=application,
                        current_tests=ordinals,remaining_source_specific_input=residual,
                        evidence=[pin(HERE/'per-test-results-v1.json'),pin(HERE/'source-readings-v1.json')],
                        automatic_promotions=0, supplements_do_not_replace_46_literal_actions=True))
write('source-actions-v1.json',dict(schema='Theory390RootSourceActions-v1',literal_source_actions=[],supplemental_source_actions=actions,additional_new_source='2609.16708v1',automatic_promotions=0))
write('effort-accounting-v1.json',dict(schema='Theory390RootEffortEstimate-v1',unit='relative substantive research and implementation effort; retrospective estimate, not wall-clock measurement',
    total=25,paper_to_execution=10,share=0.4,minimum=0.25,
    source_work=[dict(task='Schur equality mechanism extended and reconstructed into positive-chain KKT checker',effort=4),
                 dict(task='Marked metric inverse-compression source implemented with changed actual gasket and equality hostile',effort=2),
                 dict(task='Lang mechanism transported through actual cube and retained recorder product with multiplication/lattice checks',effort=2),
                 dict(task='Trace source kernels implemented on completed2/5 square and selectively formalized',effort=2)],
    excluded=['reading-only','administrative packet assembly','unchanged replay','other agents work'],
    automatic_promotions=0))
write('advisory-packet-v1.json',dict(schema='Theory390RootMathematicalPacket-v1',automatic_promotions=0,
    owned_tests=sorted(data),root_adjudication_required=True,
    per_test_results=pin(HERE/'per-test-results-v1.json'),derivations=pin(HERE/'root-derivations-v1.md'),
    source_actions=pin(HERE/'source-actions-v1.json'),effort=pin(HERE/'effort-accounting-v1.json'),
    service_proposals=pin(HERE/'service-proposals-v1.json'),
    lean=dict(source=pin(ROOT/'env-lean/EnvLean/Theory390PositiveTrace.lean'),successful_output=pin(HERE/'lean-positive-trace-v3.txt'),
              scope='Abstract torsion-free trace injection, cone-energy minimum and independent2/5 divisibility only.'),
    all5_received_changed_math=True,no_parent_closed=True, no_atlas_admission_yet=True))
print(json.dumps(dict(status='frozen-candidate-packet',tests=5,services=3,automatic_promotions=0)))
