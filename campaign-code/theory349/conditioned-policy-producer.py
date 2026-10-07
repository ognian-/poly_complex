"""Fresh bounded local evaluator. Writes only the four assigned advisory files."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import platform
import re
import sys

ROOT = Path('/home/ogi-agent/github/poly_complex')
sys.path.insert(0, str(ROOT/'apoly'))
import theory349_integral as integral
import theory349_geometry as geometry
import theory349_hermitian as hermitian
import theory349_ricci as ricci

MODULES = {'integral': integral, 'geometry': geometry, 'hermitian': hermitian, 'ricci': ricci}
FAMILIES = {'integral': 'retained-cubical-period-lifting',
            'geometry': 'smooth-quadric-and-degeneration',
            'hermitian': 'finite-field-Hermitian-divisor-lattice',
            'ricci': 'actual-product-Ricci-period-and-spectrum'}


def enc(value):
    return integral.encode(value)


def canonical(value):
    return json.dumps(enc(value), sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def file_pin(path):
    return {'path': path, 'sha256': sha256((ROOT/path).read_bytes()).hexdigest()}


def finish(data):
    data['digest'] = digest(data)
    return data


def clean_nominal(value):
    # Campaign/work labels have no feature role. Preserve the mathematical sort.
    return re.sub(r'Theory\d+', '', value)


def field_type(value):
    if isinstance(value, Fraction): return 'exact-rational'
    return type(value).__name__


def field_features(packet):
    excluded = {'schema', 'input_sort', 'mode', 'automatic_promotions'}
    return frozenset((key, field_type(value)) for key, value in packet.items() if key not in excluded)


def summary(family, result):
    if family == 'integral':
        native = result['construction']
        if 'actual_norm' in native:
            primitive = {address:Fraction(value) for address,value in native['coboundary_primitive']}
            coboundary = {address:Fraction(value) for address,value in native['literal_coboundary']}
            input_cochain = {address:Fraction(value) for address,value in native['input_cochain']}
            return {key: native[key] for key in ('receiver', 'actual_norm', 'universal_bound',
                    'retained_four_cells', 'noncanonical_choice', 'natural_section_claimed',
                    'sharp_unrestricted_norm_claimed', 'automatic_promotions')} | {
                'output_sort':result['output_sort'], 'mode':result['mode'],
                'period_count': len(native['input_periods']),
                'all_period_differences_integral': all(Fraction(v).denominator == 1 for _,v in native['integral_period_difference']),
                'literal_coboundary_matches': integral.arithmetic_delta(2, primitive) == coboundary,
                'entered_completed_defect_entries':len(integral.old.delta(3,input_cochain,integral.old.COMPLETED)),
                'exact_universal_norm_still_open': True}
        return {key: native[key] for key in ('root', 'exact_distance', 'exact_universal_norm_claimed', 'automatic_promotions')} | {
            'output_sort':result['output_sort'],'mode':result['mode'],
            'period_count': len(native['periods']), 'lower_certificate': native['lower_certificate']}
    if family == 'geometry':
        construction = result['construction']
        return {key: result[key] for key in ('output_sort', 'mode', 'classes', 'compiled_cycle', 'automatic_promotions')} | {
            'construction_kind': result['mode'],
            'literal_boundary': construction.get('literal_boundary'),
            'simplex_count': construction.get('simplex_count'),
            'boundary_class': construction.get('boundary_class'),
            'central_line_multiplicity': construction.get('central_line_multiplicity'),
            'smooth_fibre_difference_nonzero': construction.get('smooth_fibre_difference_nonzero'),
            'deck_action': construction.get('deck_action'),
            'construction_residuals': [v for k,v in construction.items() if 'debt' in k or 'not_' in k or 'emitted' in k]}
    if family == 'hermitian':
        inner = result['result']
        details = {}
        for key in ('full_comparison', 'p_adic_minimal_receiver', 'complex_Fermat_adapter',
                    'integral_etale_torsion_claim', 'geometric_relation_kind',
                    'singular_bounding_chain_over_C_supplied', 'status', 'full_class_coordinates',
                    'actual_principal_divisor', 'complex_singular_chain_supplied',
                    'entire_integral_line_relation_kernel_generated', 'determinant',
                    'rank', 'hyperplane_plus_primitive_direct_sum_index'):
            if key in inner: details[key] = inner[key]
        if 'lattice' in inner:
            details['lattice'] = {k:inner['lattice'][k] for k in ('marked_line_ids','basis_gram','nonzero_Gram_Smith_factors')}
        return {key: result[key] for key in ('output_sort', 'mode', 'authority', 'automatic_promotions')} | {'mathematical_summary': details}
    return {key: result[key] for key in ('output_sort', 'mode', 'selected_mode', 'integral_period',
            'standing_hard_gate_discharged', 'automatic_promotions')} | {
        'cohomology': result['cohomology'], 'collapse': result['collapse'],
        'selected_positive_response': result.get('selected_positive_response'),
        'finite_response_summary': ({k:v for k,v in result['finite_response'].items() if k != 'terms'}
            if 'finite_response' in result else None)}


baseline = json.loads((ROOT/'theory349-baseline.json').read_text())
blind = json.loads((ROOT/'theory349-blind-halo.json').read_text())
client_ids = [c['client_id'] for c in blind['clients']]
specs = {name:json.loads((ROOT/f'benchmark-clients/{name}-v31.json').read_text()) for name in client_ids}
core_paths = ['AGENTS.md','benchmark-halo-protocol.md','atlas-trajectory-synthesis-protocol.md',
              'theory349-baseline.json','theory349-blind-halo.json','theory349-scope.md',
              'theory349-integral.md','theory349-geometry.md','theory349-hermitian.md','theory349-ricci.md',
              'theory349-source-packet.json'] + [f'apoly/theory349_{name}.py' for name in MODULES]
imported_paths = sorted({str(Path(m.__file__).resolve().relative_to(ROOT)) for m in list(sys.modules.values())
                        if getattr(m, '__file__', None) and str(Path(m.__file__).resolve()).startswith(str(ROOT/'apoly')+'/')})
pins_before = [file_pin(path) for path in sorted(set(core_paths + imported_paths))]
baseline_pins = {entry['path']:entry['sha256'] for entry in baseline['pins']}
versions = {'repository_commit':baseline['commit'],
            'atlas': {'path':baseline['data']['atlas'], 'sha256':baseline_pins[baseline['data']['atlas']]},
            'grammar': {'path':baseline['data']['grammar'], 'sha256':baseline_pins[baseline['data']['grammar']]},
            'coordinates': {'path':baseline['data']['coordinates'], 'sha256':baseline_pins[baseline['data']['coordinates']]},
            'benchmark_manifest':file_pin('benchmark-clients/manifest-v31.json'),
            'blind_packet_digest':blind['digest'], 'local_environment_digest':digest(pins_before),
            'frontier_code_proof_pins': pins_before, 'source_pins':baseline['sources'],
            'python':platform.python_version(), 'local_backend':'stdlib local receive_packet; unactivated service not invoked',
            'atlas_scope':'frozen Theory348 baseline plus the four observed local Theory349 modules; no general atlas route search'}

episodes = []


def episode(family, packet, expected='accepted', role='positive', residual=None, label=None):
    episodes.append({'family':family, 'packet':deepcopy(packet), 'expected':expected,
                     'role':role, 'residual':residual, 'label':label or packet.get('mode')})


for family, module in MODULES.items():
    for mode in module.MODES:
        role = 'separator' if family == 'ricci' and mode == 'remaining-time-hostile' else 'positive'
        episode(family, module.fixture(mode), role=role)

# Positive and useful-partial inputs remain executable; no unexamined route is a negative label.
p = integral.fixture()
polynomial = {}
for address in range(324):
    point,axes=integral.old.decode_cell(3,address)
    if axes == (1,2,3) and point[0]: polynomial[address]=Fraction(point[0],5)
p['cochain'] = integral.cochain_rows(polynomial)
episode('integral', p, role='useful-partial', residual={'op':'missing-completed-cocycle-adapter',
        'native_receiver':'retained signed cubical skeleton', 'completed_defect_retained':True}, label='retained-polynomial-completion-debt')
episode('geometry', geometry.fixture('fixed-quadric-chain', ['1/2','-2/3']), role='useful-partial',
        residual={'op':'missing-filtered-period-square','effectivity':False,'complete_native_rank':2}, label='signed-rational-full-quadric-class')
p = hermitian.fixture('line-relation-compiler'); p['relation'] = [1]+[0]*26
episode('hermitian', p, role='separator', residual={'op':'nonzero-native-class','requires':'zero full class before principal divisor'}, label='nonzero-line-class-obstruction')
p = ricci.fixture('integral-period-scale'); p['cycle_coefficients'] = [1,0]
episode('ricci', p, role='useful-partial', residual={'op':'unbounded-global-fibre-period','required':'fixed bounded cycle confined to local-limit chart'}, label='global-fibre-excluded-from-local-exact-limit')

mutations = {
 'integral': [('receiver',integral.old.COMPLETED,'receiver'),('root',True,'exact-type'),
              ('cochain',[[0,0.5]],'coefficient'),('cochain',[[324,'1']],'native-address')],
 'geometry': [('coefficient','F4','coefficient'),('prism_coefficients',[1,1,-1],'orientation'),
              ('central_multiplicity',1,'scheme-multiplicity'),('receiver','standing octic','receiver'),
              ('target_class',[1.0,-1],'coefficient-exactness')],
 'hermitian': [('field','C','coefficient-field'),('comparison','complex Hodge H2','comparison-receiver'),
              ('grading','untwisted H2','grading'),('orientation','point-count diagonal','intersection-orientation'),
              ('automatic_promotions',1,'authority')],
 'ricci': [('cycle_coefficients',['1/2',0],'integrality'),('scale_recipe','tau','scale-gap'),
           ('collapse_carrier','base torus deRham alone','vertical-harmonic-carrier'),
           ('domain','finite matrix domain','maximal-domain'),('trace','finite probability trace','trace')]
}
for family, changes in mutations.items():
    for key, value, axis in changes:
        p=MODULES[family].fixture(); p[key]=value
        episode(family,p,expected='rejected',role='hostile',
                residual={'op':'guard-mismatch','axis':axis,'field':key}, label=f'hostile-{axis}')

prototypes = {family:module.fixture() for family,module in MODULES.items()}
signatures = {family:clean_nominal(packet['schema']) for family,packet in prototypes.items()}
structural = {family:field_features(packet) for family,packet in prototypes.items()}


def rank(policy, packet):
    if policy == 'direct-signature':
        signature=clean_nominal(packet.get('schema',''))
        selected=[f for f in MODULES if signatures[f] == signature]
        return selected
    features=field_features(packet)
    # Structural exact field types only. There are no work IDs, results or benchmark verdict features.
    scores={f:Fraction(len(features&target), len(features|target)) for f,target in structural.items()}
    best=max(scores.values())
    return sorted([f for f,v in scores.items() if v == best])


def call(family, packet):
    try:
        out=MODULES[family].receive_packet(deepcopy(packet))
        result=out.get('analysis',{}).get('result',out)
        assert out.get('accepted') is True
        assert out['analysis']['input'] == packet
        assert result.get('output_sort') == MODULES[family].OUTPUT_SORT
        assert type(out.get('automatic_promotions')) is int and out['automatic_promotions'] == 0
        assert type(result.get('automatic_promotions')) is int and result['automatic_promotions'] == 0
        assert json.loads(json.dumps(out,sort_keys=True)) == out
        return {'status':'accepted','declared_output_sort':MODULES[family].OUTPUT_SORT,
                'observed_output_sort':result.get('output_sort'),
                'envelope':'accepted analysis envelope',
                'native_json_roundtrip':True,'declared_observed_output_sort_equal':True,
                'result_sha256':digest(result), 'summary':enc(summary(family,result))}
    except (ValueError,TypeError,ArithmeticError) as error:
        return {'status':'rejected','exception_class':type(error).__name__,'exact_guard_message':str(error)}


baseline_results={}
trajectories=[]
outcomes_by_episode={}
for policy in ('direct-signature','typed-overlap'):
    runs=[]
    for index, ep in enumerate(episodes):
        ranked=rank(policy,ep['packet'])
        selected=ranked[0] if len(ranked)==1 else None
        receipt=call(selected,ep['packet']) if selected is not None else {'status':'abstained','reason':'missing or tied exact signature'}
        run={'episode_index':index,'selected_family':selected,'ranked_tie':ranked,
             'checker_calls':int(selected is not None),'correct_receiver':selected == ep['family'],
             'expected_guard_outcome':receipt['status'] == ep['expected'], 'checker_receipt':receipt}
        runs.append(run)
        if policy=='direct-signature':
            outcomes_by_episode[index]=receipt
            source=clean_nominal(MODULES[ep['family']].INPUT_SORT)
            target=clean_nominal(MODULES[ep['family']].OUTPUT_SORT)
            residual=ep['residual'] or ({'op':'bounded-native-success','standing-discharge':False} if ep['expected']=='accepted' else {'op':'guard-rejection'})
            packet=enc(ep['packet'])
            before={'source':source,'target':target,'packet':packet,'versions':versions['local_environment_digest'],
                    'checker_budget':1,'residual':residual}
            after={'before_sha256':digest(before),'receipt':receipt,'remaining_checker_budget':0}
            terminal=('invalid' if receipt['status']=='rejected' else
                      'separator' if ep['role']=='separator' else
                      'useful-partial' if ep['role']=='useful-partial' else 'validated')
            trajectory={'schema':'AtlasTrajectory-v1','trajectory_id':f'theory349-local-{index:02d}',
                'campaign':'Theory349','frozen_commit':baseline['commit'], 'version_pins':versions,
                'origin_class':('hostile-native-guard' if ep['role']=='hostile' else
                    'source-selected-and-locally-reconstructed' if ep['family'] in ('hermitian','ricci') else
                    'native-internal-construction'),
                'mathematical_family':FAMILIES[ep['family']], 'companion_group':FAMILIES[ep['family']],
                'source_interface':source,'target_interface':target,
                'initial_visible_slice':versions['atlas_scope'],
                'construction_ast':{'op':'receive-native-packet','receiver_family':FAMILIES[ep['family']],
                    'input_packet':packet}, 'dependency_partial_order':[['select-typed-receiver','receive-native-packet']],
                'steps':[{'action':'select-typed-receiver','substitution':{'family':FAMILIES[ep['family']]},
                    'before_state_sha256':digest(before),'after_state_sha256':digest(before),
                    'checker_calls':0}, {'action':'receive-native-packet','before_state_sha256':digest(before),
                    'after_state_sha256':digest(after),'guards':residual,'residual_ast':residual,
                    'checker_request':{'entrypoint':'receive_packet','family':FAMILIES[ep['family']]},
                    'checker_result':receipt,'checker_calls':1}],
                'terminal_class':terminal,'authority_before':'proposal',
                'authority_after':'local-execution-and-guard-checked advisory; root adjudication required',
                'benchmark_discharge':False,'automatic_promotions':0,
                'hostile_witness':packet if ep['role']=='hostile' else None,
                'reopening_conditions': ('supply the native receiver and retain the named guard' if receipt['status']=='rejected'
                    else 'supply the named missing adapter or certificate on this same receiver'),
                'flags':{'blind':False,'retrieval':False,'model':None,'learned_score':False,
                    'decoding_checker_budget':1,'manual_decision':'fresh advisory review; root promotion decision pending'},
                'feature_record':{'nominal_input_sort':clean_nominal(ep['packet']['schema']),
                    'typed_fields':sorted([list(v) for v in field_features(ep['packet'])])}}
            # Version pins are shared globally; records reference their frozen digest to stay compact.
            trajectory['version_pins']={'shared_versions_sha256':digest(versions)}
            trajectory['canonical_digest']=digest({k:v for k,v in trajectory.items() if k not in ('trajectory_id','campaign','frozen_commit','flags','canonical_digest')})
            trajectories.append(trajectory)
    hostile=[r for r,e in zip(runs,episodes) if e['role']=='hostile']
    accepted=[r for r,e in zip(runs,episodes) if e['expected']=='accepted']
    baseline_results[policy]={'checker_budget_per_episode':1,'total_checker_calls':sum(r['checker_calls'] for r in runs),
        'top1_receiver_recovery':{'numerator':sum(r['correct_receiver'] for r in runs),'denominator':len(runs)},
        'native_route_recovery':{'numerator':sum(r['checker_receipt']['status']=='accepted' and r['correct_receiver'] for r in accepted),'denominator':len(accepted)},
        'hostile_abstention_after_exact_guard':{'numerator':sum(r['checker_receipt']['status']=='rejected' for r in hostile),'denominator':len(hostile)},
        'guard_retention':{'numerator':sum(r['expected_guard_outcome'] for r in runs),'denominator':len(runs)},
        'all_receiver_choices_correct':all(r['correct_receiver'] for r in runs),
        'all_expected_outcomes':all(r['expected_guard_outcome'] for r in runs),
        'checker_calls_to_first_useful_native_result':1,
        'learned_policy':False,'runs':runs}

assert all(v['all_receiver_choices_correct'] and v['all_expected_outcomes'] for v in baseline_results.values())
for index in range(len(episodes)):
    assert baseline_results['direct-signature']['runs'][index]['checker_receipt'] == baseline_results['typed-overlap']['runs'][index]['checker_receipt']

# Replay every admitted and hostile packet once more, using its native receiver.
replay=[]
for index,ep in enumerate(episodes):
    repeated=call(ep['family'],ep['packet'])
    replay.append({'episode_index':index,'receipt_identical':repeated==outcomes_by_episode[index]})
assert all(row['receipt_identical'] for row in replay)

# Bounded same-object review of the actual quadric compiler, not a hard-gate promotion.
quadric_targets=[['1','0'],['0','1'],['1','-1'],['1/2','-2/3']]
quadric_probe=[]
for coordinates in quadric_targets:
    receipt=geometry.receive_packet(geometry.fixture('fixed-quadric-chain',coordinates))
    r=receipt['analysis']['result']; c=r['compiled_cycle']; cls=r['classes']
    assert c['full_pairings']==list(reversed(coordinates))
    assert len(c['signed_algebraic_cycle'])==2 and cls['full_H2_and_CH1_rank']==2
    assert cls['Gram_determinant']==-1 and r['construction']['literal_boundary']=='C - L1 - L2'
    quadric_probe.append({'coordinates':coordinates,'signed_cycle':c['signed_algebraic_cycle'],
        'full_pairings':c['full_pairings'],'effective':c['effective'],
        'full_comparison_rank':2,'result_sha256':digest(r),
        'named_filtered_period_square_supplied':False})

domain_mismatch = {
 'classical-hodge': {
    'integral':['retained cubical skeleton is not a named smooth projective complex variety','periods mod Z are not a Chow-to-Q-Hodge filtered-period comparison','no algebraic cycle map or global target-span certificate'],
    'geometry':['same-object algebraic cycle/cellular comparison is available only for the named rank2 smooth quadric','no named filtered-period square with filtration, proper-push/flat-pull variance and Q-coefficient transport','branched total-family primitive bounding relation cannot replace the nonzero smooth-fibre difference'],
    'hermitian':['F4 receiver differs from complex projective Hodge receiver','Q_l(1), l=3 comparison is not Q-Hodge filtered-period comparison','integral numerical divisor saturation is not a characteristic-zero cycle adapter'],
    'ricci':['actual P1×E integral cohomology and L2 spectrum do not emit a Chow-to-filtered-period cycle map','finite logdet response is not global rational-cycle target coverage','bounded local periods require cycle confinement and scale gap; global fibre fails these hypotheses']},
 'categorical-kahler': {
    'integral':['retained top-period quotient lacks native categorical Kahler carrier/arrows','noncanonical root and circle choices do not supply naturality/coherence'],
    'geometry':['actual quadric schemes and incidence maps lack the conjecture categorical receiver','geometric map existence alone gives no named off-diagonal identity, same-object categorical comparison or nonlinear moment relation'],
    'hermitian':['F4 divisor lattice is not the categorical Kahler real/complex coefficient receiver','geometric divisor relation does not supply indexed response or nonlinear natural correspondence'],
    'ricci':['actual product Hodge carrier is not a supplied categorical Kahler carrier','finite positive-mode logdet response has no off-diagonal matrix or conjecture arrow','tau convexity and inverse-time concavity retain parameter/domain/trace guards; no categorical transport']},
 'discrete-lie': {family:['no named lattice action/building/boundary receiver','no measurable equivariant map, action-and-augmentation chain comparison, panel/opposition gluing, or rigidity field/lattice certificate'] for family in MODULES},
 'condensed-perfectoid': {family:['no named solid/condensed ring, completed tensor or perfectoid tower/site','no effective descent, topology-preserving base change, tensor/limit exchange or tower realization'] for family in MODULES}
}

client_records=[]
for name in client_ids:
    spec=specs[name]; old=next(c for c in blind['clients'] if c['client_id']==name)
    current_pin=file_pin(f'benchmark-clients/{name}-v31.json')
    assert current_pin['sha256']==old['spec_file_sha256']
    assert spec['digest']==old['spec_digest']
    obligations=[]
    for obligation in spec['hard_obligations']:
        residual=next(v['ast'] for v in spec['normalized_residuals'] if v['obligation_id']==obligation['id'])
        comparisons=[]
        for family,module in MODULES.items():
            comparisons.append({'family':FAMILIES[family],'declared_output_sort':module.OUTPUT_SORT,
                'expected_output_sort':obligation['expected_type'],
                'exact_output_sort_match':module.OUTPUT_SORT==obligation['expected_type'],
                'receiver_coefficient_domain_mismatches':domain_mismatch[name][family],
                'named_receiver_local_discharge_certificate':False})
        assert not any(c['exact_output_sort_match'] for c in comparisons)
        obligations.append({'obligation_id':obligation['id'],'discharge_test':obligation['discharge_test'],
            'expected_native_output':obligation['expected_type'],'blind_status':'unchanged-open',
            'conditioned_status':'unchanged-open','residual_before':residual,'residual_after':residual,
            'comparisons':comparisons,'hard_discharge':False,
            'reopening_condition':old['gates'][next(i for i,o in enumerate(old['gates']) if o['obligation_id']==obligation['id'])]['reopening_condition']})
    receipt={'schema':'ConditionedNoChangeReceipt-v1','client_id':name,'spec_version':31,
        'spec_digest_before':spec['digest'],'spec_digest_after':spec['digest'],
        'spec_file_sha256_before':old['spec_file_sha256'],'spec_file_sha256_after':current_pin['sha256'],
        'residual_digest_before':old['no_change_receipt']['residual_digest_before'],
        'residual_digest_after':old['no_change_receipt']['residual_digest_after'],
        'hard_gate_count':len(obligations),'hard_discharges':0,'automatic_promotions':0,
        'status':'unchanged-open',
        'reason':('bounded native rank2 quadric component added; no exact standing filtered-period/cycle comparison certificate' if name=='classical-hodge'
                  else 'new outputs do not meet the named receiver, required output or discharge certificate'),
        'changed_standing_inputs':[],'reopening_condition':spec['reopening_policy']}
    finish(receipt)
    client_records.append({'client_id':name,'spec_path':current_pin['path'],'spec_file_sha256':current_pin['sha256'],
        'spec_digest':spec['digest'],'spec_version':31,'native_receiver_guards':spec['type_guards'],
        'component_observation':('full native quadric class compiler; restricted component only' if name=='classical-hodge' else None),
        'hard_obligations':obligations,'no_change_receipt':receipt})

pins_after=[file_pin(entry['path']) for entry in pins_before]
assert pins_after==pins_before, 'dependency changed during frozen local calls; rerun required'
family_counts=Counter(ep['family'] for ep in episodes)
terminal_counts=Counter(t['terminal_class'] for t in trajectories)
policy=finish({'schema':'Theory349VerifierConstrainedPolicyLane-v1','role':'fresh bounded symbolic-baseline and native-guard evaluator',
    'authority':'advisory exact local execution receipts; no learned or atlas authority',
    'automatic_promotions':0,'version_pins':versions,
    'execution':{'raw_episode_count':len(episodes),'native_companion_modes':sum(len(m.MODES) for m in MODULES.values()),
        'hostile_guard_cases':sum(ep['role']=='hostile' for ep in episodes),
        'useful_partial_cases':sum(ep['role']=='useful-partial' for ep in episodes),
        'accepted_separator_cases':sum(ep['role']=='separator' for ep in episodes),
        'comparison_checker_calls':sum(v['total_checker_calls'] for v in baseline_results.values()),
        'deterministic_replay_checker_calls':len(replay),'extra_quadric_sentinel_calls':len(quadric_probe),
        'actual_receive_packet_calls':sum(v['total_checker_calls'] for v in baseline_results.values())+len(replay)+len(quadric_probe),
        'PENDING_service_invoked':False,'weights_or_large_artifacts_created':False},
    'symbolic_baseline_definitions':{
        'direct-signature':{'proposal_rule':'compare supplied packet.schema with each prototype.schema after deleting Theory followed by digits; require one unique exact nominal match',
            'selection_features':'mathematical nominal input sort only',
            'ties_or_missing':'abstain before receiver execution'},
        'typed-overlap':{'proposal_rule':'Jaccard overlap of (field name, literal Python type) sets against each native fixture; select the unique maximum',
            'excluded_field_names':['schema','input_sort','mode','automatic_promotions'],
            'score_formula':'|fields(packet) intersection fields(prototype)| / |fields(packet) union fields(prototype)|',
            'tie_rule':'abstain; alphabetical ordering is for serialization only'},
        'execution_rule':'one actual selected local receive_packet call per packet and policy; preserve rejection messages and canonical result digests',
        'prototype_pins':'four module/proof hashes in the shared version_pins',
        'selector_source':Path(__file__).read_text()[Path(__file__).read_text().index('def rank(policy, packet):'):Path(__file__).read_text().index('\n\ndef call(family, packet):')],
        'evaluator_script_sha256':sha256(Path(__file__).read_bytes()).hexdigest()},
    'baselines':baseline_results,'deterministic_replay':{'all_receipts_identical':True,'cases':replay},
    'chronological_feedback':[{'sequence':1,'event':'initial unbound local API observation',
        'observed':'all13 initial companion calls returned native results; integral alone returned a bare exact Python construction with no output_sort or accepted envelope',
        'authority':'tool-transcript observation; not version-pinned final evidence',
        'initial_integral_code_sha256':None,'initial_companion_receive_packet_calls':13,
        'inference':'the bare exact fixture/output did not establish JSON-native shared service transport',
        'service_call_attempted':False,'mathematical_failure_claimed':False},
       {'sequence':2,'event':'author corrected native integral transport',
        'observed':'final fixture uses literal address/rational-string rows; receive_packet returns accepted analysis.input and analysis.result.output_sort/mode/construction envelope',
        'final_code_sha256':next(p['sha256'] for p in pins_before if p['path']=='apoly/theory349_integral.py'),
        'evidence_pin':file_pin('theory349-integral-evidence.json'),
        'final_reexecution':'all final suite calls, equal-budget comparisons and deterministic replay use the corrected API',
        'mathematical_receiver_and_ingress_bound_changed':False}],
    'canonical_trajectories':trajectories,
    'canonicalization':{'alpha_renaming':'not present in this literal receiver suite',
        'global_addresses':'native mathematical cell/line IDs retained; campaign/work provenance excluded from feature records',
        'serialization':'canonical sorted JSON; exact rationals; ordered simplices and orientation retained',
        'commuting_action_orders':'no unproved action-order quotient used',
        'raw_records':len(episodes),'canonical_records':len(trajectories),'action_steps':2*len(trajectories),
        'companion_quotient_families':4,'family_packet_counts':{FAMILIES[k]:v for k,v in family_counts.items()},
        'terminal_class_counts':dict(terminal_counts),'family_receipts_not_independent_samples':True},
    'effective_sample_size':{'raw_packets':len(episodes),'native_mathematical_families':4,
        'family_weighted_ESS_upper_bound':4,'independent_campaigns':1,'campaign_cluster_ESS_upper_bound':1,
        'conservative_training_ESS':1,'reason':'companion modes/guards are clustered within four mathematical constructions in one campaign; no source-independent extra samples claimed'},
    'leakage_audit':{'features':['campaign-stripped nominal mathematical input sort','field name and literal Python type'],
        'excluded':['campaign IDs','work IDs','filenames','successor prose','checker outcomes','benchmark verdicts','source titles','authority labels'],
        'holdout_exclusion_unit':'whole mathematical family and whole campaign, if future training is authorized',
        'feature_records_checked_for_Theory_or_work_labels':all(not re.search(r'Theory\d+|work-\d+',canonical(t['feature_record'])) for t in trajectories),
        'post_blind_conditioning_disclosed':True,'manual_features_do_not_contain_expected_labels':True,
        'mode_companions_same_training_family':True,'full_independence_audit':'not established outside this one frozen campaign'},
    'holdouts':{'temporal':{'run':False,'reason':'one conditioned campaign; no frozen trained policy or rolling cross-campaign split supplied'},
        'whole_lineage':{'run':False,'reason':'four locally constructed families are not a training/holdout corpus; no learned model evaluated'},
        'masked_routes':{'run':False,'reason':'evaluation is native receiver selection and exact guard rejection; no hidden atlas route claimed'}},
    'readiness_gate':{'deterministic_local_replay_passes':True,'local_feature_leakage_check_passes':True,
        'genuine_temporal_or_lineage_learned_gain':False,'calibration_established':False,
        'sufficient_independent_samples':False,'root_manual_training_adjudication_completed':False,
        'supervised_training_run':False,'return_conditioned_training':'closed','reinforcement_training':'closed',
        'learned_gain_claimed':False,'next_input':'versioned root adjudication plus independent temporal/whole-family corpus, stable typed masks and equal-budget learned evaluation'},
    'final_publication_binding':{'status':'awaits root final runtime/adjudication digest binding','automatic_promotions':0}})

halo=finish({'schema':'Theory349ConditionedBenchmarkHaloAdvisory-v1','role':'fresh bounded conditioned sentinel',
    'authority':'advisory local-output and receiver-guard comparison; root alone adjudicates',
    'automatic_promotions':0,'baseline_commit':baseline['commit'],'version_pins':versions,
    'blind_packet':{'path':'theory349-blind-halo.json','digest':blind['digest'],'file_sha256':file_pin('theory349-blind-halo.json')['sha256']},
    'local_output_receipts':[{'episode_index':i,'family':FAMILIES[ep['family']], 'label':ep['label'],
        'checker_receipt':outcomes_by_episode[i]} for i,ep in enumerate(episodes) if ep['expected']=='accepted'],
    'clients':client_records,
    'trigger_review':{'exact_same_receiver_hard_output_triggers':0,'deep_attacks_run':0,
        'bounded_component_trigger':{'client':'classical-hodge','family':FAMILIES['geometry'],
            'native_input':'marked full rank2 rational cellular class of the named smooth Segre quadric',
            'produced':'literal signed algebraic ruling cycles with complete native class comparison',
            'remaining':'named Chow-to-filtered-period commutative square, filtration and variance guards; global target receiver not generalized',
            'hard_gates_discharged':0,'authority':'bounded native component; advisory conditioned observation'},
        'quadric_receiver_local_probes':quadric_probe,
        'false_trigger_controls':['finite-field cycle span cannot be cast into complex Hodge receiver',
            'Ricci finite determinant response cannot be cast into categorical off-diagonal response',
            'signed cubical primitive cannot be cast into equivariant building chain map',
            'finite unimodularity cannot be cast into condensed completed-tensor descent']},
    'summary':{'standing_clients':4,'standing_hard_gates':15,'unchanged_open':15,'hard_discharges':0,
        'no_change_specification_receipts':4,'conditioned_native_families':4,'same_object_partial_components':1,
        'automatic_promotions':0},
    'bounds':{'local_receiver_calls':'all declared companion modes plus explicit hostile/partial suite',
        'standing_comparisons':'four new family declarations against all15 v31 exact expected outputs and receiver guards',
        'no_general_atlas_route_search':True,'no_global_absence_or_impossibility_claim':True,
        'missing_producer_reopening':'a coefficient/domain-correct exact native output and named discharge certificate on the standing receiver'},
    'policy_artifact':{'path':'theory349-policy-lane.json','digest':policy['digest']},
    'final_publication_binding':{'status':'awaits root final runtime/adjudication digest binding','automatic_promotions':0}})

(ROOT/'theory349-policy-lane.json').write_text(json.dumps(policy,sort_keys=True,indent=2)+'\n')
(ROOT/'theory349-conditioned-halo.json').write_text(json.dumps(halo,sort_keys=True,indent=2)+'\n')
(ROOT/'theory349-policy-lane.md').write_text(f'''# Theory349 — verifier-constrained native trajectory evaluation

This fresh bounded lane actually called the four local `receive_packet` modules.
The frozen versions, exact packets, state hashes, guard results and canonical
construction records are in [the packet](theory349-policy-lane.json).
The unactivated `PENDING` service was never invoked. Automatic promotions are zero.

Both direct-signature and typed-overlap symbolic baselines received one checker
call per episode over the same {len(episodes)} packets. Each recovered every
native receiver, accepted all {sum(ep['expected']=='accepted' for ep in episodes)} valid native packets, and rejected all
{sum(ep['role']=='hostile' for ep in episodes)} explicit hostile mutations. Every packet was separately replayed; all
result digests and exact rejection messages agreed. These are transparent
symbolic baselines; no learned ranking, gain, training or fabricated holdout was used.

The accepted portfolio contains all 13 companion modes, three useful partial
inputs and two separators. The partials retain a cubical completion defect,
a signed rational rank2 quadric class without filtered-period transport, and a
global Ricci fibre excluded from the bounded local-limit argument. Separators
retain the nonzero Hermitian line-class obstruction and remaining-time scale-gap
failure; the sharp radial witness remains a validated bounded construction. A
validated native receipt never discharges a standing benchmark by relabelling.

The {len(trajectories)} canonical records and {2*len(trajectories)} action steps are clustered into four
mathematical families within one campaign. Family-weighted ESS is at most 4;
conservative campaign-independent training ESS is at most 1. Mode/evidence/guard
companions are not independent samples. Features contain only mathematical
nominal sorts after campaign-label removal and literal field types; work IDs,
filenames, benchmark verdicts, outcomes and authority metadata are excluded.

Temporal, whole-lineage and masked-atlas holdouts were not run: no frozen learned
policy or independent train/holdout corpus was supplied. Local deterministic
replay and feature checks pass, but learned gain, calibrated scores, sufficient
independent samples and root training adjudication are absent. Supervised
training was not run; return-conditioned and reinforcement training remain closed.
Root final publication must bind the runtime and mathematical adjudication
digests before these staged advisory records enter any training dataset.
''')
(ROOT/'theory349-conditioned-halo.md').write_text('''# Theory349 — conditioned standing-client sentinel

All 15 v31 standing hard gates remain open. The fresh conditioned packet compares
actual local outputs from all four new mathematical families with every exact
expected output and receiver guard. Four specification/residual digests remain
unchanged; receipts and exact mismatches are in
[the conditioned packet](theory349-conditioned-halo.json). The frozen blind
packet remains a separate earlier record. Automatic promotions are zero.

The sole same-object partial component is classical Hodge on the explicitly
named smooth Segre quadric: complete rank 2 cellular/CH1 comparison and literal
signed rational ruling ideals produce every entered class in that component.
Four actual receiver probes retain negative coefficients, rational denominators
and the integral index 2 hyperplane/primitive warning. A named filtered-period
square, its filtration and variance guards are not supplied. The dedicated
quadric output is not silently recast as any standing hard output; the broader
hard residuals are unchanged. No hard same-receiver output trigger fired and
no deep benchmark attack was justified.

Categorical Kahler receives no conjecture-native arrows, off-diagonal matrix,
same-carrier categorical comparison or nonlinear natural moment relation. The
actual Ricci finite response keeps ordinary Hilbert trace, positive-mode cutoff,
maximal domain, inverse-time parameterization and vertical harmonic sector;
none supplies those categorical certificates. Discrete Lie receives no named
lattice action, measurable building boundary or equivariant/global rigidity
map. Condensed perfectoid receives no solid ring, completed tensor, tower/site,
effective descent or tensor/limit exchange. These clients therefore receive
compact unchanged-open receipts, with no speculative shared adapter promoted.

The retained cubical receiver and its periods moduloZ are distinct from Chow
cycles. Hermitian F4/Q_l(1) geometry is distinct from the complex Q-Hodge
receiver. The branched total-family relation does not kill the nonzero smooth
primitive class. Ricci local exactness retains integral periods, a fixed bounded
confined cycle and the scale gap; its accepted remaining-time hostile has
gap 1 and the nonexact P1 x C limit. All mismatches remain typed in the packet.

This is bounded local-module/sentinel evidence, not an atlas-wide search or
global nonexistence result. Reopen only on a correctly guarded standing-native
output with its named receiver-local certificate, a strict residual reduction
or a precise matching obstruction/source theorem. Root alone decides authority
and appends the final runtime/adjudication digest binding after publication.
''')
print(json.dumps({'episodes':len(episodes),'checker_calls':policy['execution']['actual_receive_packet_calls'],
    'policy_digest':policy['digest'],'halo_digest':halo['digest'],'terminal_classes':dict(terminal_counts)},sort_keys=True))
