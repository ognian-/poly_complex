"""Actual frozen historical dispatch under the reviewed live v3 binding."""
from pathlib import Path
import importlib.util,json,gzip,sys
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;BASE=ROOT/'campaign-code/theory438/policy-migration'
s=importlib.util.spec_from_file_location('historicalv3',BASE/'policy_bound_search_438_v3.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p);m=p.migration_validator()
mode=sys.argv[1]
if mode=='query':
 view=ROOT.parent/'poly_complex-theory438-policy-live-v1'
 pins=json.loads((HERE/'readonly-intake-cache-pins-v1.json').read_text())
 for ref in pins:
  m.checked(ref)
  assert p.digest(view/ref['path'])==ref['sha256']
 args=['query','original marking','--limit','2']
else:
 view=ROOT.parent/'poly_complex-theory438-policy-live-v1'
 prefix='campaign-code/theory389/root/native-probes/changed-'
 args=['native','--given',prefix+'given-v1.json','--request',prefix+'request-v1.json','--goal',prefix+'goal-v1.json','--execute','--reviewer','Theory438-independent-historical-route','--evidence','campaign-code/theory438/policy-migration/policy-delta-review-v2.json','--checker-budget','3','--max-steps','3']
out,code=p.run(view,args)
path=HERE/f'final-policy-{mode}-output-v1.json.gz';path.write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0))
assert code==0,out['stderr']
if mode=='query':
 assert out['execution_route']=='Source435-combined-current-records-historical-policy-view'
 assert 'reviewed_frontier' in out['result']['result']
 for ref in pins:
  m.checked(ref)
  assert p.digest(view/ref['path'])==ref['sha256']
else:
 assert out['execution_route']=='Source-Euler389-historical-policy-view'
 assert out['result']['result']['result']['status']=='constructed'
result=dict(schema='Theory438FinalPolicyHistoricalRouteReview-v1',status='PASS-ADVISORY',mode=mode,root_adjudicated=False,automatic_promotions=0,current_policy=m.POLICY,wrapper=m.pin(m.WRAPPER),validator=m.pin(m.VALIDATOR),evidence=m.pin(path),result_keys=list(out['result']['result']),readonly_cache_pins=pins if mode=='query' else [],qualification='Actual root-admitted isolated theory438-search-policy-v1.json configuration. Current aliases and final mathematical publication configuration remain separate. Historical engines/verifiers unchanged; advisory corpus caches are read-only exact copies.')
(HERE/f'final-policy-{mode}-review-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result),flush=True)
