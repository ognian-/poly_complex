"""Private candidate: full-history checkpoint -> product -> principal114 power.

These rules do not replace or rename Source, Euler389 or Recorder415 rules.
Their isolated supporting engine is not the current public router union.
"""
from common_v1 import ROOT, D, read, checked, module, pin
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot, require

RAW_TYPES = frozenset({'ReachableRecorderCheckpoint416', 'PrincipalRelation114Seed416'})
INTERFACE = 'Resumed-principal114-power416'
OUTPUT = 'PrincipalPower114_416'
RULE_NAMES = ['reachable-recorder-continuation416', 'resumed-principal114-power416']

def producers():
    r = read(D/'recorder-resume-dependencies-v1.json')
    p = read(D/'principal114-dependencies-v1.json')
    recorder = module(next(x for x in r['dependencies'] if x['path'] == r['entrypoint']), 'theory416_native_recorder_accounted')
    principal = module(next(x for x in p['dependencies'] if x['path'] == p['entrypoint']), 'theory416_native_principal114')
    return recorder, principal

def recorded_product(values):
    request = values[0]
    require(type(request) is dict and request.get('checkpoint') is not None, 'native continuation requires a complete reachable input checkpoint')
    recorder, _ = producers()
    try:
        out = recorder.execute(request)
    except (ValueError, TypeError, KeyError, AssertionError) as exc:
        require(False, str(exc))
    if out['status'] == 'BUDGET_EXHAUSTED':
        return dict(status='budget-stop', value=dict(sort='RecorderContinuationPartial416', partial=out,
            residual='Reachable history-preserving checkpoint retained. Raise local recorder budget and explicitly resubmit; no product certificate.'))
    require(out['status'] == 'PASS' and type(out['value']) is int and out['value'] == request['left']*request['right'], 'actual completed recorder product invariant')
    return dict(status='constructed', value=dict(sort='ResumedIntegerProduct416', product=out['value'],
        request=request, execution=out, automatic_promotions=0,
        authority='Actual seven-rule continuation and both source-history replays executed; not a caller-supplied product certificate.'))

def principal_power(values):
    product, seed = values
    require(type(product) is dict and product.get('sort') == 'ResumedIntegerProduct416', 'executed continuation product required')
    n = product['product']
    require(type(n) is int and n >= 0, 'genuine nonnegative product')
    _, principal = producers()
    try:
        base = principal.construct(seed)
        require(base['status'] == 'CONSTRUCTED', 'actual principal114 seed required, including when the product is zero')
        scaled = dict(seed, divisor_coefficients=[n*x for x in seed['divisor_coefficients']])
        out = principal.construct(scaled)
        require(out['status'] == 'CONSTRUCTED', 'scaled principal114 construction required')
    except (ValueError, TypeError, KeyError, AssertionError) as exc:
        require(False, str(exc))
    for name in ['old_section_factors', 'cofactor_function_factors']:
        a = {f['index']: f['exponent'] for f in base['function'][name]}
        b = {f['index']: f['exponent'] for f in out['function'][name]}
        require(all(b.get(i, 0) == n*a.get(i, 0) for i in set(a)|set(b)), 'exact signed factor power identity')
    require(out['relation_coordinates'] == [n*x for x in base['relation_coordinates']], 'integral relation-coordinate scaling')
    return dict(status='constructed', value=dict(sort=OUTPUT, product=n,
        input_checkpoint=product['request']['checkpoint'], completed_checkpoint=product['execution']['checkpoint'],
        seed_divisor=seed['divisor_coefficients'], scaled_divisor=scaled['divisor_coefficients'],
        rational_function=out['function'], principal_response=out, exact_constructor_calls=2,
        factor_power_identity=True, cost_accounting={k:product['execution'][k] for k in ['initial_validation_source_steps',
            'final_validation_source_steps', 'total_validation_source_steps', 'new_source_instructions',
            'source_transition_probes','speculative_budget_probe_count','total_source_transition_calls','additional_recorder_steps']},
        automatic_promotions=0,
        scope='Actual resumed fixed-table integer product powers an explicitly constructed fixed-fiber rank114 principal relation. No new geometric direction is inferred from scalar multiplication.'))

RULES = (
    Rule(RULE_NAMES[0], ('ReachableRecorderCheckpoint416',), 'ResumedIntegerProduct416', recorded_product, 't416-full-history-recorder-continuation'),
    Rule(RULE_NAMES[1], ('ResumedIntegerProduct416', 'PrincipalRelation114Seed416'), OUTPUT, principal_power, 't416-exact-principal114-power'))
INTERFACES = (InterfaceSpec(INTERFACE, ('ReachableRecorderCheckpoint416', 'PrincipalRelation114Seed416'), OUTPUT,
    (step(RULE_NAMES[1], step(RULE_NAMES[0], slot(0)), slot(1)),), ()),)

def source_pins():
    refs = [pin(__file__), pin(D/'common_v1.py')]
    for family in ['recorder-resume','principal114']:
        path=D/(family+'-dependencies-v1.json')
        refs += [pin(path)] + read(path)['dependencies']
    out={}
    for ref in refs:
        checked(ref)
        require(ref['path'] not in out or out[ref['path']] == ref['sha256'], 'conflicting native dependency')
        out[ref['path']] = ref['sha256']
    return out

def engine(given):
    require(type(given) is list and all(type(x) is dict and x.get('type') in RAW_TYPES for x in given),
            'Only explicit checkpoint and principal114 seed raw sorts; no Source cast or raw product injection')
    return SearchEngine(ObjectRegistry(given, extra_raw_types=RAW_TYPES), extra_rules=RULES,
                        extra_interfaces=INTERFACES, pins=source_pins())
