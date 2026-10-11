"""Run the published manual against the actual installed backend, read-only."""
from concurrent.futures import ThreadPoolExecutor
import json, os, re, shlex, subprocess, time
from audit_support_v1 import *

manual = local('theory377-search-manual-v1.md')
assert manual.read_bytes() == local('search-manual.md').read_bytes()
assert local('search-current.json').read_bytes() == local('theory377-search-current-v1.json').read_bytes()
pub = read('theory377-scoped-math-publication-v1.json')
count = pub['cumulative_reviewed_records']
current_ids = {r['id'] for r in read(pub['records']['path'])['records']}
paths = ['search-current.json', 'search-manual.md', 'theory377-search-current-v1.json',
         'theory377-search-manual-v1.md', 'theory377-scoped-math-publication-v1.json',
         'apoly/current_atlas_search.py', 'apoly/reviewed_frontier_search.py',
         'apoly/integral_degree_two.py', PREFIX+'root/polarized-product-input-v1.json',
         PREFIX+'root/mod3-hostile-input-v1.json',
         'apoly/research_commitments.py', PREFIX+'executed-scope-v1.json',
         'planning/after-theory377/scope-v1.json', 'discovery-frontier/commitments-v1.jsonl']
before = [pin(p) for p in paths]
commands = [line.strip() for block in re.findall(r'```bash\n(.*?)```', manual.read_text(), re.S)
            for line in block.splitlines() if line.strip().startswith(('./','python3 '))]
assert commands and all(('apoly/current_atlas_search.py' in c and '--reviewed-only' in c)
                        or c.endswith('apoly/reviewed_frontier_search.py info')
                        or c.startswith('python3 apoly/integral_degree_two.py analyze --input ')
                        for c in commands), ('unexpected-manual-recipe', commands)
assert len(commands)==12 and sum('integral_degree_two.py' in c for c in commands)==2
runtime = OUT / 'runtime-v1'; runtime.mkdir(exist_ok=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')

def execute(name, argv):
    out, err = runtime/(name+'.json'), runtime/(name+'.stderr')
    assert not out.exists() and not err.exists(), ('append-only-runtime', name)
    start = time.monotonic()
    p = subprocess.run(argv, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert max(len(p.stdout), len(p.stderr)) < 100_000_000
    out.write_bytes(p.stdout); err.write_bytes(p.stderr)
    assert p.returncode == 0, ('command-failed', argv, p.returncode, p.stderr[:1000])
    return json.loads(p.stdout), dict(name=name, argv=argv, exit_code=p.returncode,
           elapsed_seconds=time.monotonic()-start, stdout=pin(out), stderr=pin(err))

def manual_recipe(pair):
    i, command = pair; argv = shlex.split(command)
    data, receipt = execute('recipe-%02d'%i, argv)
    assert data['automatic_promotions'] == 0
    if 'apoly/integral_degree_two.py' in argv:
        input_path=argv[argv.index('--input')+1]
        assert data['input']==read(input_path)
        assert data['cellular_cocycle_constructed'] is False and data['original_receiver_adapter_inferred'] is False
        assert data['native_Source_ports']==data['atlas_mutations']==0
        if input_path.endswith('polarized-product-input-v1.json'):
            assert data['maximum_stabilizer_order']==27 and data['minimum_orbit_size']==3
            assert data['subgroup']['integral_descent_feasible'] is True
        else:
            assert input_path.endswith('mod3-hostile-input-v1.json')
            assert data['subgroup']['integral_descent_feasible'] is False
            assert data['subgroup']['pairing_divisibility_failures']
        summary=dict(input=input_path,maximum_stabilizer_order=data['maximum_stabilizer_order'],
                     minimum_orbit_size=data['minimum_orbit_size'],feasible=data['subgroup']['integral_descent_feasible'])
    elif 'info' in argv:
        assert data['records'] == count and data['native_execution'] is False
        assert len(data['ids']) == len(set(data['ids'])) == count
        summary = dict(records=count, native_execution=False)
    else:
        q = data['result']['reviewed_frontier']; query = argv[argv.index('query')+1]
        assert data['atlas_mutated'] is False and q['query'] == query and q['library_records'] == count
        assert q['native_input_inferred'] is False and q['receiver_scope_binding'] is False
        assert q['native_checker_calls'] == q['Source_instances'] == q['automatic_promotions'] == q['atlas_mutations'] == 0
        assert len(q['full_eligible_order']) == q['eligible_records']
        assert [m['id'] for m in q['matches']] == q['full_eligible_order'][:len(q['matches'])]
        if query in current_ids:
            assert q['matches'][0]['id'] == query and q['matches'][0]['exact_address'] is True
        for match in q['matches']:
            r = match['record']
            assert r['semantic_executable'] is False and r['full_parent_closed'] is False and r['native_ports'] == 0
        summary = dict(query=query, eligible=q['eligible_records'], displayed=[m['id'] for m in q['matches']],
                       library_records=count, full_order_preserved=True)
    return dict(receipt, status='PASS', summary=summary)

with ThreadPoolExecutor(max_workers=2) as pool:
    recipes = list(pool.map(manual_recipe, enumerate(commands)))
official = []
for name, action, scope in [('official-closure', 'closure', PREFIX+'executed-scope-v1.json'),
                             ('official-successor', 'validate', 'planning/after-theory377/scope-v1.json')]:
    data, receipt = execute(name, ['./campaign-code/theory361/run-python.sh', 'apoly/research_commitments.py', action, '--scope', scope])
    assert data['status'] == 'PASS' and data['automatic_promotions'] == 0
    expected_parents=len(read(PREFIX+'execution-scope-v1.json')['questions'])
    if action == 'closure': assert data['attempted'] == expected_parents and len(data['pending']) == expected_parents
    else: assert data['all_pending_in_scope'] is True and data['pending'] == expected_parents and data['campaign_executed'] is False
    official.append(dict(receipt, status='PASS', result=data))
assert [pin(p) for p in paths] == before, 'Installed inputs changed while running audit'
receipt = save('manual-and-official-runtime-receipt-v1.json', dict(
    schema='Theory377IndependentManualAndOfficialRuntime-v1', status='PASS',
    authority='Actual current-backend retrieval and scheduling consistency; no mathematical promotion.',
    inputs=before, manual_recipes=recipes, official_checks=official,
    all_inputs_unchanged=True, automatic_promotions=0, native_checker_calls=0, arithmetic_service_calls=2,
    Source_instances=0, authoritative_writes=0))
print(json.dumps(dict(status='PASS', manual_recipes=len(recipes), official_checks=len(official), receipt=receipt)))
