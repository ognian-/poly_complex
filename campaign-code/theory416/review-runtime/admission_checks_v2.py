"""Fresh admission/ABA checks on private fixtures; no public installation."""
from independent_checks_v1 import *
from theory261_search import ObjectRegistry, SearchEngine

router=mod(RT/'current_atlas_search_416.py','review_router_admission416')
doc=load(RT/'native/candidate-admission-v2.json')
rows=[]
for name,edit in [
    ('false-root-claim-on-candidate',lambda z:z.update(root_adjudicated=True)),
    ('wrong-component-location',lambda z:z.update(component_entrypoint='campaign-code/theory416/root/native-composition/component_v1.py')),
    ('drop-principal-producer',lambda z:z.update(dependencies=[r for r in z['dependencies']if r['path']!='campaign-code/theory416/root/marking/catalog_principal114_v1.py'])),
    ('changed-engine-contract',lambda z:z.update(engine_contract_digest='0'*64))]:
    candidate=copy.deepcopy(doc);edit(candidate)
    try:
        router.validate_admission(candidate,candidate=True)
        component=router.component(candidate)
        given=load(RT/'native/public-ready-given-v1.json')
        engine=component.engine(given);router.verify_engine(engine,candidate)
    except (ValueError,KeyError)as exc:rows.append(dict(case=name,rejected=True,reason=str(exc)))
    else:raise AssertionError(name)

fixture=D/'fixtures/current-bytes.txt';fixture.parent.mkdir(exist_ok=True)
fixture.write_bytes(b'Independent review fixture A\n')
rel=str(fixture.relative_to(ROOT));original=fixture.read_bytes()
engine=SearchEngine(ObjectRegistry([]),pins={rel:sha256(original).hexdigest()})
engine._verify();fixture.write_bytes(b'Independent review fixture B\n')
try:engine._verify()
except ValueError as exc:changed_error=str(exc)
else:raise AssertionError('Changed dependency accepted')
fixture.write_bytes(original);engine._verify()

cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),'-B',str(RT/'current_atlas_search_416.py'),'--config',str(RT/'search-current-snapshot-v1.json'),'info']
cp=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);assert cp.returncode==0,(cp.stdout,cp.stderr)
out=json.loads(cp.stdout)
save('inherited-info-v1.json.gz',dict(command=cmd,exit_code=cp.returncode,output=out,stderr=cp.stderr))
save('admission-checks-v1.json',dict(schema='Theory416IndependentAdmissionChecks-v1',status='PASS',
    guards=rows,inherited_info_route_passed=True,ABA=dict(observed_B_rejected=True,error=changed_error,restored_A_accepted=True,
    mutation_history_certified=False,atomic_snapshot_certified=False,fixture=pin(fixture)),
    public_installation_performed=False,automatic_promotions=0))
print('PASS four fresh admission guards, inherited info route, and current-byte ABA boundary')
