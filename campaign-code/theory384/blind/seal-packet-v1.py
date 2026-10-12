#!/usr/bin/env python3
"""Assemble a bounded advisory after reading the four frozen query results."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import runpy

_common = runpy.run_path(str(Path(__file__).with_name('run-sentinel-v1.py')))
ROOT, OUT, BASELINE, CLIENTS, pin, verify, write = (
    _common[k] for k in ['ROOT', 'OUT', 'BASELINE', 'CLIENTS', 'pin', 'verify', 'write'])

OBSERVATIONS = {
 'classical-hodge': [
   'The displayed cubic329 inverse-cylinder entry supplies a rational Betti identity and conditional Chow recipes on its named cubic; it explicitly leaves target/divisor marking and effectivity outside the claim.',
   'The CM15 exceptional cycle is a pending question. The CM19 reduction assumes a nonzero proper mixed seed and exact Betti coordinate; the seed is not constructed.',
   'CM11 all-power rational divisor generation is a scoped positive result, with no executable target-map or general filtered-period comparison inferred.'
 ],
 'categorical-kahler': [
   'The spin fibre-square entry is a written cotangent pullback on its already admitted carrier; its local cokernel splitting does not identify the standing categorical receiver.',
   'The finite-band completion control explicitly has equal moments through six and different degree-seven actions. A finite observer match therefore retains higher-response debt.',
   'The contact tensor constructor explicitly does not infer Kahler hypotheses or a native geometric/normal-state comparison; S-range entropy contraction has its own range guard.'
 ],
 'discrete-lie': [
   'The retrieved native81 rational projector has least denominator three and no integral equivariant section; dropping integral coefficients or dual variance would change the receiver.',
   'The actual index-seven rational flag map and Q2 lattice transport provide scoped building mathematics. The latter retains type/volume shift minus one and does not supply complex toric framing or original Work2 group identification.',
   'Integral Heisenberg contact lifts are a different nilpotent receiver and explicitly leave reductive arithmetic boundary/building maps pending.'
 ],
 'condensed-perfectoid': [
   'The projective Nygaard exchange entry is after crystalline specialization and requires finite-perfect solid W coefficients. It explicitly separates Ainf specialization-limit exchange.',
   'The actual CM ordinary source-limit entry is nonzero free rank two over Ainf, while the ordinary limit of its finite specializations is zero. This is a scoped obstruction to an unqualified ordinary exchange claim, not an evaluated derived or solid exchange.',
   'The CM finite symbolic-divisor checker is only listed in the retrieved record, not invoked here. R1lim, topology, derived/solid specialization, descent and original-poly/CM11 comparison remain declared operands.'
 ]
}
HYPOTHESES = {
 'classical-hodge': 'A separately constructed marked rational cycle and same-object filtered comparison could connect the retrieved scoped Chow material to a named standing gate.',
 'categorical-kahler': 'A same-carrier geometric response map with full off-diagonal data and a natural nonlinear identity could reopen the standing gates; finite tensor or moment data alone cannot.',
 'discrete-lie': 'An original-group identification together with marked equivariant chain and boundary maps could connect the existing index-seven building route to its standing receiver.',
 'condensed-perfectoid': 'An explicit derived/solid source-limit and specialization computation with descent could decide whether the ordinary Nygaard obstruction persists in the standing completed receiver.'
}

def main():
    assert not (OUT / 'seal-v1.json').exists(), 'Already sealed'
    inputs = json.loads((OUT / 'input-pins-v1.json').read_text())
    plan = json.loads((OUT / 'prospective-questions-v1.json').read_text())
    actual = json.loads((OUT / 'actual-queries-v1.json').read_text())
    guards = json.loads((OUT / 'guard-sentinels-v1.json').read_text())
    config = json.loads((ROOT / 'theory383-search-current-v1.json').read_text())
    decisions = []
    for c in CLIENTS:
        specpath = f'benchmark-clients/{c}-v31.json'
        spec = json.loads((ROOT / specpath).read_text())
        resultpath = OUT.relative_to(ROOT) / f'{c}-query-v1.json'
        result = json.loads((ROOT / resultpath).read_text())
        r = result['result']['reviewed_frontier']
        assert result['configuration']['sha256'] == pin('theory383-search-current-v1.json')['sha256']
        assert r['Source_instances'] == r['native_checker_calls'] == r['atlas_mutations'] == r['automatic_promotions'] == 0
        assert not r['receiver_scope_binding'] and not r['native_input_inferred']
        for m in r['matches']:
            assert m['record']['semantic_executable'] is False and m['record']['native_ports'] == 0
        receipts = [dict(obligation_id=o['id'], expected_type=o['expected_type'], before='open', after='open',
            missing_discharge_test=o['discharge_test'], authority_delta='none; no receiver-bound producer executed or admitted')
            for o in spec['hard_obligations']]
        question = next(q for q in plan['questions'] if q['client_id']==c)
        decisions.append(dict(client_id=c, baseline_spec=pin(specpath), semantic_spec_digest=spec['digest'],
            question=question['question'], actual_output=pin(resultpath),
            hypothesis=HYPOTHESES[c], observations=OBSERVATIONS[c],
            displayed_ids=[m['id'] for m in r['matches']],
            query_result_bounds=dict(display_limit=4,eligible_records=r['eligible_records'],library_records=r['library_records']),
            changed_typed_inputs=[], type_guards=spec['type_guards'], forbidden_relaxations=spec['forbidden_relaxations'],
            falsifiers=spec['hostile_controls'], exact_missing_producers=[o['statement'] for o in spec['hard_obligations']],
            residual_before=spec['normalized_residuals'], residual_after=spec['normalized_residuals'],
            hard_gate_receipts=receipts, decision='unchanged-open; scoped baseline witnesses retained', deep_attack=False,
            authority='fresh blind advisory; retrieved records retain their own authority classes',
            bounded_conclusion='Four displayed literal-overlap matches from the pinned reviewed library supply no executed or newly adjudicated discharge of the standing gates. No absence theorem follows from the display cap.',
            no_change_receipt='Client specification and every normalized hard residual are byte/digest preserved relative to the assigned Theory383 baseline; no Theory384 delta was exposed.',
            reopening='A new receiver-correct typed producer, strict residual reduction, exact local obstruction, or source theorem matching all stated guards; then root adjudication of the named discharge test.'))
    runtime_cmd = ['./campaign-code/theory361/run-python.sh','-c',
        'import sys,platform,json; print(json.dumps(dict(python=sys.version,executable=sys.executable,platform=platform.platform())))']
    runtime = subprocess.run(runtime_cmd,cwd=ROOT,text=True,capture_output=True,check=True,timeout=30)
    runtime_info = json.loads(runtime.stdout)
    external_pins = []
    for path in [Path(runtime_info['executable']).resolve(),
                 Path('/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2')]:
        raw = path.read_bytes()
        external_pins.append(dict(path=str(path),bytes=len(raw),sha256=sha256(raw).hexdigest()))
    write('runtime-pin-addendum-v1.json',dict(schema='Theory384BlindRuntimePins-v1',command=runtime_cmd,
        runtime=runtime_info,external_pins=external_pins,guard_python_version=platform.python_version(),
        reviewed_guard_command=['python3','campaign-code/theory384/blind/guard-sentinels-v1.py'],
        script_command=['python3','campaign-code/theory384/blind/run-sentinel-v1.py'],
        automatic_promotions=0))
    def here(name): return pin(OUT.relative_to(ROOT) / name)
    advisory = dict(schema='Theory384BlindFourClientAdvisory-v1',campaign='Theory384',
        repository_commit=BASELINE,status='FROZEN-BLIND-ADVISORY',fresh_role='blind benchmark sentinel',
        conditioned_exposure=False,literature_exposure=False,automatic_promotions=0,
        decisions=decisions,hard_discharges=0,hard_gates_open=15,
        authority_classes_preserved=['pending-question','source-scoped','computationally-checked','independently-reconstructed','proved','formally-verified'],
        affected_dependency_closure='Not evaluated before frontier delta; all four standing clients have baseline no-change receipts.',
        candidate_common_adapter='No shared mathematical adapter inferred across unmatched receiver types.',
        methodological_observation='Literal query overlap is a discovery display, not type unification. The categorical query makes all686 records eligible; the top4 display cannot establish completeness or absence.',
        receiver_layers=dict(native_Source_instances=0,native_Source_rules=config['runtime_revision']['native_rules'],
            native_Source_interfaces=config['runtime_revision']['native_interfaces'],native_ports_added=0,
            reviewed_written_records=686,separately_callable_services=config['checked_source_services']['services'],services_executed=0),
        original_parent_questions_remain_pending=True,
        nonclaims=['No native Source selector replay or native payload execution.',
            'No source reading, Theory384 conditioned delta reading or primary mathematical adjudication.',
            'No mathematical absence theorem, full search completeness, new hard discharge or automatic promotion.',
            'API guard sentinels are software evidence, not mathematical proof of any benchmark gate.'],
        input_pins=here('input-pins-v1.json'),prospective_questions=here('prospective-questions-v1.json'),
        actual_queries=here('actual-queries-v1.json'),guard_sentinels=here('guard-sentinels-v1.json'),
        runtime_pins=here('runtime-pin-addendum-v1.json'))
    write('advisory-v1.json',advisory)
    for ref in inputs['pins']: verify(ref)
    for q in actual['queries']:
        verify(q['stdout']); verify(q['stderr'])
    verify(actual['prospective_pin'])
    assert len(decisions)==4 and sum(len(d['hard_gate_receipts']) for d in decisions)==15
    assert all(d['residual_before']==d['residual_after'] for d in decisions)
    assert guards['all_passed'] and all(q['exit_code']==0 for q in actual['queries'])
    assert plan['frozen_at_utc'] < min(q['started_at_utc'] for q in actual['queries'])
    write('validation-v1.json',dict(schema='Theory384BlindValidation-v1',all_queries_succeeded=True,
        authority='advisory integrity and actual software guard checks only',automatic_promotions=0,
        conditioned_reads=0,corpus_reads=0,exact_guard_controls=guards['checked'],hard_gates_open=15,
        input_pins_verified=len(inputs['pins']),mathematical_service_executions=0,native_Source_instances=0,
        prospective_before_queries=True,python_version=runtime_info['python'],query_ranking_limitation_explicit=True,
        residuals_unchanged=True,reviewed_queries=4))
    artifacts = [pin(path.relative_to(ROOT)) for path in sorted(OUT.iterdir()) if path.is_file()]
    seal = dict(schema='Theory384BlindSeal-v1',repository_commit=BASELINE,
        sealed_at_utc=datetime.now(timezone.utc).isoformat(),blind=True,conditioned_exposure=False,
        literature_exposure=False,all_input_pins_unchanged=True,automatic_promotions=0,
        authority='Frozen advisory packet. Main agent alone adjudicates campaign changes.',
        artifacts=artifacts,input_manifest=here('input-pins-v1.json'),packet=here('advisory-v1.json'))
    write('seal-v1.json',seal)
    print(json.dumps(here('seal-v1.json'),sort_keys=True))

if __name__ == '__main__':
    main()
