"""Actual qualified policy wrapper checks in an isolated authorized sibling view."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast, importlib.util, json, os, subprocess, sys, uuid
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent;R=D.parents[3]
WRAPPER='apoly/policy_bound_search_393.py';OLD='apoly/policy_bound_search.py'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(name,value):
 p=D/name;b=(json.dumps(value,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b,p;p.write_bytes(b);return pin(p)
def require(ok,msg):
 if not ok:raise ValueError(msg)
checks=[];runs=[]
def check(name,ok):require(ok,name);checks.append(dict(name=name,status='PASS'))
def run(name,args,expected=0):
 p=subprocess.run(args,cwd=R,capture_output=True,text=True,timeout=900,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 out=D/(name+'.stdout');err=D/(name+'.stderr');require(not out.exists()and not err.exists(),'Fresh evidence required');out.write_text(p.stdout);err.write_text(p.stderr)
 value=json.loads(p.stdout if p.stdout else p.stderr)
 runs.append(dict(name=name,argv=args,returncode=p.returncode,stdout=pin(out),stderr=pin(err)))
 require(p.returncode==expected,name+' unexpected returncode: '+str(p.returncode)+' '+p.stderr[:500]);return value
before={p:pin(p)for p in (OLD,'theory393-search-current-v1.json','theory393-search-manual-v1.md','AGENTS.md')}
config=json.loads((R/'theory393-search-current-v1.json').read_bytes());binding=config['policy_bound_native_search'];binding.update(entrypoint=WRAPPER,implementation=pin(WRAPPER),qualified_entrypoint=pin('apoly/current_atlas_search_389.py'),prepare='python3 '+WRAPPER+' prepare --directory SIBLING_DIRECTORY --config CANDIDATE',run='python3 '+WRAPPER+' run --directory SIBLING_DIRECTORY -- COMMAND')
config_path=freeze('candidate-configuration-v1.json',config)['path']
view=str(R.parent/('poly-complex-theory393-qualified-policy-review-'+uuid.uuid4().hex[:12]));freeze('run-plan-v1.json',dict(view=view,candidate_configuration=pin(config_path),wrapper=pin(WRAPPER),old_wrapper=before[OLD],root_admission=False,automatic_promotions=0))
prefix=['python3',WRAPPER]
bad=run('invalid-live-root-view',prefix+['run','--directory',str(R),'--','info'],2);check('Live root cannot substitute for isolated historical view','distinct nonsymlink sibling'in bad['reason'])
badcfg=deepcopy(config);badcfg['policy_bound_native_search']['qualified_entrypoint']['sha256']='0'*64
badpath=freeze('hostile-qualified-pin-config-v1.json',badcfg)['path'];bad=run('changed-qualified-pin',prefix+['prepare','--directory',view+'-rejected','--config',badpath],2);check('Stale qualified frontend declaration rejected before creating view','exact qualified policy route binding'in bad['reason']and not Path(view+'-rejected').exists())
prepared=run('qualified-view-prepare',prefix+['prepare','--directory',view,'--config',config_path]);check('View pins actual frontend and wrapper',prepared['schema']=='HistoricalPolicySearchView-v2'and prepared['qualified_entrypoint']==pin('apoly/current_atlas_search_389.py')and prepared['policy_wrapper']==pin(WRAPPER))
result=run('qualified-view-info',prefix+['run','--directory',view,'--','info']);check('Actual wrapper qualified info succeeds',result['returncode']==0 and result['schema']=='PolicyBoundSearchResult-v1'and result['argv'][1]=='apoly/current_atlas_search_389.py'and result['view']==prepared and result['historical_verifiers_unmodified']is True)
check('Actual result uses full current reviewed frontier',result['result']['result']['reviewed_frontier']['reviewed_records']==1284)
for label,args in [('separate',['--config','search-current.json','info']),('joined',['--config=search-current.json','info'])]:
 bad=run('forbidden-config-'+label,prefix+['run','--directory',view,'--',*args],2);check('Prepared config cannot be overridden '+label,'configuration belongs to the prepared view'in bad['reason'])
# Mutate only the private view declaration, never hardlinked repository inputs.
manifest=Path(view)/'.policy-search-view.json';saved=manifest.read_bytes();badmeta=json.loads(saved);badmeta['qualified_entrypoint']['sha256']='0'*64;manifest.write_text(json.dumps(badmeta))
try:
 bad=run('tampered-view-front-end-pin',prefix+['run','--directory',view,'--','info'],2);check('View frontend tampering rejected before native execution','Changed view policy, configuration or entry point'in bad['reason'])
finally:manifest.write_bytes(saved)
# Isolated fault injection confirms the second verifier catches a mid-run change.
spec=importlib.util.spec_from_file_location('qualified_policy_wrapper',R/WRAPPER);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);realrun=m.subprocess.run
calls=[]
def change_during_run(command,**kwargs):
 calls.append(command);changed=json.loads(saved);changed['only_substitution']='other';manifest.write_text(json.dumps(changed));return subprocess.CompletedProcess(command,0,'{}','')
m.subprocess.run=change_during_run
try:
 try:m.run(view,['--','info'])
 except ValueError as error:check('After-execution guard rejects changed declaration',str(error)=='Invalid historical-policy view declaration'and len(calls)==1)
 else:raise ValueError('After-execution declaration change accepted')
finally:m.subprocess.run=realrun;manifest.write_bytes(saved)
check('Restored own view verifies exactly',m.verify(view)==prepared)
check('Old wrapper frozen snapshots and active AGENTS unchanged',all(pin(p)==ref for p,ref in before.items()))
receipt=dict(schema='Theory393QualifiedPolicyRouteEngineeringReview-v1',status='PASS',checks=checks,actual_runs=runs,wrapper=pin(WRAPPER),qualified_entrypoint=pin('apoly/current_atlas_search_389.py'),candidate_configuration=pin(config_path),view=view,final_view_metadata=prepared,old_evidence=list(before.values()),automatic_promotions=0,root_adoption_required=True,current_aliases_mutated=False,mathematical_publication_mutated=False,qualifications=['Positive evidence is an actual wrapper subprocess invoking qualified389 inside its checked historical-policy view.','Post-execution change is explicit isolated fault injection, not an additional native run.','Candidate config is engineering evidence only; root must admit immutable current config/manual v2 and rerun final public validation.'])
ref=freeze('review-v1.json',receipt);print(json.dumps(dict(status='PASS',checks=len(checks),review=ref,wrapper=pin(WRAPPER),view=view),indent=2))
