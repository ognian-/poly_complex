"""Preserve completed frozen checks and resume only the corrected CLI boundary."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {'path': str(path), 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def save(name, value):
    path = OUT / name
    assert not path.exists(), 'Existing evidence must remain unchanged'
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(path.relative_to(ROOT))


plan = read('campaign-code/theory358/review/runtime-plan.json')
assert all(pin(path)['sha256'] == digest for path, digest in plan['pins'].items())
state = 'campaign-code/theory358/search/cli-state-pinned-v2.json'
entry = ROOT / plan['config']['entrypoint']
commands = [
    [str(entry), 'mechanisms', '--state', str(ROOT / state),
     '--round-id', 'T358.documented-recipe', '--limit', '2'],
    [str(ROOT / 'apoly/theory357_search.py'), '--config',
     str(ROOT / 'theory358-baseline-search-current.json'), 'info']]
save('runtime-state-pin-continuation-plan.json', {
    'schema': 'Theory358IndependentStatePinCorrectionPlan-v1',
    'commands': commands, 'corrected_state': pin(state),
    'initial_failed_state_unchanged': pin('campaign-code/theory358/review/runtime-cli-mechanism-state.json'),
    'completed_native_positive_calls_to_replay': 0,
    'completed_original_question_queries_to_replay': 0,
    'automatic_promotions': 0})
loader = [str(Path.home() / '.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2'),
          '--library-path', str(Path.home() / '.local/glibc-runtime/usr/lib/x86_64-linux-gnu')
          + ':' + str(Path.home() / '.local/sage-10.9/lib'), sys.executable]
receipts = []
for index, command in enumerate(commands):
    proc = subprocess.run(loader + command, cwd=ROOT, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr[-1500:]
    result = json.loads(proc.stdout)
    assert type(result['automatic_promotions']) is int and result['automatic_promotions'] == 0
    if index == 1:
        assert result['backend'] == 'theory357_live_search_current'
    receipt = save('runtime-cli-mechanisms-corrected.json' if index == 0
                   else 'runtime-historical357-info.json', result)
    receipts.append({'command': command, 'exit_code': 0, 'receipt': receipt})
    print(json.dumps({'corrected_mechanisms' if index == 0 else 'historical357_info': 'PASS'}), flush=True)

assert all(pin(path)['sha256'] == digest for path, digest in plan['pins'].items()), 'Original active/manual/config pins changed during validation'
positives = []
for row in plan['bindings']:
    binding = row['native_binding']
    path = 'campaign-code/theory358/review/runtime-native-' + binding['profile'] + '.json'
    result = read(path)
    execution = result['execution']
    assert execution['status'] == 'constructed' and execution['checker_calls'] == 1
    assert execution['result']['analysis']['result']['output_sort'] == binding['output_sort']
    positives.append({'profile': binding['profile'], 'output_sort': binding['output_sort'],
                      'checker_calls': 1, 'receipt': pin(path)})
assert len(positives) == 19
queries = read('campaign-code/theory358/review/runtime-full-question-revisit.json')
assert len(queries['queries']) == 64 and queries['native_checker_calls'] == 0
controls_path = 'campaign-code/theory358/review/runtime-hostile-controls.json'
controls = read(controls_path)
assert controls['zero_budget']['checker_calls'] == 0
assert controls['source_card_cast']['checker_calls'] == 1
cli = []
for name in ['info', 'query', 'grammar', 'coordinates']:
    path = 'campaign-code/theory358/review/runtime-cli-' + name + '.json'
    value = read(path)
    assert value['automatic_promotions'] == 0 and value['atlas_mutated'] is False
    cli.append({'command': name, 'exit_code': 0, 'receipt': pin(path)})
cli.append(receipts[0])
save('runtime-execution-summary.json', {
    'schema': 'Theory358IndependentActiveRuntimeValidation-v1',
    'config': plan['config'], 'active_boundary': plan['active_boundary'],
    'all46_bindings_preserved': True, 'old27_native_positive_replays': 0,
    'new19_actual_native_profiles': positives, 'new_positive_checker_calls': 19,
    'hostile_source_card_checker_calls': 1, 'zero_budget_checker_calls': 0,
    'controls': pin(controls_path),
    'full64_question_revisit': pin('campaign-code/theory358/review/runtime-full-question-revisit.json'),
    'cli_results': cli, 'historical357_read_only_info': receipts[1],
    'initial_unpinned_state_guard_rejection': pin('campaign-code/theory358/review/runtime-initial-state-pin-failure.json'),
    'corrected_pinned_state': pin(state),
    'all_original_plan_pins_unchanged_before_root_manual_v2_update': True,
    'automatic_promotions': 0, 'atlas_or_ledger_mutations': False,
    'authority': 'Independent native runtime/retrieval checks with initial fail-closed state-pin rejection preserved and corrected. No broad mathematical or benchmark promotion.'})
save('runtime-original-manual-boundary.json', {
    'schema': 'Theory358IndependentOriginalManualBoundary-v1',
    'all_original_plan_pins_unchanged': True,
    'manual': pin('search-manual.md'), 'config': pin('search-current.json'),
    'physical_active_service': pin('apoly/theory358_services.py'),
    'root_may_now_publish_append_only_corrected_manual_snapshot': True,
    'automatic_promotions': 0})
print(json.dumps({'complete': True, 'new_profiles': 19, 'original_questions': 64,
                  'initial_failure_retained': True, 'corrected_cli': 'PASS'}), flush=True)
