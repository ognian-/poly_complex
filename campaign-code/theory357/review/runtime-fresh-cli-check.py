"""Inspect the actual fresh-process CLI receipt without importing services."""
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def pin(path):
    value=Path(path)
    return dict(path=str(value.relative_to(ROOT)),sha256=sha256(value.read_bytes()).hexdigest())
packet=json.loads((OUT/'runtime-fresh-cli-raw-jet.json').read_text())
run=packet['result']['result']
assert packet['backend']=='theory357_live_search_current' and packet['atlas_mutated'] is False
assert type(packet['automatic_promotions']) is int and packet['automatic_promotions']==0
assert run['status']=='constructed' and run['checker_calls']==1
native=run['result'];assert native['accepted'] is True
result=native['analysis']['result'];assert result['output_sort']=='Theory357EMLFoldConstruction'
analysis=result['analysis']
assert analysis['node_evaluations']==234 and analysis['primitive_evaluations']==230
assert analysis['macro_derivative_substitutions']==0 and analysis['variable_order']==['X','Y','t']
assert analysis['point']=={'X':'3/10','Y':'1/2','t':'1/2'}
assert [r['gradient'] for r in analysis['outputs']]==[['5','0','0'],['0','1','0'],['0','0','1/5']]
assert [r['value'] for r in analysis['outputs']]==['1/2','1/2','3/10']
assert all(r['hessian']==[['0','0','0']]*3 for r in analysis['outputs'])
assert (OUT/'runtime-fresh-cli-raw-jet.stderr').read_text()==''
receipt=dict(schema='Theory357FreshNativeCLIReview-v1',status='PASS',
    working_directory='/tmp',
    pythonpath=['/home/ogi-agent/github/poly_complex/apoly','/home/ogi-agent/github/poly_complex/tests'],
    repository_root_injected_by_review=False,process_kind='fresh installed Python under glibc loader, CLI file entrypoint',
    checked_inner_status=run['status'],checker_calls=run['checker_calls'],automatic_promotions=0,
    node_evaluations=234,primitive_evaluations=230,macro_derivative_substitutions=0,
    variable_order=analysis['variable_order'],point=analysis['point'],
    exact_outputs=analysis['outputs'],
    pins=[pin(OUT/'runtime-fresh-cli-raw-jet.json'),pin(ROOT/'search-manual.md'),
          pin(ROOT/'theory357-runtime-dependencies.json'),
          *[pin(ROOT/('search-examples/t357-computation-raw-jet-'+suffix+'.json')) for suffix in ('inputs','request','goal')]],
    claim_boundary='Executed the documented native recipe with the raw-jet published triple. This is a finite native computation, not full source forcing or benchmark completion.')
(OUT/'runtime-fresh-cli-review.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ('status','node_evaluations','primitive_evaluations','repository_root_injected_by_review')}))
