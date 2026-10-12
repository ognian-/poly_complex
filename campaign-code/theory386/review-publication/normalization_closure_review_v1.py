"""Inspect the original literal Gamma facet and the repaired finite-DAG receipts."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory386/'
OUT = Path(__file__).resolve().parent


def read(p):
    return json.loads((R/p).read_bytes())


def pin(p):
    raw = (R/p).read_bytes()
    return dict(path=p, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


facet = '370-frontier-certified-Gamma-normalization-DAG'
original_path = 'atlas-deltas/theory370/reviewed-records-v2.json'
original = read(original_path)['records'][60]
assert original['id'] == facet
test = 'Execute one outward-rounded schedule and shared normalization with an explicit cost/error budget.'
guard = 'Numerical enclosure is not a Gamma algebraic relation, rational surface map or cycle.'
assert original['remaining_operand'] == test and original['guards'] == [guard]
scope = read(D+'execution-scope-v1.json')
bindings = []
for qi,q in enumerate(scope['questions']):
    for ci,context in enumerate(q['current_facet_receiver_interpretations']):
        if context['facet_id'] != facet:
            continue
        assert context['literal_registered_completion_test'] == test
        assert context['literal_registered_guards'] == [guard]
        assert context['current_remaining_operand'] == test
        bindings.append(dict(commitment_id=q['commitment_id'],facet_id=facet,
            original_context_pointer=f'/questions/{qi}/current_facet_receiver_interpretations/{ci}',
            broader_parent_completion_test=context['original_parent_completion_test'],
            full_broader_parent_closed=False))
assert len(bindings) == len({b['commitment_id'] for b in bindings}) == 8
assert {b['commitment_id'] for b in bindings} == set(original['parents'])
receipts = []
for stem in ('normalization-repair-positive','normalization-repair-changed','normalization-fresh','normalization-tie'):
    path = D+'review-analytic/'+stem+'-output-v1.json'
    out = read(path)
    assert out['status'] == 'tolerance-met' and out['implementation_revision'] == 2
    assert out['final_reciprocal_counted_and_grid_rounded'] is True
    assert out['all_nodes_outward_rounded'] is True
    assert out['shared_n_power_cancelled_exactly'] is True
    assert out['native_operation_lowering'] is False and out['algebraic_period_or_Hodge_cycle'] is False
    assert out['arithmetic_nodes'] == len(out['node_trace']) <= out['operation_budget']
    trace = out['node_trace']
    assert trace[-1] == ['div',out['Dirichlet_normalization']]
    assert hashlib.sha256(json.dumps(trace,separators=(',',':')).encode()).hexdigest() == out['node_trace_sha256']
    scale = 2 ** out['rounding_grid_bits']
    for operation, interval in trace:
        assert operation in {'literal','add','mul','div','log','exp'}
        lo,hi = map(Fraction,interval)
        assert lo <= hi and (lo*scale).denominator == (hi*scale).denominator == 1
    assert Fraction(out['relative_width'][1]) <= Fraction(out['tolerance'])
    receipts.append(dict(evidence=pin(path),nodes=out['arithmetic_nodes'],budget=out['operation_budget'],
        relative_tolerance=out['tolerance'],grid_bits=out['rounding_grid_bits'],tie_input=out['tie_input']))
result = dict(schema='Theory386IndependentLiteralNormalizationClosureReview-v1',
    recommendation='ADMIT-EXACT-LOCAL-DISCHARGE',root_adjudicated=False,
    original_record=dict(**pin(original_path),json_pointer='/records/60'),
    opening_scope=pin(D+'execution-scope-v1.json'),literal_completion_test=test,retained_guard=guard,
    bindings=bindings,exact_local_bindings_completed=8,independent_constructions=1,
    reason='The registered operand is existential: one certified outward-rounded schedule with shared normalization and explicit error/cost accounting. The reviewed v2 finite Gamma/Beta DAG executes this exact operand; the final reciprocal is now in its rounded, budgeted trace. The eight parent bindings share this same local question and impose no extra native or algebraic producer guard.',
    new_producer='t386-analytic-certified-normalization-DAG',
    evidence=[pin(D+'review-analytic/normalization_dag_v2.py'),pin(D+'review-analytic/normalization-repair-v1.json'),pin(D+'review-analytic/fullreview-v1.md'),pin(D+'review-analytic/independent-math-v1.json')],
    direct_receipt_inspections=receipts,
    retained_broad_questions=['Original native EML operation lowering and general construction completeness',
        'Original clock/Mellin receiver and arbitrary parameter schedule efficiency',
        'Algebraic Gamma-value relations, rational Betti/H1 maps and CM/Hodge cycles',
        'Other object-variety law, Fox-H and fold producer obligations'],
    unrelated_exterior_residual_not_part_of_this_literal_test=True,
    do_not_rewrite_historical_record_or_contexts=True,
    preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
    broad_parent_closures=0,native_promotions=0,automatic_promotions=0,
    expected_lifecycle=dict(operative_bindings=2290,operative_facets=556,completed_local_bindings=94,
        broad_parents=63,full_historical_contexts=5307),
    script=pin(str(Path(__file__).relative_to(R))))
p=OUT/'normalization-closure-review-v1.json'
assert not p.exists()
p.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='LOCAL-CLOSURE-RECOMMENDED',bindings=8,broader_parents_closed=0,automatic_promotions=0)))
