"""Bounded actual CLI supplement, using the seven literal Theory362 recipes.

This advisory harness imports no repository mathematics.  Its only positive
receiver execution is the root-authorized inherited graph dispatch regression.
All new artifacts stay in this script's owned directory.
"""
from datetime import datetime, timezone
import gzip
from hashlib import sha256
import json
from pathlib import Path
import shlex
import subprocess
from time import perf_counter


ROOT = Path(__file__).resolve().parents[5]
OWN = Path(__file__).resolve().parent
MANUAL = ROOT / 'theory362-search-manual-v1.md'
RAW_PATH = OWN / 'raw-receipt-v1.json.gz'
SUMMARY_PATH = OWN / 'parsed-conclusions-v1.json'
ADVISORY_PATH = OWN / 'advisory-v1.md'
assert not any(p.exists() for p in [RAW_PATH, SUMMARY_PATH, ADVISORY_PATH])


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads((ROOT / path).read_text())


def save_json(path, value):
    with path.open('x') as stream:
        stream.write(json.dumps(value, indent=2, sort_keys=True) + '\n')


selected = [
    ('current-conic-query', "query 'conic incidence odd prime generation normalized lattice'"),
    ('current-chiral-query', "query 'smooth chiral entropy Fisher commuting expectations'"),
    ('current-interfaces', 'interfaces --output-sort ActualRootCurveGraphCycleConstruction361'),
    ('current-native-graph', 'native --request search-examples/t361-graph-request.json'),
    ('current-mechanisms', 'mechanisms --state campaign-code/theory358/search/cli-state-pinned-v2.json'),
    ('historical361-info', '--config theory361-search-current-v3.json info'),
    ('historical361-projector-candidate', '--config theory361-search-projector-candidate.json query'),
]
lines = MANUAL.read_text().splitlines()
recipes = []
for label, marker in selected:
    matches = [line for line in lines if line.startswith('./campaign-code/theory361/run-python.sh ') and marker in line]
    assert len(matches) == 1, (label, matches)
    recipes.append((label, matches[0], shlex.split(matches[0])))
assert len(recipes) == 7
assert sum('--execute' in argv for _, _, argv in recipes) == 1

current = read('search-current.json')
historical = read('theory361-search-current-v3.json')
candidate = read('theory361-search-projector-candidate.json')
profile = next(p for p in read('campaign-code/theory361/native-profiles.json')['profiles']
               if p['native_binding']['profile'] == 'graph')
expected_path = profile['expected_output_path']
baseline_paths = [
    'search-current.json', 'theory362-search-current-v1.json',
    'theory362-search-manual-v1.md', 'theory361-search-current-v3.json',
    'theory361-search-projector-candidate.json',
    'campaign-code/theory361/run-python.sh', 'campaign-code/theory358/run-python.sh',
    'apoly/theory362_search.py', 'apoly/theory361_search.py',
    'apoly/theory362_live_search_current.py',
    'theory362-search-revision-dependencies.json',
    'search-examples/t361-graph-request.json', 'search-examples/t361-graph-inputs.json',
    'search-examples/t361-graph-goal.json', expected_path,
    'campaign-code/theory358/search/cli-state-pinned-v2.json',
]
baseline = {path: digest(ROOT / path) for path in baseline_paths}
raw = dict(
    schema='Theory362DocumentedCliRawSupplement-v1',
    authority='advisory bounded software/runtime regression; no mathematical novelty or admission',
    automatic_promotions=0,
    started_utc=utc(),
    git_head=subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT,
                            capture_output=True, text=True, check=True).stdout.strip(),
    script_sha256=digest(Path(__file__)),
    immutable_observation_baseline=baseline,
    execution_bounds=dict(
        command_count=7, positive_receiver_commands=1,
        positive_receiver='root-authorized inherited supplied graph changed-backend dispatch regression',
        mathematical_novelty=False, source_mirror_writes=False,
        authoritative_config_edits=False, atlas_edits=False),
    commands=[])

for label, literal, argv in recipes:
    started = utc()
    tick = perf_counter()
    try:
        completed = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=300)
        stdout, stderr = completed.stdout, completed.stderr
        code, timeout = completed.returncode, False
    except subprocess.TimeoutExpired as error:
        stdout, stderr = error.stdout or b'', error.stderr or b''
        code, timeout = None, True
    item = dict(label=label, historical=label.startswith('historical'), literal_shell_command=literal,
                argv=argv, cwd=str(ROOT), started_utc=started, ended_utc=utc(),
                elapsed_seconds=perf_counter() - tick, exit_code=code, timed_out=timeout,
                stdout=stdout.decode('utf-8', errors='replace'),
                stderr=stderr.decode('utf-8', errors='replace'),
                stdout_bytes=len(stdout), stderr_bytes=len(stderr),
                stdout_sha256=sha256(stdout).hexdigest(), stderr_sha256=sha256(stderr).hexdigest())
    raw['commands'].append(item)
    print(json.dumps({key: item[key] for key in ['label', 'exit_code', 'elapsed_seconds', 'stdout_bytes', 'stderr_bytes']}), flush=True)

raw['ended_utc'] = utc()
raw['observation_baseline_unchanged'] = {
    path: digest(ROOT / path) == old for path, old in baseline.items()}
with RAW_PATH.open('xb') as stream:
    with gzip.GzipFile(filename='', mode='wb', fileobj=stream, mtime=0) as compressed:
        compressed.write((json.dumps(raw, indent=2, sort_keys=True) + '\n').encode())

checks, conclusions = [], []


def check(name, okay, **details):
    checks.append(dict(name=name, status='PASS' if okay else 'FAIL', **details))


check('all observed pinned paths unchanged by supplement',
      all(raw['observation_baseline_unchanged'].values()), paths=len(baseline))
for item in raw['commands']:
    label = item['label']
    row = dict(label=label, historical=item['historical'], exit_code=item['exit_code'],
               elapsed_seconds=item['elapsed_seconds'])
    check(label + ': successful process', item['exit_code'] == 0 and not item['timed_out'],
          stderr_bytes=item['stderr_bytes'])
    try:
        packet = json.loads(item['stdout'])
    except (ValueError, TypeError) as error:
        check(label + ': JSON envelope', False, reason=str(error))
        conclusions.append(row)
        continue
    expected = candidate if label == 'historical361-projector-candidate' else historical if item['historical'] else current
    check(label + ': actual configured backend/data',
          packet.get('backend') == expected['backend'] and packet.get('data') == expected['data'])
    check(label + ': zero promotions and no atlas mutation',
          type(packet.get('automatic_promotions')) is int and packet['automatic_promotions'] == 0
          and packet.get('atlas_mutated') is False)
    result = packet['result']
    row.update(backend=packet['backend'], data=packet['data'], automatic_promotions=packet['automatic_promotions'],
               atlas_mutated=packet['atlas_mutated'], result_keys=sorted(result))
    if label in ['current-conic-query', 'current-chiral-query']:
        check(label + ': current root/source context',
              result.get('current_root_adjudication') == current['current_root_adjudication']
              and result.get('current_source_context_manifest') == current['source_context_manifest'])
        check(label + ': source query remains advisory',
              result.get('automatic_promotions') == 0
              and result.get('continuation_authority_boundary', {}).get('new_native_rules') == 0
              and result.get('continuation_authority_boundary', {}).get('written_recipes_are_native_ports') is False)
        row.update(current_root_adjudication=result.get('current_root_adjudication'),
                   current_source_context_manifest=result.get('current_source_context_manifest'),
                   metadata_keys=sorted(result.get('metadata', {})),
                   external_candidate_count=len(result.get('reviewed_external_source_candidates', {}).get('portfolio', [])),
                   exact_original_context_rows=len(result.get('retained_question_context', {}).get('rows', [])))
    elif label == 'current-native-graph':
        execution = result['result']
        row.update(actual_execution_status=execution.get('status'), checker_calls=execution.get('checker_calls'))
        check(label + ': actual constructed status, independent of accepted statuses', execution.get('status') == 'constructed')
        check(label + ': exactly one checker call', execution.get('checker_calls') == 1)
        actual = execution.get('result', {}).get('analysis', {}).get('result')
        check(label + ': exact inherited root expected graph receipt', actual == read(expected_path),
              expected_path=expected_path, expected_sha256=baseline[expected_path])
        row.update(expected_output_path=expected_path, exact_root_expected_output_equal=actual == read(expected_path))
    elif label == 'current-interfaces':
        row.update(matched_before_cap=result.get('matched_before_cap'), matches_count=len(result.get('matches', [])))
    elif label == 'current-mechanisms':
        row.update(mechanism_result_keys=sorted(result))
    elif label == 'historical361-info':
        check(label + ': frozen historical data reported', result.get('data') == historical['data'])
    elif label == 'historical361-projector-candidate':
        preserved = 't361-cm-rational-projector-successor' in item['stdout']
        check(label + ': original guarded candidate packet remains visible', preserved)
        row.update(guarded_candidate_id_visible=preserved,
                   authority='historical advisory candidate view; current362 adjudication is separate')
    conclusions.append(row)

summary = dict(
    schema='Theory362DocumentedCliSupplementConclusions-v1',
    authority=raw['authority'], automatic_promotions=0,
    script=str(Path(__file__).relative_to(ROOT)), script_sha256=raw['script_sha256'],
    raw_receipt=dict(path=str(RAW_PATH.relative_to(ROOT)), sha256=digest(RAW_PATH)),
    command_count=len(conclusions), current_command_count=5, historical_command_count=2,
    native_constructor_commands=1, mathematical_novelty=False,
    checks=checks, conclusions=conclusions,
    status='PASS' if all(c['status'] == 'PASS' for c in checks) else 'FAIL',
    residuals=['Historical Theory361 commands preserve historical configuration and authority; they do not replace current362.',
               'The sole positive graph run checks changed-backend dispatch against an inherited exact receipt; it proves no new mathematics.',
               'Query, interfaces and mechanisms results are advisory and cannot supply absent native operands or promote claims.'])
save_json(SUMMARY_PATH, summary)
graph = next(row for row in conclusions if row['label'] == 'current-native-graph')
ADVISORY_PATH.write_text(
    '# Theory362 documented CLI supplement\n\n'
    f"Status: **{summary['status']}**. Seven exact literal manual commands ran: five current362 commands and two historical361 commands. "
    'The documented wrapper and command argv are preserved in the compressed raw receipt.\n\n'
    f"The root-authorized inherited graph dispatch returned actual `{graph.get('actual_execution_status')}` with "
    f"`checker_calls={graph.get('checker_calls')}`; exact root expected output equality is "
    f"`{graph.get('exact_root_expected_output_equal')}`. Its accepted-status list was not used to infer construction. "
    'This is a software compatibility regression, with no mathematical novelty or promotion.\n\n'
    'Every successful envelope retains automatic promotions zero and atlas mutation false. Historical commands remain marked historical and use their matching frozen configurations. '
    'Source mirrors and authoritative configuration/math records were not edited.\n\n'
    '[Raw receipt](raw-receipt-v1.json.gz) · [Parsed conclusions](parsed-conclusions-v1.json) · '
    '[Harness](documented_cli_review_v1.py)\n')
print(json.dumps(dict(event='SUPPLEMENT_COMPLETE', status=summary['status'],
                      checks=len(checks), failed_checks=[c['name'] for c in checks if c['status'] != 'PASS'],
                      raw_receipt=str(RAW_PATH.relative_to(ROOT)), parsed_conclusions=str(SUMMARY_PATH.relative_to(ROOT)))), flush=True)
raise SystemExit(0 if summary['status'] == 'PASS' else 1)
