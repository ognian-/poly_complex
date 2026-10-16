from pathlib import Path
from hashlib import sha256
import json,importlib.util,sys,copy
ROOT=Path.cwd();D=ROOT/'campaign-code/theory422';OUT=D/'review-runtime';checks=[]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def load(p,name):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
def ck(n,c):checks.append(dict(name=n,passed=bool(c)));assert c,n
def reject(n,f):
 try:f();ok=False
 except (ValueError,AssertionError,KeyError,TypeError):ok=True
 ck(n,ok)
seal=read('campaign-code/theory422/runtime/seal-v2.json');ck('297 repaired sealed files',len(seal['files'])==297)
for r in seal['files']:ck('Current seal '+r['path'],r==pin(r['path']))
old=read('campaign-code/theory422/runtime/seal-v1.json');ck('175 original seal members preserved',len(old['files'])==175 and all(r==pin(r['path'])for r in old['files']))
ts=load(D/'runtime/proposed_trajectory_schema_v2.py','trajectory_schema_v1');pe=load(D/'runtime/proposed_publication_evidence_v5.py','independent_publication_adapter')
rolemap=read('campaign-code/theory422/runtime/publication-role-map-v3.json');roles=rolemap['roles'];adoption=dict(roles=roles)
ts.pin_tree(rolemap,pin);runtime=pe.runtime_publication_view(read,pin,adoption);ck('Current exact runtime publication projection',runtime['status']=='PASS'and runtime['total_services']==303 and runtime['inherited_service_count']==298 and runtime['new_services']==5 and runtime['view_is_execution_receipt']is False and runtime['admitted_native_ports']==0 and runtime['public_admission_performed']is False)
trajectory=ts.validate(read(roles['evaluation']['path']),read,pin);ck('Current trajectory qualified historical projection',trajectory['status']=='PASS'and trajectory['historical_runtime_version']==1 and trajectory['current_runtime_version']==2 and trajectory['current_version_trajectory_execution']is False)
for change,name in [({'current_version_trajectory_execution':True},'Retroactive v2 execution claim'),({'learned_policy':True},'Unprovided trained model'),({'actual_runtime_version':2},'Rewritten historical version')]:
 t=read(roles['evaluation']['path']);t.update(change);reject(name,lambda t=t:ts.validate(t,read,pin))
# The root-adoption object below is an in-memory validator fixture only.
# It is never written to root or used as authority for public admission.
proposal=read(roles['reviewed_contracts']['path']);rp='campaign-code/theory422/root/candidate-service-contracts-v999.json';fixture=copy.deepcopy(proposal);fixture.update(root_adjudicated=True,root_admission_pending=True,mathematics_changed=False,selection_input=roles['reviewed_contracts'])
def fixture_pin(x):
 if x==rp:
  b=json.dumps(fixture,sort_keys=True).encode();return dict(path=x,bytes=len(b),sha256=sha256(b).hexdigest())
 return pin(x)
def fixture_read(x):return fixture if x==rp else read(x)
a=copy.deepcopy(adoption);a['roles']['root_contracts']=fixture_pin(rp);a['role_owners']={k:('root'if k=='root_contracts'else v['path'].split('/')[2])for k,v in a['roles'].items()}
pe.validate_evidence_roles(a,fixture_pin);bridge=pe.service_contract_bridge(fixture_read,fixture_pin,a,runtime,a['roles']['root_contracts']);ck('Exact service bridge fixture no native cast',bridge['exact_services_preserved']and bridge['arithmetic_or_execution_changed']is False)
bad=copy.deepcopy(a);bad['roles']['runtime']['sha256']='0'*64;reject('Changed current role pin',lambda:pe.validate_evidence_roles(bad,fixture_pin))
bad=copy.deepcopy(a);bad['role_owners']['runtime']='root';reject('Wrong current role owner',lambda:pe.validate_evidence_roles(bad,fixture_pin))
bad=copy.deepcopy(a);bad['native_composition_admission']={};reject('Unprovided native promotion',lambda:pe.declared_native_additions(bad,read,pin))
# Actual metadata provenance is service-specific after correction.
review=read(roles['contract_review']['path']);ck('Service-specific review provenance',len({r['current_math_authority']for r in review['services']})==5 and all(r['advisory_review_provenance']==pin(r['advisory_review_provenance']['path'])for r in review['services']))
# Exact prefix, suffix and IDs are checked independently of proposed view.
registry=read('campaign-code/theory422/runtime/proposed-service-registry-v3.json');oldreg=read('atlas-deltas/theory421/checked-source-services-v1.json');ck('298 inherited plus five candidate services',registry['services'][:298]==oldreg['services']and registry['services'][298:]==proposal['services']and len({r['id']for r in registry['services']})==303)
result=dict(schema='Theory422IndependentAdapterReview-v1',status='PASS-BOUNDED-ROOT-INSTALLATION-AND-PUBLIC-EXECUTION-SEPARATE',checks=checks,runtime_view=runtime,qualified_historical_trajectory_view=trajectory,fixture_qualification='The root service-contract validator fixture existed only in memory and was not an authority record or public admission.',reviewed_adapter=pin(D/'runtime/proposed_publication_evidence_v5.py'),reviewed_trajectory_adapter=pin(D/'runtime/proposed_trajectory_schema_v2.py'),runtime_role_map=pin(D/'runtime/publication-role-map-v3.json'),current_primary_seal=pin(D/'runtime/seal-v2.json'),remaining=['Root installation must resolve the separately reported raw/publication trajectory manifest collision.','Actual root evidence adoption, independent-role-map check and public command execution must run using these exact selected roles.'],automatic_promotions=0)
(OUT/'adapter-checks-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(checks=len(checks),passed=sum(c['passed']for c in checks)),indent=2))
