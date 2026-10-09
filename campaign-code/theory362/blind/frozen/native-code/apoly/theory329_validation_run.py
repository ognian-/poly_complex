"""Main-invoked execution harness; authoring it is not a validation receipt.

Run with the repository's Sage interpreter.  --check-plan is a read-only source
inventory and never imports production search.  Diagnostic modes print actual
runs without installing evidence.  Only --run-final freezes the combined
append-only receipt, after published current recipes, mathematics, and eight
selective Lean kernels pass against unchanged inputs.  No mode activates a
backend, edits the atlas, or promotes a mathematical claim.
"""
import ast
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
from theory329_runtime_revision import ACTIVATION_PATH, NATIVE_PROBES_PATH, DEPENDENCY_PATH


CONFIG = 'theory329-current-config.json'
MANUAL = 'theory329-search-manual-snapshot.md'
RECEIPT = 'theory329-validation-runs.json'
ENTRYPOINT = 'apoly/theory329_search.py'
FORMAL_PATH = 'env-lean/EnvLean/Theory329Core.lean'
FORMAL_SUPPORT = ('lean-env.sh', 'env-lean/lean-toolchain',
                  'env-lean/lakefile.toml', 'env-lean/lake-manifest.json')
ACTIVATION = ACTIVATION_PATH
PUBLICATION_SPEC = 'theory329-publication-spec-v2.json'
PUBLICATION = 'theory329-publication-v1.json'
NATIVE_PROBES = NATIVE_PROBES_PATH
BASELINE = 'theory329-baseline.json'
MANUAL_TEST = 'tests/test_search_manual.py'
CHART_REQUEST = 'search-examples/t324-chart.json'
FORMAL_KERNELS = (
    'scroll_comparison_inverse', 'scroll_gram_nonsingular',
    'scroll_normal_chern', 'primitive_scroll_square',
    'marked_cap_orientation', 'fracture_kernel',
    'inverse_contracts', 'boundary_homotopy_kernel',
)
NATIVE_SPECS = (
    ('nonlinear-scroll-producer', 'NonlinearScrollInput', 'NativeScrollProducerSpan'),
    ('proper-section-trace', 'ProperSectionTraceInput', 'NativeWork2SectionTrace'),
    ('marked-chain-cap-push', 'MarkedChainCapInput', 'NativeMarkedCapChain'),
    ('regulator-higher-comparison', 'RegulatorHigherInput', 'NativeRegulatorHigherComparison'),
    ('patch-supported-Green', 'PatchSupportedGreenInput', 'NativePatchRangeGreen'),
    ('completion-fracture-cone', 'CompletionFractureInput', 'NativeCompletionFractureCone'),
)
NATIVE_CASE_NAMES = tuple(row[0] for row in NATIVE_SPECS)
SELECTED_INTERFACE = NATIVE_CASE_NAMES[0]
SELECTED_OUTPUT_SORT = NATIVE_SPECS[0][2]
SELECTED_COORDINATE = 'coord-t329-scroll-Gram'
SELECTED_QUESTION = 'nonlinear scroll native section trace completion fracture'
REQUIRED_CAMPAIGN_TESTS = (
    'tests/test_theory329_scroll.py', 'tests/test_theory329_work2.py',
    'tests/test_theory329_metric.py', 'tests/test_theory329_completion.py',
    'apoly/test_theory329_hodge.py',
)
RUNNER_SUPPORT = ('apoly/theory257_adjudication.py', 'apoly/theory324_search.py',
                  'apoly/atlas_search.py')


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
    """Discover current suites; no stale or artificially inflated test total."""
    paths = sorted(str(path.relative_to(ROOT))
                   for path in (ROOT/'tests').glob('test_theory329_*.py'))
    paths += ['apoly/test_theory329_hodge.py']
    require_files(REQUIRED_CAMPAIGN_TESTS + (MANUAL_TEST,))
    require(set(REQUIRED_CAMPAIGN_TESTS) <= set(paths), 'campaign test inventory lost a required suite')
    return paths


def code_checks():
    """Source checks are a plan constraint, not an execution or proof receipt."""
    path = 'apoly/theory329_interfaces.py'
    require_files([path, FORMAL_PATH, BASELINE])
    tree = ast.parse((ROOT/path).read_text(), filename=path)
    assignment = next((node.value for node in tree.body if isinstance(node, ast.Assign)
                       and any(isinstance(t, ast.Name) and t.id == 'SPECS' for t in node.targets)), None)
    require(isinstance(assignment, (ast.Tuple, ast.List)), 'literal public SPECS inventory missing')
    declarations = tuple(tuple(ast.literal_eval(value) for value in row.elts[:3])
                         for row in assignment.elts)
    require(declarations == NATIVE_SPECS, 'public interface names or sorts differ from reviewed six')
    source = (ROOT/FORMAL_PATH).read_text()
    theorem_names = tuple(re.findall(r'^theorem\s+(\w+)\b', source, re.MULTILINE))
    reports = tuple(re.findall(r'^#print axioms Theory329\.(\w+)\s*$', source, re.MULTILINE))
    require(theorem_names == FORMAL_KERNELS and reports == FORMAL_KERNELS,
            'selective Lean declaration/axiom-report inventory differs from reviewed eight')
    require(re.fullmatch(r'[0-9a-f]{40}', read(BASELINE)['commit']) is not None,
            'baseline commit is not a full pinned commit')
    return {'public_interface_declarations': [list(row) for row in declarations],
            'formal_kernel_names': list(theorem_names), 'formal_axiom_report_names': list(reports),
            'authority': 'static source inventory only; actual commands separately required'}


def execution_env():
    env = dict(os.environ)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['PYTHONHASHSEED'] = '0'
    env['PYTHONPATH'] = str(ROOT/'apoly') + (os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    return env


def run_command(name, command):
    started = datetime.now(timezone.utc).isoformat()
    start = perf_counter()
    print('RUN', name, file=sys.stderr, flush=True)
    process = subprocess.Popen(command, cwd=ROOT, env=execution_env(),
                               text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while True:
        try:
            stdout, stderr = process.communicate(timeout=30)
            break
        except subprocess.TimeoutExpired:
            print('RUNNING', name, '%0.1fs' % (perf_counter()-start), file=sys.stderr, flush=True)
    command_inputs = [str(Path(arg).relative_to(ROOT)) for arg in command
                      if arg.startswith(str(ROOT)+os.sep) and Path(arg).is_file()]
    return {'name': name, 'command': command, 'cwd': str(ROOT),
            'started_at_utc': started, 'wall_seconds': perf_counter()-start,
            'exit_code': process.returncode, 'stdout': stdout, 'stderr': stderr,
            'output': stdout+stderr, 'pins': pins(command_inputs),
            'environment_overrides': {'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONHASHSEED': '0',
                                      'PYTHONPATH_prefix': str(ROOT/'apoly')}}


def passed_command(run):
    require(run['exit_code'] == 0,
            run['name']+' failed:\n'+run['stdout']+'\n'+run['stderr'])


def snapshot_check():
    """A parent backend or an unreviewed closure is pending, never a pass."""
    require_files([CONFIG, MANUAL, 'search-current.json', 'search-manual.md', ENTRYPOINT,
                   PUBLICATION_SPEC, PUBLICATION, NATIVE_PROBES, ACTIVATION, CHART_REQUEST])
    require((ROOT/'search-current.json').read_bytes() == (ROOT/CONFIG).read_bytes(),
            'current config differs from the campaign snapshot')
    require((ROOT/'search-manual.md').read_bytes() == (ROOT/MANUAL).read_bytes(),
            'current manual differs from the campaign snapshot')
    configuration = read(CONFIG)
    from theory329_live_search_current import CURRENT
    require(configuration['backend'] == 'theory329_live_search_current', 'wrong current backend')
    require(configuration['data'] == CURRENT, 'wrong published Theory329 data paths')
    require(configuration['entrypoint'] == ENTRYPOINT, 'wrong current CLI entrypoint')
    require(configuration['automatic_promotions'] == 0, 'configuration permits automatic promotion')
    require_files(configuration['data'].values())
    from theory329_services import DEPENDENCY_PATH, verify
    require_files([DEPENDENCY_PATH])
    verify()
    return configuration, DEPENDENCY_PATH


def current_manual_recipes():
    section = (ROOT/MANUAL).read_text().split('Previous extension:', 1)[0]
    require('Current extension: **Theory329**' in section, 'manual still names a parent campaign')
    require(ENTRYPOINT in section, 'manual does not document the current entrypoint')
    query = re.search(r'\bquery\s+"([^"\n]+)"\s+--limit\s+(\d+)', section)
    require(query is not None and query.group(1) == SELECTED_QUESTION and query.group(2) == '2',
            'current manual query differs from the reviewed literal recipe')
    normalized = ' '.join(section.split())
    require('grammar --output-sort '+SELECTED_OUTPUT_SORT+' --limit 2' in normalized,
            'reviewed grammar recipe differs from the current manual')
    require('coordinates --id '+SELECTED_COORDINATE+' --limit 2' in normalized,
            'reviewed coordinate recipe differs from the current manual')
    require('chart --request '+CHART_REQUEST in normalized, 'manual chart recipe missing')
    require('interfaces --output-sort '+SELECTED_OUTPUT_SORT in normalized
            and 'search-examples/t329-'+SELECTED_INTERFACE+'-inputs.json' in normalized,
            'manual selected native interface recipe missing')
    require('--checker-budget 1' in normalized and '--execute' in normalized,
            'manual explicit native execution recipe missing')
    return query.group(1), query.group(2)


def cli_cases():
    from theory329_interfaces import SPECS
    require(tuple(tuple(row[:3]) for row in SPECS) == NATIVE_SPECS,
            'runtime public interfaces differ from the reviewed six')
    specification = read(PUBLICATION_SPEC)
    require(any(row[0] == 'scroll-Gram' for row in specification['coordinates']),
            'selected coordinate is not in the publication specification')
    question, limit = current_manual_recipes()

    def example(name, suffix):
        return str(ROOT/f'search-examples/t329-{name}-{suffix}.json')

    cases = [
        ('info', ['info']), ('query', ['query', question, '--limit', limit]),
        ('grammar', ['grammar', '--output-sort', SELECTED_OUTPUT_SORT, '--limit', '2']),
        ('coordinates', ['coordinates', '--id', SELECTED_COORDINATE, '--limit', '2']),
        ('chart', ['chart', '--request', str(ROOT/CHART_REQUEST)]),
        ('interfaces', ['interfaces', '--output-sort', SELECTED_OUTPUT_SORT,
                        '--given', example(SELECTED_INTERFACE, 'inputs'), '--limit', '2']),
    ]
    for name in NATIVE_CASE_NAMES:
        cases.append(('native-'+name, ['native', '--request', example(name, 'request'),
            '--given', example(name, 'inputs'), '--execute', '--goal', example(name, 'goal'),
            '--reviewer', 'Theory329 main', '--evidence',
            'reviewed literal receiver; scoped constructions and obstruction flags retained',
            '--checker-budget', '1']))
    require(len(cases) == 12, 'expected six public recipes and six explicit native probes')
    require_files([f'search-examples/t329-{name}-{suffix}.json'
                   for name in NATIVE_CASE_NAMES for suffix in ('request', 'inputs', 'goal')])
    return cases


def validation_sources(configuration=None, dependency_path=None):
    paths = campaign_test_paths() + [MANUAL_TEST, FORMAL_PATH, BASELINE,
                                    'apoly/theory329_validation_run.py']
    paths += list(FORMAL_SUPPORT) + list(RUNNER_SUPPORT)
    paths += [str(path.relative_to(ROOT)) for path in (ROOT/'apoly').glob('theory329_*.py')]
    if configuration is not None:
        paths += [CONFIG, MANUAL, 'search-current.json', 'search-manual.md',
                  PUBLICATION_SPEC, PUBLICATION, NATIVE_PROBES, ACTIVATION,
                  CHART_REQUEST, dependency_path]
        paths += list(configuration['data'].values())
        paths += [row['path'] for row in read(dependency_path)['pins']]
        paths += [f'search-examples/t329-{name}-{suffix}.json'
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
    require(len(discovered['inventory']) == len(paths), 'test discovery lost a suite')
    all_ids = []
    for path, row in zip(paths, discovered['inventory']):
        require(row['path'] == str(ROOT/path), 'unexpected test discovery path')
        row['path'] = path
        require(row['ids'], 'empty suite: '+path)
        all_ids += row['ids']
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
        scope = ('inherited maintained CLI-boundary fixture tests; not native Theory329 execution'
                 if row['path'] == MANUAL_TEST else
                 'focused supplied-interface/dependency integration; not additional mathematical theorems'
                 if row['path'] == 'tests/test_theory329_runtime.py' else
                 'campaign mathematics and hostile controls')
        run.update({'observed_tests': observed, 'expected_test_ids': row['ids'],
                    'pins': pins([row['path']]), 'scope': scope})
        runs.append(run)
        print('PASS', row['path'], observed, 'tests', file=sys.stderr, flush=True)
    return {'discovery_run': inventory_run, 'runtime': {key: discovered[key]
            for key in ('python', 'executable', 'sage_version')}, 'runs': runs,
            'actual_total_test_count': sum(run['observed_tests'] for run in runs),
            'campaign_tests': sum(run['observed_tests'] for run in runs if run['name'] != MANUAL_TEST),
            'manual_fixture_tests': next(run['observed_tests'] for run in runs if run['name'] == MANUAL_TEST)}


def formal_kernels():
    require_files(list(FORMAL_SUPPORT)+[FORMAL_PATH])
    command = [str(ROOT/'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory329Core.lean']
    run = run_command('eight-selective-Lean-kernels', command)
    passed_command(run)
    output = run['stdout']+run['stderr']
    require('sorryAx' not in output, 'Lean reported a sorry axiom')
    reported = re.findall(r"(?:'|\b)Theory329\.(\w+)(?:'|\b) (?:depends on axioms:|does not depend on any axioms)", output)
    require(tuple(reported) == FORMAL_KERNELS, 'requested exact Lean axiom reports missing or duplicated')
    run['pins'] = pins(list(FORMAL_SUPPORT)+[FORMAL_PATH])
    print('PASS eight selective Lean kernels', file=sys.stderr, flush=True)
    return {'kernel_count': len(FORMAL_KERNELS), 'kernel_names': list(FORMAL_KERNELS),
            'source': {'path': FORMAL_PATH, 'sha256': file_sha(ROOT/FORMAL_PATH)}, 'runs': [run],
            'scope': 'displayed finite algebraic, orientation, inverse and homotopy kernels only; '
                     'not projective smoothness, full Hodge exhaustion, geometric triangulation, '
                     'meromorphic integration, metric gluing, global coherence or site transport'}


def validate_cli_response(name, response, configuration, args=None):
    require(response['schema'] == 'AtlasSearchOperatorResult-v1', name+' wrong CLI schema')
    require(response['command'] == ('native' if name.startswith('native-') else name), name+' wrong CLI command')
    require(response['backend'] == configuration['backend'] and response['data'] == configuration['data'],
            name+' did not use the published current data')
    require(response['configuration'] == {'path': str(ROOT/CONFIG), 'sha256': file_sha(ROOT/CONFIG)},
            name+' did not report the frozen configuration hash')
    require(response['automatic_promotions'] == 0 and response['atlas_mutated'] is False,
            name+' violated the authority boundary')
    result = response['result']
    if name.startswith('native-'):
        interface = name.removeprefix('native-')
        goal = read(f'search-examples/t329-{interface}-goal.json')
        execution = result['result']
        require(result['mode'] == 'explicit-native-execution' and execution['status'] == 'constructed'
                and result['checker_budget'] == 1 and execution['checker_calls'] == 1,
                name+' lacked the reviewed one-checker native analysis')
        require(execution['goal'] == goal and result['envelope']['construction_plan']['goal'] == goal,
                name+' lost its independent supplied goal')
        matching = [row for row in read(NATIVE_PROBES)['events']
                    if row['example_prefix'] == 'search-examples/t329-'+interface]
        require(len(matching) == 1 and execution['result'] == matching[0]['probe']['result'],
                name+' changed the reviewed inner construction, obstruction or scope flags')
        require(execution['automatic_promotions'] == 0 and execution['result']['automatic_promotions'] == 0,
                name+' promoted a scoped analysis to a theorem')
    elif name == 'info':
        require(result['backend_declared_current'] == configuration['data'], 'info backend CURRENT mismatch')
        require(result['default_execution'] is False and result['catalogue_default'] is False,
                'info changed explicit execution/catalogue defaults')
        require(result['data_pins'] == {key: {'path': path, 'sha256': file_sha(ROOT/path)}
                                       for key, path in configuration['data'].items()}, 'info data hash mismatch')
    elif name == 'query':
        question = args[1] if args is not None else current_manual_recipes()[0]
        require(result['question'] == question and result['automatic_promotions'] == 0,
                'query lost the documented question or retrieval authority boundary')
        require(result['global_coverage']['pins']['atlas_manifest_sha256']
                == file_sha(ROOT/configuration['data']['atlas']), 'query used the wrong atlas')
    elif name == 'grammar':
        require(any(row.get('declaration', {}).get('output_sort') == SELECTED_OUTPUT_SORT
                    for row in result.get('matches', [])), 'grammar lacks the selected native declaration')
        require(all(row.get('execution_binding_admitted_by_this_command') is False
                    for row in result.get('matches', [])), 'grammar admitted execution from declarations')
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
    from theory329_services import verify
    verify()
    cases = cli_cases()
    if names is not None:
        require(len(names) == len(set(names)), 'duplicate CLI validation case')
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
        run['scope'] = ('actual supplied analysis; reviewed inner constructions and obstruction flags '
                        'retained without theorem promotion' if name.startswith('native-') else
                        'actual maintained current CLI recipe; discovery/chart remain advisory')
        print('PASS CLI', name, file=sys.stderr, flush=True)
        return run

    with ThreadPoolExecutor(max_workers=3) as pool:
        runs = list(pool.map(run_case, cases))
    verify()
    return {'public_recipe_count': sum(not run['name'].startswith('native-') for run in runs),
            'native_constructor_count': sum(run['name'].startswith('native-') for run in runs),
            'runs': runs}


def execute(mode, names=None):
    """Only final mode installs an append-only combined execution receipt."""
    final = mode == '--run-final'
    if final:
        require(not (ROOT/RECEIPT).exists(), 'final receipt already frozen; inspect it rather than replaying')
    checks = code_checks()
    needs_cli = mode in ('--run-final', '--cli', '--cli-only')
    configuration, dependency_path = snapshot_check() if needs_cli else (None, None)
    if needs_cli:
        cli_cases()
    before = validation_sources(configuration, dependency_path)
    started = datetime.now(timezone.utc).isoformat()
    start = perf_counter()
    receipt = {'schema': 'Theory329ValidationRuns-v1', 'mode': mode,
               'baseline_commit': read(BASELINE)['commit'], 'started_at_utc': started,
               'cwd': str(ROOT), 'invoking_python': sys.executable, 'source_pins': before,
               'code_checks': checks, 'automatic_promotions': 0, 'atlas_mutated': False}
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
        require(not (ROOT/RECEIPT).exists(), 'another run froze the final receipt during execution')
        unchanged(before)
        install(RECEIPT, json_data(receipt))
        print('PASS final validation frozen at '+str(ROOT/RECEIPT))
    else:
        print(json.dumps(receipt, indent=2, sort_keys=True))
    return receipt


def check_plan():
    """Safe before publication: source inventory, no production CLI import/run."""
    paths = campaign_test_paths()
    checks = code_checks()
    pending = [path for path in (CONFIG, MANUAL, PUBLICATION_SPEC, PUBLICATION,
               NATIVE_PROBES, ACTIVATION, DEPENDENCY_PATH)
               if not (ROOT/path).is_file()]
    print(json.dumps({'schema': 'Theory329ValidationPlan-v1', 'production_cli_executed': False,
        'receipt_installed': False, 'campaign_test_paths': paths, 'manual_test_path': MANUAL_TEST,
        'test_source_pins': pins(paths+[MANUAL_TEST]), 'formal_path': FORMAL_PATH,
        'code_checks': checks, 'formal_kernels': list(FORMAL_KERNELS), 'public_recipes':
        ['info', 'query (literal published manual)', 'grammar', 'coordinates', 'chart', 'interfaces'],
        'native_cases': list(NATIVE_CASE_NAMES), 'expected_cli_probe_count': 12,
        'pending_publication_files': pending,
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
        raise SystemExit('usage: theory329_validation_run.py --check-plan | --run-final | '
                         '--tests-formal | --formal-only | --cli | --cli-only NAME ...')
