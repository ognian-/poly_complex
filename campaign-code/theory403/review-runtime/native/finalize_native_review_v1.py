"""Assemble completed403 observations with explicit period/cost qualifications."""
from review_native_v1 import D, CFG, MANUAL, CAPTURE, read, save, pin, need, verify_suite

s = verify_suite()
e = read(D / 'euler-review-v1.json')
source = read(D / 'retained-source-review-v1.json')
cost = read(D / 'trajectory-cost-recommendations-v1.json')
need(e['status'] == cost['status'] == 'PASS', 'Euler observations failed')
review = dict(schema='Theory403NativeAPIReview-v1', status='PASS', automatic_promotions=0,
    root_adjudicated=False, advisory_only=True, frozen_configuration=pin(CFG), frozen_manual=pin(MANUAL),
    opening_capture=pin(CAPTURE), frozen_suite=pin(D / 'frozen-suite-v1.json'),
    **e['counts'], new_native_rules=0, new_native_interfaces=0,
    actual_dispatch_info=e['actual_dispatch_info'], actual_interfaces=e['actual_interfaces'],
    supporting_engine_count=e['supporting_engine_count'],
    actual_native_checker_calls=e['actual_native_checker_calls'],
    native_execution_probes=e['native_execution_probes'],
    retained_source_observation=pin(D / 'retained-source-review-v1.json'),
    retained_source_status=source['status'],
    retained_source_completed_checker_calls=source.get('checker_calls'),
    retained_source_checker_calls_qualification='No completed checker count is inferred when the process produces no completed native execution receipt.',
    declared_native_admission=read(CFG)['native_composition_extension']['admission'],
    code_dependencies=[p for p in s['pins'] if p['path'].startswith(('apoly/', 'campaign-code/theory361/'))],
    finalizer=pin(__file__), trace_cost_and_exact_arithmetic_review=pin(D / 'trajectory-cost-recommendations-v1.json'),
    count_authority='Fresh current389 info returns the admitted Source427/439 and union430/440 declarations; fresh local engine construction and _verify return25/33. A resource-stopped Source invocation does not independently reconstruct the inherited Source engine counts.',
    current_receiver_scope='The inherited typed EulerRequest388 component executes exact rational a,b on its admitted grid and bounded shared-product receiver, including a=1/6,b=1/2. It constructs a Beta enclosure and Dirichlet reciprocal. The period normalization J=B(1/6,1/2)/6, geometric marking, and comparison remain external to this native route. No original period or Pham-cycle receiver is constructed; source metadata, physical state, clock, and new Source ports are not supplied.',
    primitive_budget_limitation='Native checker budgets count constructor callbacks. At n192 the incremental interval primitive costs are2325,8,1; cumulative saved traces2325,2333,2334 are never added. Complete cost2334 and two-callback partial cost2333 belong to one Euler mathematical family.',
    non_claims=['No new native rule or interface admission.', 'No source-card-to-EulerRequest388 cast.',
        'No native original period, Pham cycle, or geometric marking/comparison follows from a Beta enclosure.',
        'No theorem promotion or atlas/grammar mutation.',
        'A resource-bounded Source invocation cannot certify absence of a construction.'])
save('../native-api-review-v1.json', review)
print('Native API review PASS; retained Source status', source['status'])
