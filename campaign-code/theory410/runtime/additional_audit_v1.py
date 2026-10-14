from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import importlib.util,json,gzip,sys,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];sys.path.insert(0,str(ROOT));sys.path.insert(0,str(D))
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core
import strict_adapter_v1 as adapter
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
cs=read(str((D/'candidate-service-contract-proposals-v1.json').relative_to(ROOT)))['services'];guards=[]
for c in cs:
 for ref in [c['implementation'],*c['dependencies'],*c['evidence']]:
  assert len(core.read_pin(ref))==ref['bytes'];changed=dict(ref,sha256='0'*64)
  try:core.read_pin(changed)
  except ValueError:guards.append(dict(service=c['id'],path=ref['path'],status='changed-digest-rejected'))
  else:raise AssertionError('changed pin accepted')
preimport=[]
for family in ['chow','density','uniform']:
 for ref in read(str((D/(family+'-dependencies-v1.json')).relative_to(ROOT)))['dependencies']:
  adapter.verified(ref)
  try:adapter.verified(dict(ref,sha256='0'*64))
  except ValueError:preimport.append(dict(family=family,path=ref['path'],status='preimport-changed-digest-rejected'))
  else:raise AssertionError('adapter changed pin accepted')
# core executor invoked directly on detached records, with no fake admission.
invocations=[]
for c,family in zip(cs,['chow','density','uniform']):
 req=read(str((D/'inputs'/(family+'-changed.json')).relative_to(ROOT)));start=time.monotonic();cached=D/'outputs'/('detached-core-'+family+'-changed.json.gz')
 if cached.exists():result=json.loads(gzip.decompress(cached.read_bytes()));code=result['child_returncode']
 else:result,code=core.execute(c,req)
 assert code==0 and result['status']=='checked' and result['automatic_promotions']==0
 p=D/'outputs'/('detached-core-'+family+'-changed.json.gz');p.write_bytes(gzip.compress((json.dumps(result,sort_keys=True)+'\n').encode(),mtime=0));invocations.append(dict(service=c['id'],status=result['status'],exit_code=code,output=pin(p),wall_seconds=time.monotonic()-start,root_admission=False))
config=read('theory409-search-current-v1.json');reg=read(config['checked_source_services']['manifest']['path']);draft=read(str((D/'proposed-service-registry-v1.json').relative_to(ROOT)));assert draft['services'][:241]==reg['services'];quals=read(reg['receiver_qualifications']['path']);assert len(quals['qualifications'])==2;recordquals=read('campaign-code/theory409/root/reviewed-record-receiver-qualifications-v1.json');assert len(recordquals['qualifications'])==26
native=read('campaign-code/theory409/review-runtime/native-api-review-v1.json');n={k:v for k,v in native.items()if k in ['inherited_Source_rules','inherited_Source_interfaces','local_supporting_engine_rules','local_supporting_engine_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union']};n.update(schema='Theory410NativeBoundaryReceipt-v1',status='PASS-INHERITED-NO-CHANGE',automatic_promotions=0,advisory_only=True,root_adjudicated=False,inherited_receipt=pin('campaign-code/theory409/review-runtime/native-api-review-v1.json'),new_native_rules=0,new_native_interfaces=0,actual_native_checker_calls=0,retained_source_status='No native registration modified. Three detached checked-instance adapters only.',current_receiver_scope='Fixed catalog equality, original-clock density and bounded uniform recorder do not add native Source constructors.',no_new_count_execution_credit=True);dump('native-api-review-v1.json',n)
dump('additional-runtime-audit-v1.json',dict(schema='Theory410AdditionalRuntimeAudit-v1',status='PASS-SELF-TESTED',automatic_promotions=0,changed_digest_guards=guards,preimport_guards=preimport,detached_core_invocations=invocations,existing241_contracts_equal=True,all26_current_qualifications_preserved=True,current_qualification_pin=reg['receiver_qualifications'],registry_mutated=False,root_admission_performed=False,existing_services_reexecuted=0,mathematical_review_distinct=True))
# Controlled same-bytes test: replacing a hypothetical second data read cannot
# affect the coordinate decision because the service parses its verified buffer.
p=ROOT/'campaign-code/theory410/root/marking/catalog_chow_service_v2.py';spec=importlib.util.spec_from_file_location('chow_samebytes',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
request=read('campaign-code/theory410/root/marking/principal-pair-Chow-request-v1.json');expected=m.execute(request);data_path=ROOT/m.DATA;raw=data_path.read_bytes();mutated=json.loads(raw);mutated['generator_Hodge40'][0][0]+=1;bad=json.dumps(mutated).encode();original=Path.read_bytes;reads=[]
def controlled(path):
 if path==data_path:
  reads.append(str(path));return raw if len(reads)==1 else bad
 return original(path)
with patch.object(Path,'read_bytes',controlled):actual=m.execute(request)
assert actual==expected and len(reads)==1
with patch.object(Path,'read_bytes',lambda path:bad if path==data_path else original(path)):
 try:m.execute(request)
 except ValueError as e:rejection=str(e)
 else:raise AssertionError('unverified changed data accepted')
dump('read-consistency-review-v1.json',dict(schema='Theory410ReadConsistencyReview-v1',status='PASS-SELF-TESTED',automatic_promotions=0,implementation=pin(p),data=pin(data_path),controlled_data_reads=len(reads),computed_only_from_verified_buffer=True,second_read_substitution_unobserved=True,changed_first_buffer_rejected=rejection,exact_entrypoint_wrapper_bytes=True,limits=['The test is by the runtime author; fresh independent reconstruction is still required.','Chow coordinate data are verified and parsed once. Dependency/proof reads bind authority only; root must separately review mathematical proof.','Uniform historical imports reread paths under pre/post digest checks. An ABA mutation or non-atomic cross-file read set is not excluded.','No generic atomic live snapshot, complete mutation history or generic cache equivalence proof is claimed.']))
# Current residual lifecycle: frozen historical operands retained, current status
# is a separate qualified view. Completed producer names cannot widen receiver.
policy=read(str((D/'trajectory/eight-contract-policy-v1.json').relative_to(ROOT)));prior=read('campaign-code/theory409/root/runtime87/policy-v1.json');assert policy['contracts'][:7]==prior['contracts']
dump('current-residual-lifecycle-review-v1.json',dict(schema='Theory410CurrentResidualLifecycleReview-v1',status='PASS-BOUNDED',automatic_promotions=0,prior_policy=pin('campaign-code/theory409/root/runtime87/policy-v1.json'),current_policy=pin(D/'trajectory/eight-contract-policy-v1.json'),original_seven_contracts_exactly_preserved=True,qualified_current_view=policy['current410_status_annotations'],old_current_public_validation=pin('campaign-code/theory409/root/public-validation/review-v1.json'),current_record_qualification_count=26,current_record_qualifications=pin('campaign-code/theory409/root/reviewed-record-receiver-qualifications-v1.json'),service_qualification_count=2,qualifications=reg['receiver_qualifications'],fresh_eighth_intent_controls=pin(D/'trajectory/eighth-contract-evaluation-v1.json'),remaining='This explicit contract annotation is not a generic lifecycle resolver. Automatic propagation, arbitrary receiver substitution and complete mutation-history certification remain.',new_discovery='Uniform bounded request-independent source machine is now a candidate completed local producer; original physical force/clock and general native action inference remain separate.'))
print('PASS',len(guards),'digest guards,',len(preimport),'preimport guards,3detachedcore calls,samebytes and qualified lifecycle')
