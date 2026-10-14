from pathlib import Path
from hashlib import sha256
import json,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
old=read(D/'uniform-dependencies-v1.json');new=dict(old);missing=pin('campaign-code/theory398/root/marked-flux-metric-v1.json');new['dependencies']=[*old['dependencies'],missing];dump(D/'uniform-dependencies-v2.json',new);manifest=pin(D/'uniform-dependencies-v2.json')
(D/'uniform_service_v2.py').write_text('from strict_adapter_v1 import main\nif __name__=="__main__":raise SystemExit(main('+repr(manifest['path'])+','+repr(manifest['sha256'])+'))\n')
cs=read(D/'candidate-service-contract-proposals-v2.json');cs['previous_revision']=pin(D/'candidate-service-contract-proposals-v2.json');cs['revision_scope']='Adds omitted original transition metric dependency to the uniform wrapper pre/post checks; mathematical algorithm and receiver unchanged.';u=cs['services'][2];u['implementation']=pin(D/'uniform_service_v2.py');u['dependencies']=[pin(D/'strict_adapter_v1.py'),manifest,*new['dependencies']];dump(D/'candidate-service-contract-proposals-v3.json',cs)
reg=read(D/'proposed-service-registry-v1.json');reg['services']=reg['services'][:241]+cs['services'];dump(D/'proposed-service-registry-v2.json',reg)
suite=read(D/'frozen-suite-v1.json');suite['contracts']=pin(D/'candidate-service-contract-proposals-v3.json');suite['previous_suite']=pin(D/'frozen-suite-v1.json');suite['created_at']=datetime.datetime.now(datetime.timezone.utc).isoformat();suite['changed_dependency']=missing;suite['selective_reexecution']='Only uniform family rerun after changed dependency. Unchanged Chow/density outputs are pinned inherited executions, no replay credit.';dump(D/'frozen-suite-v2.json',suite)
script=(D/'run_suite_v1.py').read_text();script=script.replace("suite=read(D/'frozen-suite-v1.json')","suite=read(D/'frozen-suite-v2.json')")
needle="def invoke(case,policy):\n c=services[case['family']];"
replacement="""previous_evaluation=read(T/'evaluation-v1.json');previous_audit=read(D/'standalone-runtime-audit-v1.json')
+def invoke(case,policy):
+ if case['family']!='uniform':
+  if policy=='standalone':old=next(x for x in previous_audit['cases']if x['case']==case['id']);return {k:v for k,v in old.items()if k not in ['case','input']}
+  return next(x for x in previous_evaluation['policy_results'][policy]['outcomes']if x['case']==case['id'])['execution']
+ c=services[case['family']];""".replace('\n+','\n')
assert needle in script;script=script.replace(needle,replacement).replace("policy+'-'+case['id']+'-stdout.json.gz'","policy+'-'+case['id']+'-stdout-v2.json.gz'").replace("policy+'-'+case['id']+'-stderr.txt.gz'","policy+'-'+case['id']+'-stderr-v2.txt.gz'").replace("policy+'-'+case['id']+'.json'","policy+'-'+case['id']+'-v2.json'").replace("standalone-runtime-audit-v1.json',dict","standalone-runtime-audit-v2.json',dict").replace("frozen-suite-v1.json'),","frozen-suite-v2.json'),").replace("canonical-trajectories-v1.json.gz';","canonical-trajectories-v2.json.gz';").replace("T/'evaluation-v1.json',eval","T/'evaluation-v2.json',eval")
script=script.replace("dump(T/'evaluation-v2.json',eval)","eval['selective_reexecution']={'previous_evaluation':pin(T/'evaluation-v1.json'),'new_actual_policy_checker_calls':10,'preserved_previous_policy_checker_calls':20,'changed_family':'uniform','original_trace_arithmetic_unchanged_expected':True};dump(T/'evaluation-v2.json',eval)")
(D/'run_suite_v2.py').write_text(script)
dump(D/'uniform-dependency-repair-v1.json',dict(schema='Theory410UniformDependencyRepair-v1',automatic_promotions=0,status='PENDING-SELECTIVE-REEXECUTION',original_manifest=pin(D/'uniform-dependencies-v1.json'),new_manifest=manifest,omitted_transitive_input=missing,discovery='integer_filter_v1.transition reads marked-flux-metric-v1.json; candidate original dependency list omitted that input.',authority='Manifest coverage correction only; algorithm/receiver unchanged. Pre/post pins still are not an atomic snapshot.'))
print('Frozen dependencyrepair and52case revision; only uniform reruns')
