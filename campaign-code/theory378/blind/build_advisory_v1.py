#!/usr/bin/env python3
"""Seal fresh written sentinels and the initial fail-closed native attempt."""
import hashlib
import json
from pathlib import Path
import subprocess
from datetime import datetime, timezone

R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
def utc(): return datetime.now(timezone.utc).isoformat()
def pin(path):
    p = Path(path); p = p if p.is_absolute() else R / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def save(path, data):
    with (O / path).open('x') as f:
        json.dump(data, f, indent=2, sort_keys=True); f.write('\n')

plan = json.loads((O / 'question-manifest-v1.json').read_text())
current_pins = [pin(p['path']) for p in plan['source_pins']]
assert current_pins == plan['source_pins']
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip() == plan['baseline_commit']
manifest = json.loads((R / 'theory360-runtime-dependencies.json').read_text())
bad = []
for row in manifest['pins']:
    path = R / row['path']
    actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    if actual != row['sha256']:
        bad.append(dict(path=row['path'], expected_sha256=row['sha256'], actual_sha256=actual))
assert len(bad) == 1 and bad[0]['path'] == 'AGENTS.md'
save('native-batch/initial-failure-v1.json', dict(
    schema='Theory378BlindInitialNativeFailure-v1', recorded_utc=utc(),
    actual_shell_command='timeout 300 ./campaign-code/theory361/run-python.sh campaign-code/theory378/blind/run_blind_v1.py native > campaign-code/theory378/blind/native-batch/stdout.txt 2> campaign-code/theory378/blind/native-batch/stderr.txt',
    actual_batch_argv=plan['native_batch_argv'], returncode=1, timeout=False,
    failure_phase='AtlasObjectBoundSearch initialization before any interfaces selector',
    error='ValueError: changed reviewed source AGENTS.md',
    stdout=pin(O/'native-batch/stdout.txt'), stderr=pin(O/'native-batch/stderr.txt'),
    selector_calls_completed=0, native_checker_calls=0, owner_successfully_returned=False,
    process_terminated=True, guard_bypassed=False, status='unknown-runtime-rejection',
    started_timestamp='not captured before initializer failure; no synthetic start time asserted',
    diagnostic=dict(manifest=pin('theory360-runtime-dependencies.json'),
                    verifier=pin('apoly/autonomous_runtime.py'), service=pin('apoly/theory360_services.py'),
                    audited_pin_count=len(manifest['pins']), mismatches=bad,
                    latest_AGENTS_change=subprocess.check_output(['git','log','-1','--format=%H %s','--','AGENTS.md'],cwd=R,text=True).strip()),
    pins_unchanged=True, source_pins_after=current_pins, automatic_promotions=0))

reviews = {
    'classical-hodge': dict(
        receiver_conclusion='Displayed records do not provide a rational same-object Chow cycle-class constructor, full target span, or filtered-period comparison for the standing smooth-projective receiver.',
        candidate_comments=[
            'Integral Gamma2 computation concerns the punctured square-line carrier, with coefficient and smooth-versus-algebraic guards; it is not the standing Chow passage.',
            'CM15 Hermitian partial carrier explicitly lacks same-surface maps, theta inputs and ordered period; no actual cycle producer is supplied.',
            'Weight10 theta transition is a bounded jet-module calculation, without a global period/cycle map.',
            'CM19 fourbranch monodromy excludes finite-base-change flat projectors on one family; special fibres, nondeck maps and the proper mixed CH2 seed remain open. This is a pre-existing scoped obstruction, not a new full-span producer.'
        ]),
    'categorical-kahler': dict(
        receiver_conclusion='Displayed records do not supply the conjecture receiver with its full off-diagonal response identity, same-object comparison, native arrow, or nonlinear natural moment correspondence.',
        candidate_comments=[
            'Contact tensor construction has no Kahler hypothesis or native normal-state/geometric comparison.',
            'Conservative weighted-angular flow need not be Killing or heat-intertwining, and lacks original force/observer maps.',
            'Weight10 transition remains a finite jet result with missing original metric/period comparison.',
            'Actual ruled E3,5 transition and negative quotient establish a local bundle result, while original EML/metric/response adapters remain absent.'
        ]),
    'discrete-lie': dict(
        receiver_conclusion='Displayed finite or topological maps do not identify the required named lattice/building action, measurable boundary, all apartment overlaps, or rigidity hypotheses.',
        candidate_comments=[
            'Theta jet cocycle is not a lattice-building comparison.',
            'Curved-cube integral prism is on a bounded singular R3 receiver; its actual deck-equivariant native comparison remains missing.',
            'Punctured abelian-surface retract is a guarded A[3]-equivariant topological comparison, not a lattice/building globalization.',
            'Full-Laurent semilinear power entry is an accepted question with exact coefficient and puncture-carrier guards; no new building morphism is constructed.'
        ]),
    'condensed-perfectoid': dict(
        receiver_conclusion='Displayed finite algebra, pending prismatic data and unrelated operator/loop entries do not construct completed solid tensor-limit exchange or effective descent on a perfectoid tower.',
        candidate_comments=[
            'DVR lengths distinguish horizontal, generic vertical and specialized receivers and explicitly omit Nygaard, Frobenius, infinite tower and solid maps.',
            'Finite-DVR-to-prismatic entry is a pending input question, with the actual coefficient system and transitions unsupplied.',
            'Laurent Postnikov entry is a separate integral higher-homotopy question, not a condensed comparison.',
            'Freeword Gamma reset is a changed scalar-reference operator receiver, with original history/native quotient comparison unresolved.'
        ])
}
clients=[]; gates=[]
for spec in plan['clients']:
    cid=spec['client_id']
    r=json.loads((O/(cid+'--written')/'stdout.json').read_text())['result']['reviewed_frontier']
    matches=[]
    assert len(r['matches']) == 4
    for match, comment in zip(r['matches'],reviews[cid]['candidate_comments']):
        rec=match['record']
        matches.append(dict(id=rec['id'], authority_class=rec['authority_class'],
                            statement=rec['statement'], guards=rec['guards'],
                            remaining_operand=rec.get('remaining_operand'),
                            native_ports=rec['native_ports'], semantic_executable=rec['semantic_executable'],
                            manual_receiver_review=comment, typed_deep_trigger_established=False))
    for obligation in spec['hard_obligations']:
        gate=dict(client_id=cid, obligation_id=obligation['id'], expected_type=obligation['expected_type'],
                  discharge_test=obligation['discharge_test'], standing_status_before='open', standing_status_after='open',
                  native_sentinel_status='unknown-runtime-rejection-before-selector', native_selector_ran=False,
                  native_negative_claim=False, hard_gate_discharged=False,
                  residual_before=next(x['ast'] for x in spec['normalized_residuals'] if x['obligation_id']==obligation['id']),
                  residual_after=next(x['ast'] for x in spec['normalized_residuals'] if x['obligation_id']==obligation['id']))
        save(cid+'--'+obligation['expected_type']+'/receipt-v1.json',dict(
            schema='Theory378BlindGateUnknownReceipt-v1', **gate,
            provenance=pin(O/'native-batch/initial-failure-v1.json'),
            explanation='The shared required native initializer rejected before the selector could execute. This is unknown, not an empty interface result.', automatic_promotions=0))
        gates.append(gate)
    clients.append(dict(client_id=cid, spec_version=spec['spec_version'], standing_spec_digest=spec['digest'],
                        written_receipt=pin(O/(cid+'--written')/'receipt-v1.json'),
                        written_eligible_count=r['eligible_records'], written_library_count=r['library_records'],
                        displayed_matches=matches, receiver_conclusion=reviews[cid]['receiver_conclusion'],
                        native_status='unknown-runtime-rejection-before-selectors',
                        typed_deep_trigger_established=False, no_trigger_existence_claim=False,
                        type_guards=spec['type_guards'], forbidden_relaxations=spec['forbidden_relaxations'],
                        hostile_controls=spec['hostile_controls'],
                        hostile_controls_mode='Manual type/receiver rejection of displayed candidates; no hostile native checker executed',
                        reopening_condition='Repair the exact reviewed policy-byte binding without bypass, then rerun all hard-output selectors. A guarded same-receiver output matching a stable obligation, a materially reduced exact residual, or a changed grammar/dependency can then trigger a bounded deep attack.',
                        automatic_promotions=0))
save('client-gates-v1.json',dict(schema='Theory378BlindClientGates-v1', gates=gates,
    gate_count=len(gates), native_completed_count=0, native_unknown_count=15,
    native_negative_count=0, discharged_count=0, automatic_promotions=0))
save('manual-feedback-v1.json',dict(schema='Theory378BlindManualReceiverFeedback-v1',
    clients=clients, source_exposure='Only recorded current-atlas query results; no corpus/source-reader suggestions.',
    authority='advisory receiver-local review of displayed written candidates',automatic_promotions=0))
save('advisory-v1.json',dict(
    schema='Theory378BlindHaloAdvisory-v1', frozen_utc=utc(), baseline_commit=plan['baseline_commit'],
    role='fresh blind four-client sentinel', question_manifest=pin(O/'question-manifest-v1.json'),
    question_proposal_seal=pin(O/'question-proposal-seal-v1.json'),
    written_execution=pin(O/'written-execution-v1.json'), native_failure=pin(O/'native-batch/initial-failure-v1.json'),
    gate_receipt=pin(O/'client-gates-v1.json'), manual_feedback=pin(O/'manual-feedback-v1.json'),
    counts=dict(clients=4, hard_gates=15, reviewed_queries_completed=4, info_completed=1,
                native_initializers_attempted=1, native_selectors_completed=0, native_gates_unknown=15,
                native_negative_results=0, hard_discharges=0, native_checker_calls=0,
                written_matches_displayed=16, typed_deep_triggers_established=0),
    conclusion='All four written sentinels completed; none of their displayed candidates establishes a typed deep trigger for the standing receiver. Native visibility is unknown for all fifteen hard gates because the current backend rejects the baseline AGENTS.md policy bytes. No mathematical no-path conclusion follows.',
    no_deep_trigger_existence_claim=False, bounds=plan['bounds'], source_pins_unchanged=True,
    native_runtime_debt='Preserve this initial baseline failure. Root may explicitly review immutable historical policy-byte binding and issue a new guarded execution receipt; do not overwrite this packet.',
    no_authoritative_mutation=True, automatic_promotions=0))
md='''# Theory378 initial blind benchmark packet

Baseline: `6e04859b0da77072b5a6586200d7df9f1c240467`. The four standing clients use specification v31. The actual configuration is `theory377-search-current-v1.json`; the installed native backend remains Theory368.

Four reviewed-only CLI searches and current-info completed. Sixteen displayed records were manually checked against the standing receiver, coefficient and realization guards. None establishes a typed deep-attack trigger in this bounded written portfolio. The full commands, raw results, question/proposal freeze, per-candidate comments and source hashes are retained alongside this packet.

The single fresh public native owner failed before any of the fifteen exact-output selectors ran: `ValueError: changed reviewed source AGENTS.md`. All 4,361 pins in `theory360-runtime-dependencies.json` were audited. Its sole mismatch is `AGENTS.md`: expected `05181547180ce5c67d65bcfb0df5ccc1973c1acb4fc7d43a887ff8bcd95c2682`, actual `51fb37250a090e111bb82ccf6dc30a6972d529f9b81f520ff389262b4be13206`. The change is part of the baseline commit itself. This failure is preserved without guard bypass or retrospective repair.

All fifteen native gate sentinels are **unknown**, not negative. All fifteen standing gates remain open. No native constructor or checker ran, no authority was promoted, and no atlas/grammar write was made. A reviewed correction of the exact historical policy binding should reopen the native selectors; this initial packet remains immutable. Absence of an established deep trigger does not assert that no trigger exists in the unexecuted native slice.

The client-specific residuals and hostile controls remain unchanged. Reopen a mathematical deep lane only when an actual guarded producer, exact obstruction, residual reduction or changed dependency matches the stable receiver and obligation. `automatic_promotions = 0`.
'''
with (O/'advisory-v1.md').open('x') as f:f.write(md)
files=sorted(p for p in O.rglob('*') if p.is_file())
save('seal-v1.json',dict(schema='Theory378BlindPacketSeal-v1', sealed_utc=utc(),
    baseline_commit=plan['baseline_commit'], artifacts=[pin(p) for p in files],
    corpus_release_boundary='Initial blind packet frozen before any corpus-reader packet is exposed to this sentinel.',
    all_current_source_pins_unchanged=True, automatic_promotions=0))
print(json.dumps(dict(advisory=pin(O/'advisory-v1.json'), seal=pin(O/'seal-v1.json'), artifacts=len(files))))
