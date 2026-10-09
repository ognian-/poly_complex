"""Append-only authorized resource refinement of the original42 operator freeze.

No installed file is changed. Literal inputs/goals are frozen before any live
constructor, binding, translation or execution. Direct native authority and
actual CLI/live owner authority are recorded separately.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
REVIEWER = 'Theory367 independent finite operator reconstruction'
EVIDENCE = 'separately frozen literal operands, complete expected result and independent live AST; authorized resource refinement'
COMPLETED_SECONDS = [156.447485, 165.280412, 163.349039, 166.094291, 166.627201]

def read(path):
    path = Path(path)
    return json.loads((path if path.is_absolute() else ROOT / path).read_text())

def save_new(name, value):
    path = OUT / name
    with path.open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')
    return path

def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def exact(a, b):
    return json.dumps(a, sort_keys=True, separators=(',', ':'), allow_nan=False) == json.dumps(b, sort_keys=True, separators=(',', ':'), allow_nan=False)

def option(argv, flag):
    return argv[argv.index(flag) + 1] if flag in argv else None

def verify_original(frozen):
    for ref in frozen['pins']:
        assert pin(ref['path']) == ref, ('changed frozen input', ref['path'])

def validate_positive(item, execution):
    assert execution['status'] == 'constructed' and execution['checker_calls'] == 1, execution
    assert execution['certificate'] is not None and execution['automatic_promotions'] == 0
    field = 'computation' if item['kind'] == 'positive367' else 'arithmetic'
    actual = execution['result']['analysis']['result']
    assert exact(actual[field], read(item['expected'])), item['id']
    assert actual['analytic_proofs_executed'] is False
    return dict(native_checker_calls=1, certificate=True, complete_type_sensitive_expected_equality=True)

def validate_guard(item, execution):
    assert execution['certificate'] is None and execution['result'] is None, execution
    assert execution['checker_calls'] == 1, execution
    status = 'budget-stop' if item['kind'] == 'local-budget' else 'rejected'
    observed = execution['status'] if status == 'budget-stop' else execution['events'][0]['result']['status']
    assert observed == status, execution
    return dict(native_checker_calls=1, certificate=False, declared_outcome=status)

def prepare():
    frozen = read(OUT / 'freeze.json')
    verify_original(frozen)
    completed = []
    for item in frozen['cases']:
        stdout = OUT / (item['id'] + '.stdout.json')
        if not stdout.stat().st_size:
            continue
        payload = read(stdout)
        assert item['kind'].startswith('positive') and payload['backend'] == 'theory367_live_search_current'
        result = validate_positive(item, payload['result']['result'])
        completed.append(dict(id=item['id'], authority='actual CURRENT367 CLI with independently supplied live goal',
            returncode=0, stdout=pin(stdout), stderr=pin(OUT / (item['id'] + '.stderr.txt')),
            wall_seconds=COMPLETED_SECONDS[len(completed)], **result))
    assert len(completed) == 5
    save_new('partial-receipt-v1.json', dict(schema='Theory367OriginalOperatorPartialReceipt-v1',
        original_freeze=pin(OUT / 'freeze.json'), completed=completed,
        stopped_at_completed_boundary=True, sequential_harness_exit=130,
        incomplete_next_uniform_subprocess_closed=True, own_surviving_subprocesses=0,
        pending_original_cases=[c['id'] for c in frozen['cases'] if c['id'] not in {v['id'] for v in completed}],
        automatic_promotions=0, original42argv_preserved=True, old366_backend_replayed=False))
    given, cases = [], []
    for index, original in enumerate(frozen['cases']):
        item = deepcopy(original)
        argv = original['argv']
        original_given = read(option(argv, '--given'))
        mapping = {row['id']: 'refined367_%02d_%s' % (index, row['id']) for row in original_given}
        for row in original_given:
            row['id'] = mapping[row['id']]
            row['names'] = []
            row.pop('digest', None)
            given.append(row)
        request = read(option(argv, '--request'))
        request['inputs'] = [mapping[v] for v in request['inputs']]
        goal_path = option(argv, '--goal') or 'campaign-code/theory367/runtime-prep/examples/t367-nygaard-live-goal.json'
        goal = read(goal_path)
        def rename(expr):
            if 'object' in expr:
                expr['object'] = mapping[expr['object']]
            else:
                for child in expr['inputs']:
                    rename(child)
        for expr in goal['alternatives']:
            rename(expr)
        item.update(request=request, goal=goal, original_goal_path=goal_path,
                    supplied_occurrence_ids=list(mapping.values()))
        cases.append(item)
    assert len(given) == 42 and len(cases) == 42
    supplied = save_new('refined-all-supplied-inputs-v1.json', given)
    literal_cases = save_new('refined-independent-cases-v1.json', cases)
    by_id = {c['id']: c for c in cases}
    # Separately create a deliberately wrong label for the genuine zero-budget
    # request's same named occurrence. Never read a translated/envelope goal.
    wrong = deepcopy(by_id['zero-checker-budget']['goal'])
    wrong['label'] = 'independently wrong interface label'
    wrong_path = save_new('refined-wrong-independent-live-goal-v1.json', wrong)
    for item in cases:
        (OUT / ('direct-' + item['id'] + '.stdout.json')).touch(exist_ok=False)
        (OUT / ('direct-' + item['id'] + '.stderr.txt')).touch(exist_ok=False)
    for name in ('genuine-issued-live-envelope', 'live-zero-checker-budget',
                 'live-wrong-independent-live-goal', 'actual-cli-planning-default-arguments'):
        (OUT / (name + '.json')).touch(exist_ok=False)
    paths = {supplied, literal_cases, wrong_path, Path(__file__).resolve()}
    paths.update(ROOT / ref['path'] for ref in frozen['pins'])
    paths.update(ROOT / p for p in ('theory367-runtime-dependencies-v2.json',
        'theory367-reviewed-author-port-contract-v1.json', 'theory367-search-revision-dependencies.json',
        'theory367-operational-contract-v2.json', 'theory367-publication.json',
        'theory367-metadata-family-map-v1.json'))
    remaining_cli = ['t367-moment', 't367-nygaard', 't367-reachability', 'planning-default', 'missing-independent-live-goal']
    save_new('execution-refinement-freeze-v1.json', dict(schema='Theory367OperatorExecutionRefinementFreeze-v1',
        parent_freeze=pin(OUT / 'freeze.json'), partial_receipt=pin(OUT / 'partial-receipt-v1.json'),
        root_authorized=True, automatic_promotions=0, old366_backend_replayed=False,
        rationale='Observed actual CLI cold owner initialization 156-167 seconds; repeat corpus initialization adds no independent finite arithmetic evidence. Preserve original42behaviors with one sealed actual CURRENT367 owner, all42raw occurrences registered before seal, independent literal goals frozen before translation. Three remaining distinct new interfaces receive one actual CLI demonstration; completed clock CLI outputs are preserved.',
        completed_cli_ids=[c['id'] for c in completed], remaining_actual_cli_ids=remaining_cli,
        complete_direct_native_positive_ids=[c['id'] for c in cases if c['kind'].startswith('positive')],
        complete_direct_native_hostile_ids=[c['id'] for c in cases if c['kind'] in ('guard', 'local-budget')],
        live_owner_controls=['zero-checker-budget', 'wrong-independent-live-goal'],
        planning_control='actual unmodified CLI planning invocation plus separately frozen parser defaults; no checker execution',
        pins=[pin(p) for p in sorted(paths)], original42control_behaviors_retained=True,
        new_directory_children_created_after_root_watch=False))
    print(json.dumps(dict(prepared=True, partial=5, direct_positive=14, direct_hostile=24, supplied_objects=42)), flush=True)

def verify_refinement():
    frozen = read(OUT / 'execution-refinement-freeze-v1.json')
    verify_original(read(OUT / 'freeze.json'))
    for ref in frozen['pins']:
        assert pin(ref['path']) == ref, ('changed refinement input', ref['path'])
    return frozen

def cli():
    frozen = verify_refinement()
    original = read(OUT / 'freeze.json')
    cases = [c for c in original['cases'] if c['id'] in frozen['remaining_actual_cli_ids']]
    def run(item):
        verify_refinement()
        start = time.monotonic()
        completed = subprocess.run(item['argv'], cwd=ROOT, text=True, capture_output=True, timeout=900)
        stdout, stderr = OUT / (item['id'] + '.stdout.json'), OUT / (item['id'] + '.stderr.txt')
        assert stdout.stat().st_size == 0 and stderr.stat().st_size == 0
        stdout.write_text(completed.stdout)
        stderr.write_text(completed.stderr)
        receipt = dict(id=item['id'], returncode=completed.returncode, wall_seconds=round(time.monotonic()-start, 6),
                       stdout=pin(stdout), stderr=pin(stderr), authority='actual CURRENT367 CLI')
        if item['kind'] == 'cli-rejected':
            assert completed.returncode == 2, completed.stderr
            error = json.loads(completed.stderr.strip().splitlines()[-1])
            assert error['status'] == 'rejected' and error['reason'] == '--execute requires independently supplied --goal JSON'
            receipt.update(native_checker_calls=0, certificate=False, reason=error['reason'])
        else:
            assert completed.returncode == 0, completed.stderr
            output = read(stdout)
            assert output['backend'] == 'theory367_live_search_current'
            assert output['automatic_promotions'] == 0 and output['atlas_mutated'] is False
            if item['kind'] == 'planning':
                assert output['result']['mode'] == 'planning-only' and 'result' not in output['result']
                receipt.update(native_checker_calls=0, certificate=False, default_execution=False)
            else:
                receipt.update(validate_positive(item, output['result']['result']))
        save_new('cli-' + item['id'] + '-receipt-v1.json', receipt)
        print(json.dumps(receipt, sort_keys=True), flush=True)
        return receipt
    # Independent frozen CLI demonstrations only. All paths already exist.
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(run, c) for c in cases]
        results = [future.result() for future in as_completed(futures)]
    verify_refinement()
    save_new('actual-cli-refinement-receipt-v1.json', dict(schema='Theory367ActualCLIRefinementReceipt-v1',
        freeze=pin(OUT / 'execution-refinement-freeze-v1.json'), cases=results,
        all_expected_controls_passed=True, automatic_promotions=0))

def native():
    frozen = verify_refinement()
    cases = read(OUT / 'refined-independent-cases-v1.json')
    given = read(OUT / 'refined-all-supplied-inputs-v1.json')
    config = read('theory367-search-current-v2.json')
    sys.path.insert(0, str(ROOT / 'apoly'))
    # Actual installed callable imports only after literal freeze is verified.
    import theory367_search as actual_cli
    import theory367_live_search_current as actual_backend
    by_id = {c['id']: c for c in cases}
    args = actual_cli.cli.parser().parse_args(by_id['planning-default']['argv'][2:])
    assert args.execute is False and args.catalogue is False and args.goal is None and args.checker_budget is None
    assert actual_cli.cli.native_request(args)[2] is None
    (OUT / 'actual-cli-planning-default-arguments.json').write_text(json.dumps(dict(execute=args.execute,
        catalogue=args.catalogue, independent_goal=args.goal, checker_budget=args.checker_budget,
        authority='actual installed CLI argument parser and input validator only'), sort_keys=True, indent=2)+'\n')
    start = time.monotonic()
    owner = actual_backend.AtlasObjectBoundSearch(given=given, use_catalogue=False, config=config['data'])
    receipts = []
    try:
        owner.verify()
        assert len(owner.native._rules) == 427 and len(owner.native._interfaces) == 439
        assert len(owner.native.registry.snapshot()['objects']) == 42
        save_new('actual-owner-seal-receipt-v1.json', dict(schema='Theory367RefinedActualOwnerSeal-v1',
            cold_initialization_seconds=round(time.monotonic()-start,6), native_rules=427,native_interfaces=439,
            supplied_objects=42, sealed_registry_digest=owner._sealed_registry_digest,
            sealed_contract_digest=owner._sealed_contract_digest, source_pins=dict(owner._pins),
            verification_mode='metadata', all_inputs_registered_before_first_seal=True,
            independently_supplied_goals_frozen_before_translation=True, automatic_promotions=0))
        print(json.dumps(dict(owner_ready=True, wall_seconds=round(time.monotonic()-start,6))), flush=True)
        for item in cases:
            if not (item['kind'].startswith('positive') or item['kind'] in ('guard','local-budget')):
                continue
            verify_refinement()
            owner.verify()
            started = time.monotonic()
            # The external goal is read from the separately frozen fixture;
            # translation is only compared to it, never used to construct it.
            goal = deepcopy(item['goal'])
            translated = owner.native.translate(deepcopy(item['request']))
            assert translated['status'] == 'bound' and exact(translated['goal'], goal), item['id']
            packet = owner.native.plan(goal, max_steps=4)
            execution = owner.native.execute(packet, goal=goal, reviewer=REVIEWER, evidence=EVIDENCE, checker_budget=1)
            owner.verify()
            stdout = OUT / ('direct-' + item['id'] + '.stdout.json')
            stdout.write_text(json.dumps(dict(translation=translated, plan=packet, execution=execution), sort_keys=True, indent=2)+'\n')
            outcome = validate_positive(item, execution) if item['kind'].startswith('positive') else validate_guard(item, execution)
            receipt = dict(id=item['id'], authority='actual CURRENT367 sealed native engine; no per-case Source retrieval or CLI claim',
                wall_seconds=round(time.monotonic()-started,6), supplied_occurrence_ids=item['supplied_occurrence_ids'],
                stdout=pin(stdout), stderr=pin(OUT / ('direct-' + item['id'] + '.stderr.txt')), **outcome)
            receipts.append(receipt)
            save_new('direct-' + item['id'] + '-receipt-v1.json', receipt)
            print(json.dumps(receipt, sort_keys=True), flush=True)
        live_case = by_id['zero-checker-budget']
        envelope = owner.propose(deepcopy(live_case['request']), max_steps=4)
        assert envelope['envelope_digest'] in owner._issued
        (OUT / 'genuine-issued-live-envelope.json').write_text(json.dumps(envelope, sort_keys=True, indent=2)+'\n')
        correct_goal = deepcopy(live_case['goal'])
        zero = owner.run(envelope, goal=correct_goal, reviewer=REVIEWER, evidence=EVIDENCE, checker_budget=0)
        assert zero['status'] == 'budget-stop' and zero['checker_calls'] == 0 and zero['certificate'] is None and zero['result'] is None
        (OUT / 'live-zero-checker-budget.json').write_text(json.dumps(zero, sort_keys=True, indent=2)+'\n')
        wrong_goal = read(OUT / 'refined-wrong-independent-live-goal-v1.json')
        try:
            owner.run(envelope, goal=wrong_goal, reviewer=REVIEWER, evidence=EVIDENCE, checker_budget=1)
        except ValueError as error:
            assert str(error) == 'question and independently requested goal differ', str(error)
            wrong = dict(status='rejected', reason=str(error), native_checker_calls=0, certificate=False,
                genuine_issued_envelope_reused=True, independently_supplied_goal=wrong_goal,
                authority='actual CURRENT367 live owner; no separate CLI invocation claimed')
        else:
            raise AssertionError('wrong independent live goal accepted')
        (OUT / 'live-wrong-independent-live-goal.json').write_text(json.dumps(wrong, sort_keys=True, indent=2)+'\n')
        owner.verify()
        save_new('direct-native-refinement-receipt-v1.json', dict(schema='Theory367ActualSealedNativeOperatorControls-v1',
            freeze=pin(OUT / 'execution-refinement-freeze-v1.json'), owner_seal=pin(OUT / 'actual-owner-seal-receipt-v1.json'),
            cases=receipts, positive_cases=14, hostile_guard_or_local_budget_cases=24,
            live_zero_budget=pin(OUT / 'live-zero-checker-budget.json'),
            live_wrong_goal=pin(OUT / 'live-wrong-independent-live-goal.json'),
            genuine_issued_envelope=pin(OUT / 'genuine-issued-live-envelope.json'),
            all_expected_controls_passed=True, owner_failed=False, automatic_promotions=0,
            direct_native_authority_distinct_from_CLI=True, Source_retrieval_for_direct_native_cases=False,
            analytic_geometric_or_universal_proofs_verified=False, old366_backend_replayed=False))
    finally:
        owner.close()
    verify_refinement()

def finalize():
    frozen = verify_refinement()
    partial = read(OUT / 'partial-receipt-v1.json')
    cli_receipt = read(OUT / 'actual-cli-refinement-receipt-v1.json')
    native_receipt = read(OUT / 'direct-native-refinement-receipt-v1.json')
    cli_ids = {c['id'] for c in partial['completed']} | {c['id'] for c in cli_receipt['cases']}
    direct_ids = {c['id'] for c in native_receipt['cases']}
    original = read(OUT / 'freeze.json')
    coverage = []
    for case in original['cases']:
        modes = []
        if case['id'] in cli_ids:
            modes.append('actual CLI with original frozen argv')
        if case['id'] in direct_ids:
            modes.append('one actual sealed CURRENT367 native engine with separately frozen namespaced inputs and goal')
        if case['id'] in ('zero-checker-budget','wrong-independent-live-goal'):
            modes.append('actual live owner with genuine unchanged issued envelope and external frozen goal')
        assert modes, ('omitted original control', case['id'])
        coverage.append(dict(id=case['id'], original_kind=case['kind'], authority_channels=modes))
    assert len(coverage) == 42 and len(native_receipt['cases']) == 38
    save_new('execution-refinement-receipt-v1.json', dict(schema='Theory367OperatorExecutionRefinementReceipt-v1',
        original42freeze=pin(OUT / 'freeze.json'), authorized_refinement_freeze=pin(OUT / 'execution-refinement-freeze-v1.json'),
        preserved_partial_receipt=pin(OUT / 'partial-receipt-v1.json'),
        actual_CLI_receipt=pin(OUT / 'actual-cli-refinement-receipt-v1.json'),
        sealed_native_engine_receipt=pin(OUT / 'direct-native-refinement-receipt-v1.json'),
        original42case_coverage=coverage, all42original_control_behaviors_actually_ran=True,
        actual_CLI_distinct_new_interfaces_demonstrated=4,
        historical_completed_clock_CLI_positives=5, remaining_distinct_interface_CLI_positives=3,
        extra_completed_clock_CLI_outputs_preserved=True, additional_positive_CLI_replays=0,
        actual_native_positive_cases=14, actual_native_hostile_cases=24,
        checker_budget_per_direct_case=1, live_zero_budget_checker_calls=0, live_wrong_goal_checker_calls=0,
        rationale=frozen['rationale'], automatic_promotions=0,
        analytic_geometric_or_universal_proofs_verified=False, old366_backend_replayed=False,
        installed_or_global_or_default_dependency_files_mutated=False,
        filesystem_seal_mutation_tests_executed=False))
    print(json.dumps(dict(complete=True,original_control_behaviors=42,native_positive_cases=14,native_hostile_cases=24,CLI_new_interfaces=4)),flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare','cli','native','finalize'))
    action = parser.parse_args().action
    globals()[action]()
