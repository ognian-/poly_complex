"""Independent metadata-only final-v2 review and actual configured smoke calls.

The 29 cfgv1 execution checks remain pinned evidence, never relabelled cfgv2.
No aliases, admissions, mathematical artifacts or historical views are edited.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import gzip, importlib.util, json, shlex, subprocess

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('readiness438',ROOT/'campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p);m=p.migration_validator()
OLD='theory438-search-current-v1.json';NEW='theory438-search-current-v2.json'
old=json.loads((ROOT/OLD).read_text());new=json.loads((ROOT/NEW).read_text())
old_pin=m.pin(OLD);new_pin=m.pin(NEW)
assert new_pin['sha256']=='5976c29633a98adf3ad6e81ff995e4c5e15d8e14d1c7a6fc95ca3c95f520e7ef'
manifest_path='campaign-code/theory438/root/current-addendum-artifacts-v2.json'
manifest=json.loads((ROOT/manifest_path).read_text())
assert manifest['configuration']==new_pin
for name in ('configuration','manual','root_addendum'):m.checked(manifest[name])
addendum=json.loads(m.checked(manifest['root_addendum']))
assert addendum['root_adjudicated'] is True and addendum['adjudicated_by']=='root'
assert type(addendum['automatic_promotions']) is int and addendum['automatic_promotions']==0
assert addendum['baseline_configuration']==old_pin
review_pin=m.pin(HERE/'public-review-v1.json');review=json.loads(m.checked(review_pin))
assert review['status']=='PASS-ADVISORY' and review['configuration']==old_pin
assert len(review['tests'])==29 and addendum['full_runtime_review']==review_pin
for test in review['tests']:
    if 'evidence' in test:m.checked(test['evidence'])

expected_changed={'current_qualification_addendum','current_runtime_validation','documentation_revision','immutable_configuration','immutable_manual','known_runtime_limitations','manual','policy_bound_native_search','previous_documentation_configuration','resolved_runtime_limitations','schema','status','theory438_policy_migration'}
changed={key for key in old.keys()|new.keys() if old.get(key)!=new.get(key)}
assert changed==expected_changed==set(manifest['changed_top_level_keys'])
assert new['current_qualification_addendum']==manifest['root_addendum']
assert new['current_runtime_validation']==review_pin
assert new['documentation_revision']=='theory438-v2' and new['schema']=='Theory438CurrentSearch-v2'
assert new['immutable_configuration']==NEW and new['immutable_manual']==new['manual']=='theory438-search-manual-v2.md'
assert new['previous_documentation_configuration']==old_pin
assert new['known_runtime_limitations']==[]
assert new['resolved_runtime_limitations']==[dict(historical_limitation=old['known_runtime_limitations'][0],resolved_by=manifest['root_addendum'],runtime_evidence=review_pin)]
assert len(old['known_runtime_limitations'])==1
native=deepcopy(old['policy_bound_native_search']);native['prepare']=native['prepare'].replace(OLD,NEW)
assert new['policy_bound_native_search']==native
migration=deepcopy(old['theory438_policy_migration']);migration.update(final_mathematical_configuration_verification_pending=False,final_mathematical_runtime_review=review_pin)
assert new['theory438_policy_migration']==migration
assert type(new['automatic_promotions']) is int and new['automatic_promotions']==0
manual=(ROOT/new['immutable_manual']).read_text()
assert OLD not in manual and '--config '+NEW in manual
assert 'read-only SQLite caches' in manual and 'integral donor marking and field descent remain open' in manual
for ref in (new['reviewed_frontier']['manifest'],new['checked_source_services']['manifest']):m.checked(ref)
aliases_before={name:m.pin(name) for name in ('search-current.json','search-manual.md')}
tests=[]
def save(name,value):
    path=HERE/f'final-readiness-{name}-v2.json.gz'
    path.write_bytes(gzip.compress(json.dumps(value,sort_keys=True).encode(),mtime=0))
    return m.pin(path)
def complete(name,value):
    tests.append(dict(name=name,status='PASS',evidence=save(name,value)))
    print(name,'PASS',flush=True)
def cli(command):
    result=subprocess.run(command,cwd=ROOT,text=True,capture_output=True,timeout=420)
    assert result.returncode==0,(command,result.returncode,result.stderr,result.stdout)
    return dict(argv=command,returncode=result.returncode,stdout=json.loads(result.stdout),stderr=result.stderr)

complete('metadata-only-diff',dict(changed_keys=sorted(changed),changes={key:dict(before=old.get(key),after=new.get(key)) for key in sorted(changed)},all_other_fields_exactly_equal=True))
fresh_path='campaign-code/theory438/root/fresh-manual-preparation-v1.json'
fresh=json.loads((ROOT/fresh_path).read_text());fresh_before=p.verify(fresh['directory'])
assert fresh_before==fresh and fresh['configuration']==OLD and fresh['configuration_sha256']==old_pin['sha256']
assert 'reuse_source' not in fresh and 'independent_private_review_only' not in fresh
p.policy()
complete('independent-root-default-fresh-view-verification',dict(root_execution_receipt=m.pin(fresh_path),metadata=fresh,execution_performed_by='root',independent_view_and_current_policy_verification=True))

source=ROOT.parent/'poly_complex-theory438-final-independent-v1';source_before=p.verify(source)
target=ROOT.parent/'poly_complex-theory438-final-independent-v2'
assert source_before['configuration']==OLD and source_before['configuration_sha256']==old_pin['sha256']
prepare=shlex.split(new['policy_bound_native_search']['prepare'].replace('SIBLING_DIRECTORY',str(target)))
prepared=cli(prepare+['--reuse',str(source)]);meta=prepared['stdout']
assert meta==p.verify(target) and meta['configuration']==NEW and meta['configuration_sha256']==new_pin['sha256']
assert meta['reuse_source_configuration_sha256']==old_pin['sha256']
assert 'independent_private_review_only' not in meta and p.verify(source)==source_before
for ref in meta['readonly_intake_cache_pins']:
    m.checked(ref);assert p.digest(target/ref['path'])==ref['sha256']
complete('actual-final-v2-helper-preparation',prepared)

command=shlex.split(new['policy_bound_native_search']['run'].replace('SIBLING_DIRECTORY',str(target)));assert command.pop()=='COMMAND'
with ThreadPoolExecutor(max_workers=4) as pool:
    wrapped=pool.submit(cli,command+['info'])
    queried=pool.submit(cli,['python3','apoly/current_atlas_search_qualified_435.py','--config',NEW,'query','Theory438','--reviewed-only','--limit','12'])
    listed=pool.submit(cli,['python3','apoly/checked_source_service_context_429.py','--config',NEW,'list','--query','Theory438'])
    info=cli(['python3','apoly/reviewed_frontier_qualified_435.py','--config',NEW,'info'])
    assert info['stdout']['records']==4359;complete('actual-final-v2-reviewed-info',info)
    for identifier in ('t438-k3-actual-Kummer-quotient','t438-octic-full36-ambient-integral-sector','t438-moving-full-plane-integral-lattice'):
        out=cli(['python3','apoly/reviewed_frontier_qualified_435.py','--config',NEW,'get',identifier])
        assert out['stdout']['found'] is True and out['stdout']['record']['id']==identifier and out['stdout']['record']['full_parent_closed'] is False
        complete('actual-final-v2-get-'+identifier,out)
    query=queried.result();assert query['stdout']['result']['reviewed_frontier']['matches'];complete('actual-final-v2-manual-broad-reviewed-query',query)
    listed=listed.result();ids={row['id'] for row in listed['stdout']['matches']}
    registry=json.loads(m.checked(new['checked_source_services']['manifest']))
    assert len(registry['services'])==439 and {r['id'] for r in registry['services'][-4:]}<=ids
    complete('actual-final-v2-manual-service-discovery',listed)
    wrapped=wrapped.result();out=wrapped['stdout']
    assert out['view']['configuration']==NEW and out['view']['configuration_sha256']==new_pin['sha256']
    assert out['review_mode']=='root-admitted' and out['current_native_admission_checked_before_and_after'] is True
    assert out['new_component_uses_historical_policy_view'] is False
    assert out['result']['result']['reviewed_frontier']['records']==4359
    assert out['result']['result']['native_principal_product_extension']['current_entrypoint_rule_union']==436
    assert out['result']['result']['native_principal_product_extension']['current_entrypoint_interface_union']==443
    complete('actual-final-v2-manual-wrapper-info-all-native-admissions',wrapped)

assert m.pin(OLD)==old_pin and m.pin(NEW)==new_pin
assert p.verify(source)==source_before and p.verify(target)==meta and p.verify(fresh['directory'])==fresh_before
assert {name:m.pin(name) for name in aliases_before}==aliases_before
for ref in meta['readonly_intake_cache_pins']:
    m.checked(ref);assert p.digest(target/ref['path'])==ref['sha256']
report=dict(schema='Theory438FinalCurrentReadinessReview-v2',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,configuration=new_pin,manual=manifest['manual'],root_addendum=manifest['root_addendum'],addendum_artifacts=m.pin(manifest_path),prior_full_integration=review_pin,tests=tests,actual_final_v2_dispatches=[test['name'] for test in tests if test['name'].startswith('actual-final-v2')],unchanged_v1_execution_evidence=dict(configuration=old_pin,review=review_pin,checks=29,includes=['all eight exact gets','four service positive, changed and hostile dispatches','inherited repaired421 recipe','live native17x11=187 and Boolean rejection','historical Euler construction','full combined Source query'],reexecuted_under_final_v2=False),preserved_bindings=dict(all_other_configuration_fields_exact=True,reviewed_records=4359,checked_services=439,native_rules=436,native_interfaces=443,mathematical_native_additions=0),helper_v2_direct_source_provenance_verified=True,root_fresh_default_preparation_independently_verified=True,current_policy_checked=True,aliases_mutated=False,aliases_before_and_after=aliases_before,validation_script=m.pin(Path(__file__)),authority='Final-v2 metadata and actual configured discovery/wrapper binding smoke. Unchanged mathematical execution is the explicitly pinned cfgv1 evidence, not claimed as v2 replay. Campaign closure and alias activation remain root-local.')
(HERE/'public-review-v2.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=report['status'],tests=len(tests),receipt=m.pin(HERE/'public-review-v2.json'))),flush=True)
