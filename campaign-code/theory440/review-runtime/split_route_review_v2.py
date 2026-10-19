"""Actual split wrapper candidate review; source view remains read-only."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,gzip,copy,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
def pin(p):
 raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
path=ROOT/'campaign-code/theory440/runtime/split_route_v1.py';before=pin(path)
spec=importlib.util.spec_from_file_location('independent_split_review',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
config='campaign-code/theory440/runtime/review-fixtures-v1/inherited-records-probe-config.json'
view='/home/ogi-agent/github/poly_complex-theory439-independent-v2'
fixtures=HERE/'split-fixtures';fixtures.mkdir(exist_ok=True);cases=[];start=time.time()
def run(name,args,expected,configuration=config):
 print('START '+name,flush=True)
 output,code=m.run(configuration,view,args,candidate=True)
 assert code==expected,(name,code)
 assert output['automatic_promotions']==0 and output['new_filesystem_view_created']is False
 assert output['review_mode']=='candidate-private-api' and output['root_admission_pending'] is True
 dest=HERE/(name+'-output.json.gz');dest.write_bytes(gzip.compress(json.dumps(output,sort_keys=True).encode(),mtime=0))
 cases.append(dict(name=name,status='PASS',returncode=code,evidence=pin(dest)))
 print('PASS '+name,flush=True)
 return output
def reject(name,fn):
 try:fn()
 except (ValueError,TypeError,KeyError,OSError,SystemExit)as e:
  cases.append(dict(name=name,status='REJECTED',reason=str(e)));return
 raise AssertionError('Hostile accepted: '+name)
run('candidate-reviewed', ['query','octic integral arithmetic plane','--reviewed-only','--limit','2'],0)
run('candidate-combined',['query','K3 cyclic abelian carrier','--limit','1'],0)
run('candidate-info',['info'],0)
native=['native','--request','campaign-code/theory439/review-runtime/configured-native-request-v1.json','--given','campaign-code/theory439/review-runtime/configured-native-given-v1.json','--goal','campaign-code/theory439/review-runtime/configured-native-goal-v1.json','--execute','--checker-budget','2','--max-steps','2','--reviewer','Theory440-independent-runtime-review','--evidence','campaign-code/theory439/review-runtime/publication-binding-review-v2.json']
a=run('candidate-native',native,0);assert a['reviewed_overlay_applied']is False
bad=list(native);bad[bad.index('--given')+1]='campaign-code/theory439/review-runtime/configured-native-hostile-v1.json'
run('candidate-native-boolean',bad,2)
reject('public-admission-missing',lambda:m.run(config,view,['info']))
reject('configuration-override',lambda:m.run(config,view,['query','x','--config=search-current.json'],candidate=True))
reject('configuration-abbreviation',lambda:m.run(config,view,['query','x','--conf','search-current.json'],candidate=True))
reject('reviewed-source-scope',lambda:m.run(config,view,['query','x','--reviewed-only','--receiver-scope','native'],candidate=True))
base=json.loads((ROOT/config).read_text())
for name,mutate in [('promotion-bool',lambda d:d.update(automatic_promotions=False)),('native-rules',lambda d:d['policy_bound_native_search'].update(native_rules=437)),('native-data',lambda d:d.update(data='wrong')),('owner',lambda d:d['reviewed_frontier'].update(entrypoint='apoly/current_atlas_search_417.py')),('owner-bool',lambda d:d['reviewed_frontier'].update(automatic_promotions=False)),('overlay-authority-bool',lambda d:d['runtime_overlay440'].update(automatic_promotions=False)),('service-owner',lambda d:d['checked_source_services'].update(entrypoint='wrong'))]:
 d=copy.deepcopy(base);mutate(d);f=fixtures/(name+'.json');f.write_text(json.dumps(d));reject(name,lambda f=f:m.bindings(str(f.relative_to(ROOT)),view,candidate=True))
assert pin(path)==before
out=dict(schema='Theory440IndependentSplitRuntimeReview-v1',status='PASS-CANDIDATE-ACTUAL-EXECUTION',implementation=before,configuration=pin(ROOT/config),verified_view=view,cases=cases,automatic_promotions=0,new_native_rules=0,new_native_interfaces=0,elapsed_seconds=time.time()-start)
(HERE/'split-route-review-receipt-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'cases':len(cases),'seconds':out['elapsed_seconds']}))
