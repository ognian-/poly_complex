"""Main-invoked validation; authoring this file is not an execution receipt.

Invoke with the repository's Sage launcher.  --check-plan is read-only and does
not import or execute production search.  Diagnostic modes print receipts but
do not freeze them.  Only --run-final freezes theory328-validation-runs.json,
after all mathematics tests, eight Lean kernels, and fifteen current CLI probes
pass against an unchanged, published configuration and dependency closure.
No mode activates a backend, changes an atlas, or promotes mathematical claims.
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

from theory257_adjudication import ROOT, file_sha, install, json_data


CONFIG = 'theory328-current-config.json'
MANUAL = 'theory328-search-manual-snapshot.md'
RECEIPT = 'theory328-validation-runs.json'
ENTRYPOINT = 'apoly/theory328_search.py'
FORMAL_PATH = 'env-lean/EnvLean/Theory328Core.lean'
FORMAL_SUPPORT = ('lean-env.sh', 'env-lean/lean-toolchain',
                  'env-lean/lakefile.toml', 'env-lean/lake-manifest.json')
ACTIVATION = 'theory328-runtime-activation.json'
MANUAL_TEST = 'tests/test_search_manual.py'  # The actual inherited file name.
CHART_REQUEST = 'search-examples/t324-chart.json'
FORMAL_KERNELS = (
    'complete_comparison_sound', 'complete_comparison_reconstruction',
    'primitive_cubic_square', 'plane_block_nonsingular',
    'quadric_coefficient_half', 'central_end_chern',
    'linear_avoided_crossing', 'full_panel_necessary',
)
NATIVE_CASE_NAMES = (
    'cubic-plane-compiler', 'quadric-cycle-compiler',
    'minimum-incident-filling', 'marked-graph-fibre-fold',
    'nearzero-cluster-green', 'nonabelian-cover-log',
    'nonperfect-Artin-realization', 'native-relative-membrane',
    'projective-stack-metric',
)
SELECTED_INTERFACE = NATIVE_CASE_NAMES[0]
SELECTED_OUTPUT_SORT = 'NativeFullCubicPlaneClass'
SELECTED_COORDINATE = 'coord-t328-Fermat-span'
REQUIRED_CAMPAIGN_TESTS = (
    'tests/test_theory328_artin.py', 'tests/test_theory328_compiler.py',
    'tests/test_theory328_incident.py', 'tests/test_theory328_marked.py',
    'tests/test_theory328_spectral.py', 'tests/test_theory328_trace.py',
    'apoly/test_theory328_hodge.py', 'apoly/test_theory328_geometric.py',
)
BASELINE_COMMIT = 'be948d40a09af157bb23d0d8cbea1f9b420e8962'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads((ROOT/path).read_text())


def require_files(paths):
    missing = sorted({str(path) for path in paths if not (ROOT/path).is_file()})
    require(not missing, 'pending required validation artifacts: ' + ', '.join(missing))


def pins(paths):
    return [{'path': path, 'sha256': file_sha(ROOT/path)} for path in sorted(set(paths))]


def unchanged(before):
    require(before == pins(row['path'] for row in before),
            'validation inputs changed during execution; no final receipt frozen')


def campaign_test_paths():
    """Include new campaign tests; do not hard-code a stale 59/60-test total."""
    paths = sorted(str(path.relative_to(ROOT))
                   for path in (ROOT/'tests').glob('test_theory328_*.py'))
    paths += ['apoly/test_theory328_hodge.py', 'apoly/test_theory328_geometric.py']
    require_files(REQUIRED_CAMPAIGN_TESTS + (MANUAL_TEST,))
    require(set(REQUIRED_CAMPAIGN_TESTS) <= set(paths), 'campaign test inventory lost a required suite')
    return paths


def execution_env():
    env = dict(os.environ)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['PYTHONPATH'] = str(ROOT/'apoly') + (os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    return env


def run_command(name, command):
    started = datetime.now(timezone.utc).isoformat()
    start = perf_counter()
    result = subprocess.run(command, cwd=ROOT, env=execution_env(),
                            text=True, capture_output=True)
    command_inputs = [str(Path(arg).relative_to(ROOT)) for arg in command
                      if arg.startswith(str(ROOT)+os.sep) and Path(arg).is_file()]
    return {'name': name, 'command': command, 'cwd': str(ROOT),
            'started_at_utc': started, 'wall_seconds': perf_counter()-start,
            'exit_code': result.returncode, 'stdout': result.stdout,
            'stderr': result.stderr, 'output': result.stdout+result.stderr,
            'pins': pins(command_inputs)}


def passed_command(run):
    require(run['exit_code'] == 0,
            run['name']+' failed:\n'+run['stdout']+'\n'+run['stderr'])


def snapshot_check():
    """Missing publication or a still-current parent is pending, not a pass."""
    require_files([CONFIG, MANUAL, 'search-current.json', 'search-manual.md', ENTRYPOINT,
                   'theory328-publication-spec.json', 'theory328-publication-v1.json',
                   ACTIVATION, CHART_REQUEST])
    require((ROOT/'search-current.json').read_bytes() == (ROOT/CONFIG).read_bytes(),
            'current config differs from the campaign snapshot')
    require((ROOT/'search-manual.md').read_bytes() == (ROOT/MANUAL).read_bytes(),
            'current manual differs from the campaign snapshot')
    configuration = read(CONFIG)
    from theory328_live_search_current import CURRENT
    require(configuration['backend'] == 'theory328_live_search_current', 'wrong current backend')
    require(configuration['data'] == CURRENT, 'wrong published Theory328 data paths')
    require(configuration['entrypoint'] == ENTRYPOINT, 'wrong current CLI entrypoint')
    require(configuration['automatic_promotions'] == 0, 'configuration permits automatic promotion')
    require_files(configuration['data'].values())
    from theory328_services import DEPENDENCY_PATH, verify
    require_files([DEPENDENCY_PATH])
    verify()
    # Do not guess v1: the reviewed service currently names an append-only v2 closure.
    return configuration, DEPENDENCY_PATH


def current_manual_recipes():
    section = (ROOT/MANUAL).read_text().split('Previous extension:', 1)[0]
    require('Current extension: **Theory328**' in section, 'manual still names a parent campaign')
    require(ENTRYPOINT in section, 'manual does not document the current entrypoint')
    query = re.search(r'\bquery\s+"([^"\n]+)"\s+--limit\s+(\d+)', section)
    require(query is not None, 'current manual query recipe missing')
    normalized = ' '.join(section.split())
    require('grammar --output-sort '+SELECTED_OUTPUT_SORT+' --limit 2' in normalized,
            'reviewed grammar recipe differs from the current manual')
    require('coordinates --id '+SELECTED_COORDINATE+' --limit 2' in normalized,
            'reviewed coordinate recipe differs from the current manual')
    require('chart --request '+CHART_REQUEST in normalized, 'manual chart recipe missing')
    require('interfaces --output-sort '+SELECTED_OUTPUT_SORT in normalized
            and 'search-examples/t328-'+SELECTED_INTERFACE+'-inputs.json' in normalized,
            'manual selected native interface recipe missing')
    require('--checker-budget 1' in normalized and '--execute' in normalized,
            'manual explicit native execution recipe missing')
    return query.group(1), query.group(2)


def cli_cases():
    from theory328_interfaces import SPECS
    require(tuple(row[0] for row in SPECS) == NATIVE_CASE_NAMES,
            'native cases differ from the reviewed nine interfaces')
    specification = read('theory328-publication-spec.json')
    require(any(row[0] == 'Fermat-span' for row in specification['coordinates']),
            'selected coordinate is not in the publication specification')
    require(SPECS[0][2] == SELECTED_OUTPUT_SORT, 'selected output differs from the reviewed interface')
    question, limit = current_manual_recipes()

    def example(name, suffix):
        return str(ROOT/f'search-examples/t328-{name}-{suffix}.json')

    cases = [
        ('info', ['info']), ('query', ['query', question, '--limit', limit]),
        ('grammar', ['grammar', '--output-sort', SELECTED_OUTPUT_SORT, '--limit', '2']),
        ('coordinates', ['coordinates', '--id', SELECTED_COORDINATE, '--limit', '2']),
        ('chart', ['chart', '--request', str(ROOT/CHART_REQUEST)]),
        ('interfaces', ['interfaces', '--output-sort', SELECTED_OUTPUT_SORT,
                        '--given', example(SELECTED_INTERFACE, 'inputs'), '--limit', '2']),
    ]
    for name, _, _, _ in SPECS:
        cases.append(('native-'+name, ['native', '--request', example(name, 'request'),
            '--given', example(name, 'inputs'), '--execute', '--goal', example(name, 'goal'),
            '--reviewer', 'Theory328 main', '--evidence',
            'reviewed literal receiver; negative/source-scoped flags and independent goal retained',
            '--checker-budget', '1']))
    require(len(cases) == 15, 'expected six public recipes and nine explicit native probes')
    require_files([f'search-examples/t328-{name}-{suffix}.json'
                   for name in NATIVE_CASE_NAMES for suffix in ('request', 'inputs', 'goal')])
    return cases


def validation_sources(configuration=None, dependency_path=None):
    paths = campaign_test_paths() + [MANUAL_TEST, FORMAL_PATH,
                                    'apoly/theory328_validation_run.py'] + list(FORMAL_SUPPORT)
    paths += [str(path.relative_to(ROOT)) for path in (ROOT/'apoly').glob('theory328_*.py')]
    if configuration is not None:
        paths += [CONFIG, MANUAL, 'search-current.json', 'search-manual.md',
                  'theory328-publication-spec.json', 'theory328-publication-v1.json',
                  ACTIVATION, CHART_REQUEST, dependency_path]
        paths += list(configuration['data'].values())
        paths += [row['path'] for row in read(dependency_path)['pins']]
        paths += [f'search-examples/t328-{name}-{suffix}.json'
                  for name in NATIVE_CASE_NAMES for suffix in ('request', 'inputs', 'goal')]
    require_files(paths)
    return pins(paths)


def test_inventory(paths):
    """Discover concrete unittest IDs with the actual invoking Sage interpreter."""
    code = '''import json, sys, unittest
from pathlib import Path
from sage.env import SAGE_VERSION
inventory = []
def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item.id()
for name in sys.argv[1:]:
    path = Path(name)
    loader = unittest.TestLoader()
    suite = loader.discover(str(path.parent), pattern=path.name, top_level_dir=str(path.parent))
    if loader.errors:
        raise RuntimeError("\\n".join(loader.errors))
    inventory.append({"path": name, "ids": sorted(flatten(suite))})
print(json.dumps({"inventory": inventory, "python": sys.version,
                  "executable": sys.executable, "sage_version": SAGE_VERSION}))
'''
    run = run_command('test-inventory-and-Sage-runtime',
                      [sys.executable, '-c', code] + [str(ROOT/path) for path in paths])
    passed_command(run)
    discovered = json.loads(run['stdout'])
    all_ids = []
    for path, row in zip(paths, discovered['inventory']):
        require(row['path'] == str(ROOT/path), 'unexpected test discovery path')
        row['path'] = path
        require(row['ids'], 'empty suite: '+path)
        all_ids += row['ids']
    require(len(discovered['inventory']) == len(paths), 'test discovery lost a suite')
    require(len(all_ids) == len(set(all_ids)), 'duplicate unittest IDs across campaign/manual suites')
    return discovered, run


def mathematics_tests():
    paths = campaign_test_paths() + [MANUAL_TEST]
    discovered, inventory_run = test_inventory(paths)
    runs = []
    for row in discovered['inventory']:
        path = ROOT/row['path']
        command = [sys.executable, '-m', 'unittest', 'discover', '-s', str(path.parent),
                   '-p', path.name, '-t', str(path.parent), '-v']
        run = run_command(row['path'], command)
        passed_command(run)
        output = run['stdout'] + run['stderr']
        count = re.search(r'Ran (\d+) tests?\b', output)
        require(count is not None and output.rstrip().endswith('OK'),
                row['path']+' missing a successful, unskipped unittest summary:\n'+output)
        observed_ids = sorted(re.findall(r'^\S+ \(([^()\n]+)\)', output, re.MULTILINE))
        require(observed_ids == row['ids'], row['path']+' executed a different unittest inventory')
        observed = int(count.group(1))
        require(observed == len(row['ids']), row['path']+' unittest count differs from frozen discovery')
        run.update({'observed_tests': observed, 'expected_test_ids': row['ids'],
                    'pins': pins([row['path']]),
                    'scope': ('inherited maintained CLI-boundary fixture tests; not native Theory328 execution'
                              if row['path'] == MANUAL_TEST else 'campaign mathematics and hostile controls')})
        runs.append(run)
        print('PASS', row['path'], observed, 'tests', file=sys.stderr, flush=True)
    return {'discovery_run': inventory_run, 'runtime': {key: discovered[key]
            for key in ('python', 'executable', 'sage_version')}, 'runs': runs,
            'actual_total_test_count': sum(run['observed_tests'] for run in runs),
            'campaign_tests': sum(run['observed_tests'] for run in runs if run['name'] != MANUAL_TEST),
            'manual_fixture_tests': next(run['observed_tests'] for run in runs if run['name'] == MANUAL_TEST)}


def formal_kernels():
    require_files(list(FORMAL_SUPPORT)+[FORMAL_PATH])
    command = [str(ROOT/'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory328Core.lean']
    run = run_command('eight-selective-Lean-kernels', command)
    passed_command(run)
    output = run['stdout']+run['stderr']
    require('sorryAx' not in output, 'Lean reported a sorry axiom')
    require(all('Theory328.'+name in output for name in FORMAL_KERNELS),
            'one or more requested Lean axiom reports missing')
    run['pins'] = pins(list(FORMAL_SUPPORT)+[FORMAL_PATH])
    print('PASS eight selective Lean kernels', file=sys.stderr, flush=True)
    return {'kernel_count': len(FORMAL_KERNELS), 'kernel_names': list(FORMAL_KERNELS),
            'source': {'path': FORMAL_PATH, 'sha256': file_sha(ROOT/FORMAL_PATH)}, 'runs': [run],
            'scope': 'stable finite comparison, quadratic, Chern and inequality kernels only; '
                     'not Chow/Hodge realizability, global Abel-strip normalization, full native '
                     'all-arity coherence, analytic logarithmic limits or smooth metric gluing'}


def validate_cli_response(name, response, configuration, args=None):
    require(response['schema'] == 'AtlasSearchOperatorResult-v1', name+' wrong CLI schema')
    require(response['command'] == ('native' if name.startswith('native-') else name),
            name+' wrong CLI command')
    require(response['backend'] == configuration['backend'] and response['data'] == configuration['data'],
            name+' did not use the published current data')
    require(response['configuration'] == {'path': str(ROOT/CONFIG), 'sha256': file_sha(ROOT/CONFIG)},
            name+' did not report the frozen configuration hash')
    require(response['automatic_promotions'] == 0 and response['atlas_mutated'] is False,
            name+' violated the authority boundary')
    result = response['result']
    if name.startswith('native-'):
        interface = name.removeprefix('native-')
        goal = read(f'search-examples/t328-{interface}-goal.json')
        require(result['mode'] == 'explicit-native-execution'
                and result['result']['status'] == 'constructed' and result['checker_budget'] == 1,
                name+' lacked an explicit native construction with its exact checker budget')
        require(result['result']['goal'] == goal
                and result['envelope']['construction_plan']['goal'] == goal,
                name+' lost its independent supplied goal')
    elif name == 'info':
        require(result['backend_declared_current'] == configuration['data'], 'info backend CURRENT mismatch')
        require(result['default_execution'] is False and result['catalogue_default'] is False,
                'info changed explicit execution/catalogue defaults')
        require(result['data_pins'] == {key: {'path': path, 'sha256': file_sha(ROOT/path)}
                                       for key, path in configuration['data'].items()}, 'info data hash mismatch')
    elif name == 'query':
        question = args[1] if args is not None else current_manual_recipes()[0]
        require(result['question'] == question and result['automatic_promotions'] == 0,
                'query lost the actual documented question or retrieval authority boundary')
        require(result['global_coverage']['pins']['atlas_manifest_sha256']
                == file_sha(ROOT/configuration['data']['atlas']), 'query used the wrong atlas')
    elif name == 'grammar':
        require(any(row.get('declaration', {}).get('output_sort') == SELECTED_OUTPUT_SORT
                    for row in result.get('matches', [])), 'grammar lacks the selected native declaration')
    elif name == 'coordinates':
        require(any(row.get('declaration', {}).get('id') == SELECTED_COORDINATE
                    for row in result.get('matches', [])), 'coordinates lacks the selected current record')
    elif name == 'chart':
        require(result['driver'] == 'common-atlas-search/v3'
                and result['atlas_root'] == file_sha(ROOT/configuration['data']['atlas']),
                'chart did not route through the inherited current-data advisory driver')
    elif name == 'interfaces':
        require(result.get('output_sort') == SELECTED_OUTPUT_SORT
                and SELECTED_INTERFACE in result.get('matched_interfaces', []),
                'interfaces lacks the selected supplied interface')
        require(any(row.get('request', {}).get('interface') == SELECTED_INTERFACE
                    and row.get('translation', {}).get('status') == 'bound'
                    and row.get('translation', {}).get('goal', {}).get('output_type') == SELECTED_OUTPUT_SORT
                    for row in result.get('requests', [])), 'interfaces lacks a bound selected request')
        require(result.get('checker_calls') == 0, 'interface discovery executed a native checker')


def cli_runs(configuration, names=None):
    from theory328_services import verify
    verify()
    cases = cli_cases()
    if names is not None:
        require(set(names) <= {name for name, _ in cases}, 'unknown CLI validation case')
        cases = [(name, args) for name, args in cases if name in names]
    base = [sys.executable, str(ROOT/ENTRYPOINT), '--config', str(ROOT/CONFIG)]

    def run_case(item):
        name, args = item
        run = run_command(name, base+args)
        passed_command(run)
        response = json.loads(run['stdout'])
        validate_cli_response(name, response, configuration, args)
        run['response'] = response
        verify()
        run['scope'] = ('literal supplied analysis ran; negative and conditional inner flags are retained, '
                        'not automatically promoted mathematics' if name.startswith('native-')
                        else 'actual maintained current CLI recipe; discovery/chart remain advisory')
        print('PASS CLI', name, file=sys.stderr, flush=True)
        return run

    with ThreadPoolExecutor(max_workers=3) as pool:
        runs = list(pool.map(run_case, cases))
    verify()
    return {'public_recipe_count': sum(not run['name'].startswith('native-') for run in runs),
            'native_constructor_count': sum(run['name'].startswith('native-') for run in runs),
            'runs': runs}


def execute(mode, names=None):
    """Only the explicit final mode installs one append-only combined receipt."""
    final = mode == '--run-final'
    if final:
        require(not (ROOT/RECEIPT).exists(), 'final receipt already frozen; inspect it rather than replaying')
    needs_cli = mode in ('--run-final', '--cli', '--cli-only')
    configuration, dependency_path = snapshot_check() if needs_cli else (None, None)
    if needs_cli:
        cli_cases()  # Validate all reviewed examples/manual recipes before spending test budget.
    before = validation_sources(configuration, dependency_path)
    started = datetime.now(timezone.utc).isoformat()
    start = perf_counter()
    receipt = {'schema': 'Theory328ValidationRuns-v1', 'mode': mode, 'baseline_commit': BASELINE_COMMIT,
               'started_at_utc': started, 'cwd': str(ROOT), 'invoking_python': sys.executable,
               'source_pins': before, 'automatic_promotions': 0, 'atlas_mutated': False}
    if mode in ('--run-final', '--tests-formal'):
        receipt['tests'] = mathematics_tests()
        receipt['actual_total_test_count'] = receipt['tests']['actual_total_test_count']
    if mode in ('--run-final', '--tests-formal', '--formal-only'):
        receipt['formal'] = formal_kernels()
    if needs_cli:
        receipt['configuration'] = configuration
        receipt['runtime_dependency_path'] = dependency_path
        receipt['cli'] = cli_runs(configuration, names)
        snapshot_check()
    unchanged(before)
    receipt['wall_seconds'] = perf_counter()-start
    receipt['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
    receipt['status'] = 'passed'
    receipt['frozen_final_receipt'] = final
    if final:
        # Recheck immediately before the append-only installation; failed or partial runs
        # never become a success receipt, and diagnostic modes create no receipt files.
        require(not (ROOT/RECEIPT).exists(), 'another run froze the final receipt while this run was active')
        unchanged(before)
        install(RECEIPT, json_data(receipt))
        print('PASS final validation frozen at '+str(ROOT/RECEIPT))
    else:
        print(json.dumps(receipt, indent=2, sort_keys=True))
    return receipt


def check_plan():
    """Safe before publication: file inventory only, no production CLI import/run."""
    paths = campaign_test_paths()
    print(json.dumps({'schema': 'Theory328ValidationPlan-v1', 'production_cli_executed': False,
        'receipt_installed': False, 'campaign_test_paths': paths, 'manual_test_path': MANUAL_TEST,
        'test_source_pins': pins(paths+[MANUAL_TEST]), 'formal_path': FORMAL_PATH,
        'formal_kernels': list(FORMAL_KERNELS), 'public_recipes':
        ['info', 'query (literal published manual)', 'grammar', 'coordinates', 'chart', 'interfaces'],
        'native_cases': list(NATIVE_CASE_NAMES), 'expected_cli_probe_count': 15,
        'pending_publication_files': [path for path in (CONFIG, MANUAL,
            'theory328-publication-v1.json', ACTIVATION) if not (ROOT/path).is_file()],
        'authority': 'runner plan only; not a validation receipt', 'automatic_promotions': 0},
        indent=2, sort_keys=True))


if __name__ == '__main__':
    arguments = sys.argv[1:]
    if arguments == ['--check-plan']:
        check_plan()
    elif arguments in (['--run-final'], ['--tests-formal'], ['--formal-only'], ['--cli']):
        execute(arguments[0])
    elif arguments[:1] == ['--cli-only'] and arguments[1:]:
        execute('--cli-only', arguments[1:])
    else:
        raise SystemExit('usage: theory328_validation_run.py --check-plan | --run-final | '
                         '--tests-formal | --formal-only | --cli | --cli-only NAME ...')
