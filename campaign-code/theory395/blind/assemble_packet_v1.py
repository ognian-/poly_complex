"""Seal bounded advisory findings without promoting declarations or search failures."""
from pathlib import Path
import datetime as dt
import hashlib
import json

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]

def read(name):
    return json.loads((OUT / name).read_text())

def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw))

FALSIFIERS = {
    'classical-hodge': 'Inspect the proposed cycle-class comparison on one named rational class: a nonrational coefficient, changed carrier, or noncommuting comparison square defeats the candidate. A local period match alone does not pass.',
    'categorical-kahler': 'Compare one off-diagonal component and one naturality square on the same named carrier; diagonal equality or a freely adjoined filler does not pass.',
    'discrete-lie': 'Check one panel overlap and stabilizer action in the named building; a single incompatible overlap or erased stabilizer defeats globalization.',
    'condensed-perfectoid': 'Check the actual completed tensor/limit comparison on the named receiver; an ordinary tensor substitution, missing uniform bound, or ineffective descent cocycle defeats the claimed bridge.'}

def main():
    assert not (OUT / 'seal-v1.json').exists(), 'Packet already sealed'
    frozen = read('question-frozen-v1.json')
    declaration = read('declaration-probes-v1.json')
    probes = read('probe-results-v1.json')
    summaries = []
    candidate_records = []
    for q, dec, probe in zip(frozen['probes'], declaration['clients'], probes['results']):
        assert q['client'] == dec['client'] == probe['client']
        stderr = (OUT / 'raw' / (q['client'] + '-stderr-v1.txt')).read_text()
        stdout = (OUT / 'raw' / (q['client'] + '-stdout-v1.txt')).read_text()
        runtime_signals = []
        for line in stderr.splitlines():
            try:
                message = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(message, dict) and message.get('status') == 'rejected':
                runtime_signals.append(message)
        obligations = []
        for obligation in q['obligations']:
            matches = [x for x in dec['tokens'][obligation['expected_type']] if 'output_sort' in x['matched_fields']]
            candidate_ids = []
            for row in matches:
                d = row['declaration']
                cid = q['client'] + ':' + d['id']
                candidate_ids.append(cid)
                candidate_records.append(dict(candidate_id=cid, client=q['client'], obligation_id=obligation['id'],
                    source_sorts=d['input_sorts'], target_sort=d['output_sort'], construction=d['name'],
                    route='One historical grammar declaration; no native binding or execution attempted.',
                    guards=d.get('guards', []), declaration_status=d.get('status'), residual=d.get('residual', 'native-binding-not-constructed'),
                    concrete_inputs_supplied=[], symbolic_prerequisites_not_in_client_initial_sorts=sorted(set(d['input_sorts'])-set(q['required_input_sorts'])),
                    native_realization_debt='A supplied literal receiver, admitted current binding, all declared input witnesses, and the exact standing discharge test remain required.',
                    cheapest_falsifier=FALSIFIERS[q['client']], provenance=dict(path=row['source'], ordinal=row['ordinal'], evidence=d.get('evidence'), executor=d.get('executor')),
                    authority='advisory declaration exposure; original status retained', automatic_promotions=0))
            obligations.append(dict(obligation_id=obligation['id'], expected_type=obligation['expected_type'], discharge_test=obligation['discharge_test'],
                declared_output_rows=len(matches), candidates=candidate_ids,
                classification='historical-guarded-declaration-without-supplied-receiver' if matches else 'no-exact-output-declaration-in-pinned-slice',
                residual_before=dict(op='missing-native-output', expected_type=obligation['expected_type'], test=obligation['discharge_test']),
                residual_after=dict(op='missing-native-output', expected_type=obligation['expected_type'], test=obligation['discharge_test']),
                hard_gate_status='open', proved_obstruction=False))
        summaries.append(dict(client=q['client'], baseline_spec_pin=pin(ROOT / f"benchmark-clients/{q['client']}-v31.json"),
            hypothesis='A receiver-valid producer for one of the literal hard outputs could reopen this client.',
            required_input_sorts=q['required_input_sorts'], supplied_literal_inputs=[], guards=q['guards'],
            target_sort=q['target'], target_output_declaration_count=sum('output_sort' in x['matched_fields'] for x in dec['tokens'][q['target']]),
            query_outcome=probe, observed_runtime_rejections=runtime_signals,
            query_mode='direct current CLI ordinary query, without --reviewed-only',
            authorized_policy_view_used=False, policy_wrapper_invoked=False,
            policy_wrapper_before_after_pins_present=False,
            ordinary_query_result_observed=bool(stdout.strip()), input_status='missing-supplied-receiver',
            obligations=obligations, cheapest_falsifier=FALSIFIERS[q['client']], hostile_controls=q['hostile_controls'],
            hostile_control_execution='No receiver candidate reached execution; listed controls remain required at any future attempted bridge.',
            native_checker_calls=0, hard_discharges=[], proved_obstructions=[], automatic_promotions=0,
            bounded_conclusion='No standing obligation discharged by this blind sentinel. The literal required receivers are not supplied; declaration results are limited to the pinned native grammar, and ordinary query runtime outcomes do not decide mathematical reachability.',
            reopening_condition='A concrete receiver with the declared coefficients/domain/variance plus an admitted matching producer or a strict residual reduction; runtime evidence may be repeated after a documented dependency repair.'))
    packet = dict(schema='Theory395FourClientBlindAdvisory-v1', campaign='Theory395', phase='blind-pre-frontier',
        repository_commit=frozen['repository_commit'], configuration=frozen['configuration'],
        freeze=pin(OUT / 'question-frozen-v1.json'), input_pins=pin(OUT / 'input-pins-v1.json'),
        exact_declarations=pin(OUT / 'declaration-probes-v1.json'), ordinary_queries=pin(OUT / 'probe-results-v1.json'),
        clients=summaries, candidate_declarations=candidate_records,
        counts=dict(clients=4, hard_obligations=15, hard_discharges=0, proved_obstructions=0,
                    declared_hard_output_types=sum(o['declared_output_rows']>0 for c in summaries for o in c['obligations']),
                    declared_hard_output_rows=len(candidate_records), native_checker_calls=0),
        ordinary_query_qualification='Deadline termination and explicit integrity rejection are separate evidence axes. A timed-out query can also emit a rejection during shutdown; retain both, without claiming a completed empty search.',
        baseline_integrity_qualification='Input pin creation verified each frozen file against git object bytes at the baseline commit. The frozen ordinary commands did not use policy_bound_search_393.py or its authorized policy view/before-after pin receipts. These outcomes describe the exact direct invocation only, not a failure of the documented wrapped Source route. No bypass or rerun was attempted.',
        documented_policy_wrapper='apoly/policy_bound_search_393.py',
        documented_operational_recipe_pin=pin(ROOT / 'theory394-search-manual-v1.md'),
        root_feedback='After frozen probes, root requested that the direct-invocation versus authorized policy-view distinction be recorded; no expected mathematics or literature was supplied.',
        conditioned_status='not run; reserved for main-agent affected-chart adjudication after the frontier delta',
        authority='advisory; main-agent receiver-local adjudication required', automatic_promotions=0,
        literature_consumed_after_freeze=False, authoritative_atlas_mutated=False)
    write('advisory-v1.json', packet)
    write('exposure-log-v1.json', dict(schema='Theory395BlindExposureLog-v1',
        preparation=frozen['preparation_exposure'], during_probes=['Frozen baseline declaration rows', 'Frozen ordinary-query stdout/stderr'],
        post_probe_operational_read=['Baseline manual lines 90-107 and policy_bound_search_393.py implementation; prompted by exact runtime rejection, without rerunning'],
        prior_outcome_packets_read=False, campaign395_research_read=False, successor_scope_read=False, corpus_mirror_read=False,
        conditioned_literature_read=False, automatic_promotions=0))
    files = [pin(p) for p in sorted(OUT.rglob('*')) if p.is_file() and '__pycache__' not in p.parts]
    write('seal-v1.json', dict(schema='Theory395BlindPacketSeal-v1', sealed_at_utc=dt.datetime.now(dt.timezone.utc).isoformat(),
        repository_commit=frozen['repository_commit'], files=files, file_count=len(files),
        question_frozen_before_outcomes=True, sealed_before_conditioned_literature=True,
        mutation_scope='campaign-code/theory395/blind only', automatic_promotions=0))
    print(json.dumps(dict(packet='campaign-code/theory395/blind/advisory-v1.json', counts=packet['counts'], seal=pin(OUT / 'seal-v1.json'))))

if __name__ == '__main__':
    main()
