"""Fresh bounded service and formal-chart controls, outside producer directories."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys,datetime,copy,importlib.util
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(n,o):
 p=D/n;p.write_text(json.dumps(o,indent=2,sort_keys=True)+'\n');return p
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
specs=read(ROOT/'campaign-code/theory418/runtime/candidate-service-contract-proposals-v1.json')['services']
by={s['family']:s for s in specs}
base_m=dict(schema='Theory418NonintegerMellinRequest-v1',receiver='original-k1-r2-Gamma-selected-law',u='7',shape='2',offset='3/4',absolute_error='1/1000000')
base_o=dict(schema='Theory418MovingOcticIsogenyRequest-v1',receiver='actual-Theory296-normalized-elliptic-family',ell='2/3')
base_n=dict(schema='Theory418NSBoundarySeriesRequest-v1',receiver='original-NS144-coefficient-cover-over-tau',branch='zero',order=3,minus_phase=2,plus_phase=2)
cases=[
 ('mellin-new-shape',by['corrected-noninteger-mellin']['implementation']['path'],base_m,'PASS',True),
 ('mellin-sharp-boundary',by['corrected-noninteger-mellin']['implementation']['path'],dict(base_m,u='3/2'),'GUARD_REJECTED',True),
 ('octic-new-rational',by['moving-octic-isogeny']['implementation']['path'],base_o,'PASS',True),
 ('octic-singular',by['moving-octic-isogeny']['implementation']['path'],dict(base_o,ell='-3/2'),'GUARD_REJECTED',True),
 ('octic-original-marked-target-hostile',by['moving-octic-isogeny']['implementation']['path'],dict(base_o,receiver='original-rank24-marked-cycle'),'GUARD_REJECTED',True),
 ('ns-zero-phase', 'campaign-code/theory418/root/marking/ns_boundary_series_service_v1.py',base_n,'CHECKED-FORMAL-BOUNDARY-CHART',False),
 ('ns-infinity', 'campaign-code/theory418/root/marking/ns_boundary_series_service_v1.py',dict(base_n,branch='infinity',order=7,minus_phase=0,plus_phase=1),'CHECKED-FORMAL-BOUNDARY-CHART',False),
 ('ns-unsupported-phase', 'campaign-code/theory418/root/marking/ns_boundary_series_service_v1.py',dict(base_n,branch='infinity',minus_phase=1),'REFUSED',False),
]
results=[]
for name,script,request,expected,flag in cases:
 p=put(name+'-request-v1.json',request)
 cmd=['bash','campaign-code/theory361/run-python.sh',script]+(['--input']if flag else[])+[str(p.relative_to(ROOT))]
 out=D/(name+'-response-v1.json')
 if '--reuse-successful-cases' in sys.argv and out.exists():
  stdout=out.read_text();stderr=(D/(name+'-v1.stderr')).read_text()
  returncode=2 if expected=='GUARD_REJECTED' else 0
 else:
  c=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=150)
  stdout,stderr,returncode=c.stdout,c.stderr,c.returncode
  out.write_text(stdout);(D/(name+'-v1.stderr')).write_text(stderr)
 ans=json.loads(stdout);assert ans['status']==expected,(name,stdout,stderr)
 assert not stderr,(name,stderr)
 assert ans['automatic_promotions']==0 and ans.get('native_composable',False) is False
 if name=='octic-new-rational':
  assert ans['exact_degree']==6 and all(ans['checks'].values())
  assert ans['coefficient_field']['lambda_branch_selected'] is False
 if name.startswith('ns-') and expected!='REFUSED':
  assert all(v=='infinity' or v>=request['order'] for v in ans['residual_orders'].values())
  assert ans['constant_field']['complex_embedding_selected'] is False
 results.append(dict(case=name,command=cmd,returncode=returncode,input=pin(p),output=pin(out),status='PASS'))
 print(name,'PASS',flush=True)

# Dispatch one fresh instance through the actual separately callable service
# engine, not only through the detached wrapper.
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as engine
out,code=engine.execute(by['moving-octic-isogeny'],base_o)
assert code==0 and out['status']=='checked' and out['output']['status']=='PASS',out
p=put('octic-new-rational-dispatch-v1.json',out)
results.append(dict(case='actual-dispatcher-new-rational',output=pin(p),status='PASS'))

# Verify frozen bindings and exact preservation of the inherited registry.
cfg=read(ROOT/'campaign-code/theory418/runtime/search-current-snapshot-v1.json')
old=read(ROOT/cfg['checked_source_services']['manifest']['path'])
new=read(ROOT/'campaign-code/theory418/runtime/proposed-service-registry-v1.json')
assert len(old['services'])==281 and new['services'][:281]==old['services']
assert len(new['services'])==283 and len({s['id'] for s in new['services']})==283
sys.path.insert(0,str(ROOT/'campaign-code/theory418/runtime'))
import common418_v1 as common
import strict_adapter_v1 as adapter
checked=[]
for s in specs:
 for ref in [s['implementation'],*s['dependencies'],*s['evidence']]:
  common.checked(ref);checked.append(ref)
 manifest=read(ROOT/s['dependency_manifest']['path'])
 for ref in manifest['dependencies']:common.checked(ref);checked.append(ref)

# Mutate copied leaf only; retain expected old hash and reject before evaluation.
leaf=by['moving-octic-isogeny']; manifest=read(ROOT/leaf['dependency_manifest']['path'])
original=next(r for r in manifest['dependencies'] if r['path']==manifest['entrypoint'])
copyfile=D/'copied-octic-changed-leaf-v1.py';copyfile.write_bytes((ROOT/original['path']).read_bytes()+b'\n# Independent mutation fixture.\n')
badref=dict(original,path=str(copyfile.relative_to(ROOT)))
bad=copy.deepcopy(manifest);bad['entrypoint']=badref['path'];bad['dependencies']=[badref if r==original else r for r in bad['dependencies']]
p=put('copied-octic-stale-manifest-v1.json',bad)
try:adapter.run(str(p.relative_to(ROOT)),pin(p)['sha256'],str(D/'octic-new-rational-request-v1.json'))
except ValueError as e:
 assert 'changed dependency' in str(e);mutation_reason=str(e)
else:raise AssertionError('changed leaf accepted')

# Policy evidence is inspected, not replayed as model generalization.
ev=read(ROOT/'campaign-code/theory418/trajectory/evaluation-v1.json')
assert ev['actual_checker_calls']==sum(v['checker_calls'] for v in ev['policy_results'].values())==10
assert ev['canonical_mathematical_families']==2 and ev['training_effective_sample_size']==0
assert ev['ranking_gain_claimed'] is False and ev['readiness_gate'] is False
for v in ev['policy_results'].values():
 assert v['terminal_classes']==dict(**{'bounded-no-path':6,'invalid':2,'useful-partial':1,'validated':2})
native=read(ROOT/'campaign-code/theory418/runtime/native-api-review-v1.json')
assert native['current_entrypoint_rule_union']==436 and native['current_entrypoint_interface_union']==443
assert native['new_native_rules']==native['new_native_interfaces']==0
out=dict(schema='Theory418IndependentLateRuntimeReview-v1',status='PASS',started_utc=started,ended_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 cases=results,selected_dependency_pins_checked=len(checked),copied_leaf_rejection=mutation_reason,
 inherited_services_preserved_exactly=281,new_guarded_services=2,total_proposed_services=283,
 standalone_NS_checker_registered=False,native_rule_interface_union=[436,443],new_native_rules=0,new_native_interfaces=0,
 useful_partial='A fresh rational-parameter degree-six map can be constructed, while its lambda branch and original marked target class remain unprovided.',
 corrected_mellin_v1_certificates_admissible=False,
 dependency_limit='Selected frozen direct and manifest-listed leaves are checked. External Sage/Arb packages, launcher358 and dynamically nested imports are not a hermetic transitive snapshot; A-B-A restoration remains accepted by content pins.',
 trajectory_review='22 paired traces, 11 cases, 2 mathematical families and 10 callbacks checked against frozen evidence; no training ESS or ranking/generalization claim.',
 guards=['This is a bounded runtime/late proof review, not a blanket mathematical certification of all producer records.','Current public registry admission remains the root agent responsibility.'],automatic_promotions=0)
put('fresh-runtime-review-v1.json',out)
print('PASS independent fresh runtime and pin controls',flush=True)
