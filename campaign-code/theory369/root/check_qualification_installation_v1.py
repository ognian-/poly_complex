"""Actual changed-library retrieval checks; no Source or native replay."""
from pathlib import Path
from hashlib import sha256
import gzip
import json
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
OUT=ROOT/'campaign-code/theory369/root/installed-qualification-v5'
OUT.mkdir(parents=True,exist_ok=True)


def pin(p):
    raw=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())


def save(p,x):
    raw=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    path=OUT/p
    if path.suffix=='.gz':raw=gzip.compress(raw,mtime=0)
    if path.exists() and path.read_bytes()!=raw:raise ValueError('Frozen check changed')
    path.write_bytes(raw)
    return pin(str(path.relative_to(ROOT)))


cfg=json.loads((ROOT/'search-current.json').read_bytes())
assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory369-search-current-v5.json').read_bytes()
owner=ReviewedFrontier(cfg)
try:
    info=owner.info();assert info['records']==62
    responses=[]
    for ident in info['ids']:
        r=owner.query(ident,1)
        assert r['matches'][0]['id']==ident and r['matches'][0]['exact_address']
        assert r['automatic_promotions']==0 and r['native_checker_calls']==0
        responses.append(r)
    apipin=save('all62-exact-addresses.json.gz',responses)
    # Every extant declared parent is independently probed, including those
    # that received no new construction arrow in this bounded written arm.
    scope=json.loads((ROOT/'campaign-code/theory369/execution-scope-v1.json').read_bytes())
    parent_results=[]
    for q in scope['questions']:
        cid=q['commitment_id'];r=owner.query(cid,16)
        expect=sorted(row['id'] for row in owner._records if cid in row['parents'])
        actual=sorted(v['id'] for v in r['matches'] if v['exact_address'])
        assert actual==sorted(expect[:16]) if len(expect)>16 else actual==expect
        assert all(v['id'] in expect for v in r['matches'] if v['exact_address'])
        assert set(expect)<=set(r['full_eligible_order'])
        parent_results.append(dict(parent=cid,declared_record_ids=expect,
            full_eligible_order=r['full_eligible_order'],display_cap=16,
            local_result_closes_broad_parent=False))
    parentpin=save('all63-parent-addresses.json.gz',parent_results)
    owner.verify()
finally:
    owner.close()

commands=[['info']]
ids=['369-geometry-pure-primitive-CM11-four-kernel-cycle',
     '369-geometry-literal-cubic329-modular-plane-seeds',
     't369-actual-full-group-von-Neumann-relative-Gamma',
     't369-actual-spin-fibre-square-full-jet-ramification-defect',
     't369-algebraic-real-operation-DAG-equality-fragment',
     't369-signed-SL3-rank7-scalar-twirl-literal-Gamma-entropy',
     't369-all-normal-tracial-Fejer-relative-entropy-convergence',
     't369-real-algebraic-derivative-DAG-graph-dimension-and-metric',
     't369-finite-positive-Gamma-sum-Mellin-Dirichlet-factorization',
     't369-horizontal-divisor-versus-vertical-specialization-qualification']
commands.extend(['query',ident,'--reviewed-only','--limit','1'] for ident in ids)
receipts=[]
for i,args in enumerate(commands):
    started=time.monotonic()
    proc=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),
        'apoly/current_atlas_search.py',*args],cwd=ROOT,capture_output=True,text=True,timeout=60)
    assert proc.returncode==0 and not proc.stderr,(args,proc.stderr)
    value=json.loads(proc.stdout)
    reviewed=value['result']['reviewed_frontier']
    assert reviewed.get('records',reviewed.get('library_records'))==62
    if args[0]=='query':assert reviewed['matches'][0]['id']==args[1]
    outpin=save('%02d-output.json.gz'%i,value)
    receipts.append(dict(args=args,status='PASS',wall_seconds=time.monotonic()-started,output=outpin))
save('receipt.json',dict(schema='Theory369ChangedLibraryInstallation-v1',status='PASS',
    configuration=pin('theory369-search-current-v5.json'),manual=pin('theory369-search-manual-v5.md'),
    operator=pin('apoly/current_atlas_search.py'),service=pin('apoly/reviewed_frontier_search.py'),
    library=cfg['reviewed_frontier']['manifest'],all62_exact_address_execution=apipin,
    all63_parent_address_execution=parentpin,actual_recipes=receipts,
    heavy_Source_query_replayed=False,native_checker_calls=0,automatic_promotions=0,
    combined_Source_recipe_earlier=pin('campaign-code/theory369/root/installed-recipes-v1/receipt.json'),
    unchanged_Source_data_and_operator=True))
print(json.dumps(dict(status='PASS',records=62,parents=63,actual_recipes=len(commands))))
