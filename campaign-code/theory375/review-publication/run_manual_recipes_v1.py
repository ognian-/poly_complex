"""Actual documented read-only current-backend recipes; run after installation."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib, json, os, re, shlex, subprocess, time
R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
O = D / 'runtime-v1'
def pin(p):
    p = Path(p); b = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
manual = R / 'theory375-search-manual-v1.md'
assert manual.read_bytes() == (R / 'search-manual.md').read_bytes()
assert (R / 'search-current.json').read_bytes() == (R / 'theory375-search-current-v1.json').read_bytes()
pub = json.loads((R / 'theory375-scoped-math-publication-v1.json').read_bytes())
count = pub['cumulative_reviewed_records']
before = [pin(R / p) for p in ['search-current.json', 'search-manual.md', 'theory375-search-current-v1.json', 'theory375-search-manual-v1.md', 'theory375-scoped-math-publication-v1.json', 'apoly/current_atlas_search.py', 'apoly/reviewed_frontier_search.py', 'campaign-code/theory361/run-python.sh', 'campaign-code/theory358/run-python.sh']]
commands = [line.strip() for block in re.findall(r'```bash\n(.*?)```', manual.read_text(), re.S) for line in block.splitlines() if line.strip().startswith('./')]
assert len(commands) == 10
O.mkdir(exist_ok=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def run(pair):
    i, cmd = pair; out, err = O / f'recipe-{i:02d}.json', O / f'recipe-{i:02d}.stderr'
    assert not out.exists() and not err.exists(), i
    started = time.monotonic()
    p = subprocess.run(shlex.split(cmd), cwd=R, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert len(p.stdout) < 100_000_000 and len(p.stderr) < 100_000_000
    out.write_bytes(p.stdout); err.write_bytes(p.stderr)
    findings, summary = [], {}
    try:
        assert p.returncode == 0, ('CLI-exit', p.returncode)
        data = json.loads(p.stdout)
        if i == 0:
            assert data['records'] == count and data['native_execution'] is False and data['automatic_promotions'] == 0
            assert len(data['ids']) == len(set(data['ids'])) == count
            summary = dict(records=count, native_execution=False, manifest=data['manifest'])
        else:
            assert data['automatic_promotions'] == 0 and data['atlas_mutated'] is False
            q = data['result']['reviewed_frontier']; argv = shlex.split(cmd); query = argv[argv.index('query') + 1]
            assert q['query'] == query and q['library_records'] == count
            assert q['native_input_inferred'] is False and q['native_checker_calls'] == q['Source_instances'] == 0
            assert q['receiver_scope_binding'] is False and q['automatic_promotions'] == q['atlas_mutations'] == 0
            assert len(q['full_eligible_order']) == q['eligible_records']
            assert [m['id'] for m in q['matches']] == q['full_eligible_order'][:len(q['matches'])]
            if query.startswith('t375-'):
                assert q['matches'][0]['id'] == query and q['matches'][0]['exact_address'] is True
            else:
                assert all(query in m['record']['parents'] for m in q['matches'])
            assert all(m['record']['semantic_executable'] is False and m['record']['full_parent_closed'] is False and m['record']['native_ports'] == 0 for m in q['matches'])
            summary = dict(query=query, library_records=count, eligible_records=q['eligible_records'],
                displayed_ids=[m['id'] for m in q['matches']], full_order_preserved=True,
                backend=data['backend'], native_checker_calls=0, Source_instances=0, receiver_scope_binding=False)
    except Exception as e:
        findings.append(dict(error=type(e).__name__, detail=str(e)))
    return dict(recipe=i, command=cmd, status='PASS' if not findings else 'FAIL', exit_code=p.returncode,
        elapsed_seconds=time.monotonic()-started, stdout=pin(out), stderr=pin(err), summary=summary, issues=findings)
with ThreadPoolExecutor(max_workers=2) as pool: rows = list(pool.map(run, enumerate(commands)))
assert [pin(R / p['path']) for p in before] == before
receipt = dict(schema='Theory375ActualManualRuntimeReceipt-v1', status='PASS' if all(r['status']=='PASS' for r in rows) else 'FAIL',
    authority='Engineering retrieval and full-order/pin/authority checks only; no mathematical admission or native construction.',
    inputs=before, recipes=rows, total_recipes=len(rows), all_current_inputs_unchanged=True,
    automatic_promotions=0, native_checker_calls=0, Source_instances=0, authoritative_mutations=0, commits=0)
out = D / 'manual-runtime-receipt-v1.json'; assert not out.exists()
out.write_text(json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2)+'\n')
print(json.dumps(dict(status=receipt['status'], recipes=len(rows), receipt=pin(out))))
