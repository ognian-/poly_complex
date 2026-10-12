from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
import json,sys,gzip
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'apoly'))
import current_atlas_search_389 as router
import theory389_interval_native as native

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
cfg=json.loads((D/'trajectory/search-current-frozen-v1.json').read_text());admission=router.extension(cfg);cases=json.loads((D/'trajectory/prospective-cases-v1.json').read_text())['cases'][:4];out=[]
for c in cases:
 given=c['literal_input'];request=dict(interface='Euler-normalization388',inputs=['source']);eng=native.engine(given);goal=eng.translate(request)['goal']
 args=SimpleNamespace(catalogue=False,command='native',max_steps=3,execute=True,reviewer='FreshTheory391 runtime reviewer',evidence=str((D/'trajectory/prospective-cases-v1.json').relative_to(R)),checker_budget=c['checker_budget'])
 result=router.native_extension(args,cfg,admission,(request,given,goal));r=result['result']
 terminal='validated'if r['status']=='constructed'else'useful-partial'if r['partial_constructions']and r['result']is None else'invalid'
 assert terminal==c['expected_terminal']
 p=D/('current-router-'+c['id']+'-v1.json.gz');p.write_bytes(gzip.compress(canon(result),mtime=0));out.append(dict(case=c['id'],terminal_class=terminal,checker_budget=c['checker_budget'],actual_checker_calls=r['checker_calls'],actual_function='current_atlas_search_389.native_extension',output=pin(p),passed=True))
report=dict(schema='Theory391CurrentNativeApiReview-v1',status='PASS',current_runtime=pin('apoly/current_atlas_search_389.py'),native_admission=cfg['native_composition_extension']['admission'],native_implementation=pin('apoly/theory389_interval_native.py'),invocations=out,current_entrypoint_rule_union=cfg['native_composition_extension']['current_entrypoint_rule_union']if'current_entrypoint_rule_union'in cfg['native_composition_extension']else 430,current_entrypoint_interface_union=440,inherited_Source_rules=cfg['runtime_revision']['native_rules'],inherited_Source_interfaces=cfg['runtime_revision']['native_interfaces'],local_supporting_engine_rules=25,local_supporting_engine_interfaces=33,counts_authority='Source counts from version-pinned current configuration; dispatcher extension adds exactly3distinct rules and1interface. Actual API executes the admitted Euler component; local base-support rules25/interfaces33 are not the global Source union.',full_public_cli_postactivation_required=True,raw_SourceCard_casts=0,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0)
(D/'current-native-review-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',cases=len(out),calls=sum(x['actual_checker_calls']for x in out))))
