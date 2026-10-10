"""Actual read-only CLI recipe execution with pinned inputs and outputs."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib, json, os, re, shlex, subprocess, time

R = Path(__file__).resolve().parents[3]
D = R/'campaign-code/theory374/review-publication'
O = D/'runtime-v1'
O.mkdir(exist_ok=True)

def pin(p):
    p=Path(p); b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

manual=R/'theory374-search-manual-v1.md'
assert manual.read_bytes()==(R/'search-manual.md').read_bytes()
assert (R/'search-current.json').read_bytes()==(R/'theory374-search-current-v1.json').read_bytes()
before=[pin(R/p)for p in ['search-current.json','search-manual.md','theory374-search-current-v1.json','theory374-search-manual-v1.md','theory374-scoped-math-publication-v1.json','apoly/current_atlas_search.py','apoly/reviewed_frontier_search.py','campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh']]
commands=[line.strip()for block in re.findall(r'```bash\n(.*?)```',manual.read_text(),re.S)for line in block.splitlines()if line.strip().startswith('./')]
assert len(commands)==10
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')

def run(pair):
    i,cmd=pair; out=O/f'recipe-{i:02d}.json';err=O/f'recipe-{i:02d}.stderr'
    started=time.monotonic()
    if i==0:
        assert out.exists()and err.exists(); result=0; elapsed=None; prior=True
    else:
        assert not out.exists()and not err.exists(),i
        p=subprocess.run(shlex.split(cmd),cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        assert len(p.stdout)<100_000_000 and len(p.stderr)<100_000_000
        out.write_bytes(p.stdout);err.write_bytes(p.stderr);result=p.returncode;elapsed=time.monotonic()-started;prior=False
    findings=[]; data=json.loads(out.read_bytes())if result==0 else None
    if result!=0: findings.append(dict(id='CLI-nonzero',exit_code=result))
    if result==0 and i==0:
        assert data['records']==383 and data['native_execution'] is False and data['automatic_promotions']==0
        assert len(data['ids'])==len(set(data['ids']))==383
        summary=dict(records=data['records'],native_execution=data['native_execution'],manifest=data['manifest'])
    elif result==0:
        assert data['automatic_promotions']==0 and data['atlas_mutated']is False
        q=data['result']['reviewed_frontier'];args=shlex.split(cmd);query=args[args.index('query')+1]
        assert q['query']==query and q['library_records']==383
        assert q['native_input_inferred']is False and q['native_checker_calls']==0 and q['Source_instances']==0
        assert q['receiver_scope_binding']is False and q['automatic_promotions']==0 and q['atlas_mutations']==0
        assert len(q['full_eligible_order'])==q['eligible_records']
        assert [m['id']for m in q['matches']]==q['full_eligible_order'][:len(q['matches'])]
        if query.startswith('t374-'): assert q['matches'][0]['id']==query and q['matches'][0]['exact_address']is True
        else: assert all(query in m['record']['parents']for m in q['matches'])
        for match in q['matches']:
            row=match['record'];assert row['semantic_executable']is False and row['full_parent_closed']is False and row['native_ports']==0
        summary=dict(query=query,library_records=q['library_records'],eligible_records=q['eligible_records'],displayed_ids=[m['id']for m in q['matches']],full_order_preserved=True,backend=data['backend'],native_checker_calls=0,Source_instances=0,receiver_scope_binding=False)
    else: summary={}
    return dict(recipe=i,command=cmd,status='PASS'if not findings else'FAIL',exit_code=result,elapsed_seconds=elapsed,prior_same_turn_execution=prior,stdout=pin(out),stderr=pin(err),summary=summary,issues=findings)

with ThreadPoolExecutor(max_workers=2)as pool: rows=list(pool.map(run,enumerate(commands)))
assert [pin(R/x['path'])for x in before]==before
receipt=dict(schema='Theory374ActualManualRuntimeReceipt-v1',status='PASS'if all(x['status']=='PASS'for x in rows)else'FAIL',authority='Engineering current-backend retrieval and pin/authority checks; no mathematical re-adjudication or construction execution.',inputs=before,recipes=rows,total_recipes=len(rows),all_current_inputs_unchanged=True,automatic_promotions=0,native_checker_calls=0,Source_instances=0,authoritative_mutations=0,commits=0)
p=D/'manual-runtime-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=receipt['status'],recipes=len(rows),receipt=pin(p),ids=[x['summary'].get('displayed_ids')for x in rows])))
