"""Freeze advisory mathematical candidates; this does not admit any record."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,z):(HERE/p).write_text(json.dumps(z,indent=2,sort_keys=True)+'\n')
D='campaign-code/theory388/root/'
proof=pin(D+'metric-chain-derivations-v1.md')
base=dict(authority_class='candidate-exact-computation-and-written-derivation',
    automatic_promotions=0,full_parent_closed=False,independent_review_required=True,
    root_adjudicated=False,record_kind='scoped-result',native_ports=0,written_proof=proof,
    guards=['Only literal finite receiver and specified coefficient/domain/metric/action are asserted.',
        'No automatic native realization, geometric cycle descent or parent completion.'])
specs=[
 ('optimal-graded-chain-section','Unique optimal graded chain section from exact affine Schur constraints',
  [56,51],['metric-attachment-response','retained-splitting-parallel-transfer','compiler-global-retained-choice'],
  'For a supplied finite graded contraction and positive metric, full affine constraints give the unique rational/real minimum of Tr(Q^-1 T^t G T), with exact positive remainder and repair comparison.',
  'Transport the optimum under actual compositions, coefficient changes and a supplied physical generator map; retain the declared trace objective.',
  ['chain-optimization-v1.json','chain-examples/local-validation-v1.json','source-mechanism-read-v1.json'],True),
 ('cube-optimal-composition-obstruction','Third actual cube cancellation defeats composition of local optima',
  [56],['metric-attachment-response','retained-splitting-parallel-transfer','compiler-global-retained-choice'],
  'On the actual addressed cube, the second global optimum strictly improves the homotopy repair; the third global optimum strictly improves the composed local optima.',
  'Construct a compatible composition correction with its exact energy defect; produce a genuine fold/recorder or generator adapter.',
  ['chain-optimization-v1.json'],True),
 ('integral-adapted-metric-choice','Integral retained section becomes optimal after a declared metric change',
  [51,56],['metric-attachment-response','retained-splitting-parallel-transfer','compiler-global-retained-choice'],
  'A split integral graded contraction has a unimodular adapted positive integral metric making its retained inclusion the unique optimum; the actual cube realizes this, with changed metric.',
  'Preserve the required physical metric or action while constructing compatible sections; metric replacement alone does not satisfy that receiver.',
  ['chain-optimization-v1.json'],True),
 ('cm11-choice-cocycle-order-five','Actual CM11 fixed-lattice connecting class has exact order five',
  [43,51],['compiler-cm-primitive-field-extension','hermitian-integral-saturation','retained-splitting-parallel-transfer','compiler-global-retained-choice'],
  'On the enlarged actual norm-divisor lattice, an integral retained retraction has a connecting cocycle of exact order5; every invariant positive metric recovers the nonintegral Reynolds retraction.',
  'Relate this explicit coefficient-module extension to a geometric descent complex and test genuine additional curve/divisor producers; do not identify lattice action with Chow descent.',
  ['cm11-metric-chain-v1.json'],False),
 ('cm11-equivariant-chain-denominator','Free CM11 coefficient homology still has no integral equivariant section',
  [43,51],['compiler-cm-primitive-field-extension','hermitian-integral-saturation','retained-splitting-parallel-transfer'],
  'The actual two-term F-I complex has free H0,H1 of rank5 and an integral nonequivariant contraction, but fixed-to-coinvariant Smith invariants5^5 prevent an integral equivariant section. The exact metric optimum is rational with denominator5.',
  'Supply a geometric or Chow chain realization and compare additional arithmetic coefficient lattices without losing the marked action.',
  ['cm11-metric-chain-v1.json','chain-examples/cm11-cyclic-output-v1.json'],True),
 ('actual-signed-cm11-metric-projectors','Actual signed CM11 curve projectors retain distinct nonorthogonal choices',
  [43,51],['compiler-cm-primitive-field-extension','hermitian-integral-saturation','retained-splitting-parallel-transfer'],
  'Two actual signed curve choices give integral rank-one projectors with explicit unipotent parallel transport, nonzero Rosati-adjoint defects and Galois cocycles. Their averages have denominator5; their separate retained quotients have minimum section energies1/9 and1/141 versus signed energy5.',
  'Construct integral descended correspondences or prove an obstruction in an actual geometric receiver beyond the checked divisor action and generated norm-curve lattice.',
  ['signed-projector-metric-v1.json'],False),
 ('orthogonal-remainder-formal-kernel','Lean verifies the orthogonal-remainder uniqueness kernel',
  [56],['metric-attachment-response','retained-splitting-parallel-transfer'],
  'Lean kernel-checks orthogonal squared-norm decomposition, minimality and uniqueness in a real inner-product space. Concrete lattice and geometry inputs are not formalized by this kernel.',
  'Use the kernel where stable; independently justify the concrete matrix metric, affine feasible space and realized receiver.',
  ['lean-quadratic-minimum-v1.log'],False)]
records=[]
for ident,title,tests,parents,statement,residual,files,callable_ in specs:
    r=dict(base,id='t388-'+ident,title=title,test_ordinals=tests,parents=parents,statement=statement,
        remaining_operand=residual,evidence=[pin(D+x)for x in files]+[proof],
        callable_services=['t388-optimal-graded-chain-section']if callable_ else[],
        source_application_results=[])
    if ident=='orthogonal-remainder-formal-kernel':
        r['evidence'].append(pin('env-lean/EnvLean/Theory388QuadraticMinimum.lean'))
        r['authority_class']='candidate-formally-verified-abstract-kernel-only'
    if ident=='optimal-graded-chain-section':
        r['source_application_results']=[dict(paper='2609.34751',mechanism='Constrained positive quadratic Schur minimum and full remainder',
            source=pin(D+'source-mechanism-read-v1.json'),receiver='Graded chain sections with exact full affine constraints',
            changed_execution=pin(D+'chain-optimization-v1.json'),native_composable=False,
            authority='Independently reconstructed finite algebra; no PDE transport',automatic_promotions=0)]
    records.append(r)
put('metric-candidate-records-v1.json',dict(schema='Theory388MetricCandidateRecords-v1',automatic_promotions=0,independent_review_required=True,records=records))
service=dict(id='t388-optimal-graded-chain-section',name='Exact optimal graded chain section',
    input_schema='ChainSectionOptimizationInput-v1',output_schema='ChainSectionOptimizationResult-v1',
    implementation=pin(D+'chain_optimum_service_v1.py'),arguments=['--input','{input}'],
    command='python3 apoly/checked_source_service_qualified.py execute t388-optimal-graded-chain-section --input PATH.json',
    dependencies=[pin(p)for p in ['campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh','campaign-code/theory387/root/metric_profile_service_v1.py']],
    environment='sage',environment_requirements=[],max_input_bytes=4000000,timeout_seconds=200,
    positive_example=pin(D+'chain-examples/small-positive-v1.json'),changed_example=pin(D+'chain-examples/stage3-global-input-v1.json'),
    hostile_example=pin(D+'chain-examples/hostile-contraction-v1.json'),evidence=[proof,pin(D+'chain-examples/local-validation-v1.json')],
    guards=['1<=target<source<=64; degrees0..16; 1..256 graded correction variables; exact rational SPD graded metric and supplied contraction required.',
        'Objective is weighted trace; no Loewner minimum, integral/equivariant/geometric realization follows.'],
    source_mechanisms=['september-0296-2609.34751-incidence-schur-guard'],capability='checked-instance',
    authority='Candidate parameterized checker; independent review and root admission required.',native_composable=False,native_source_port=False,automatic_promotions=0)
put('metric-service-proposals-v1.json',dict(schema='Theory388MetricServiceProposals-v1',automatic_promotions=0,root_adjudicated=False,services=[service]))
files=[p for p in HERE.rglob('*')if p.is_file()and p.name not in ['metric-packet-freeze-v1.json']and'__pycache__'not in p.parts]
put('metric-packet-freeze-v1.json',dict(schema='Theory388MetricPacketFreeze-v1',automatic_promotions=0,
    candidate_records=pin(D+'metric-candidate-records-v1.json'),service_proposal=pin(D+'metric-service-proposals-v1.json'),
    evidence=[pin(str(p.relative_to(R)))for p in sorted(files)],
    formal_kernel=pin('env-lean/EnvLean/Theory388QuadraticMinimum.lean'),
    root_mathematical_admission_pending=True))
print(json.dumps(dict(candidate_records=len(records),service_proposals=1,automatic_promotions=0)))
