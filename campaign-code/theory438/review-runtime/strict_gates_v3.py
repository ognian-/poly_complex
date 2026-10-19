"""Review v3 strict boundaries using conspicuously unadmitted fixtures only."""
from pathlib import Path
from copy import deepcopy
import importlib.util,json,subprocess
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;BASE=ROOT/'campaign-code/theory438/policy-migration'
s=importlib.util.spec_from_file_location('v3',BASE/'policy_bound_search_438_v3.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p);m=p.migration_validator()
FIX=HERE/'UNADMITTED-fixtures-v3';FIX.mkdir(exist_ok=True)
rows=[]
def put(name,value):
 path=FIX/name;path.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n');return m.pin(path)
def reject(name,f):
 try:f()
 except (ValueError,TypeError,KeyError,OSError) as exc:rows.append(dict(name=name,status='EXPECTED-REJECTION',reason=str(exc)));return
 raise AssertionError(name+' accepted')
valid={}
for kind in ['independent_review','root_admission']:
 valid[kind]=dict(schema='Theory438NativePolicyIndependentReview-v1' if kind=='independent_review' else 'Theory438NativePolicyMigrationRootAdmission-v1',status='PASS-ADVISORY' if kind=='independent_review' else 'ADMITTED-POLICY-MIGRATION',root_adjudicated=kind=='root_admission',current_policy=m.POLICY,wrapper=m.pin(m.WRAPPER),validator=m.pin(m.VALIDATOR),automatic_promotions=0,fixture_only=True,authority='UNADMITTED PRIVATE STRUCTURAL TEST FIXTURE; NO PUBLIC AUTHORIZATION')
refs={kind:put(kind+'.json',value) for kind,value in valid.items()}

def final(number):
 d=json.loads((BASE/f'candidate-admission-{number}-v3.json').read_text());d.update(status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root',authority='UNADMITTED PRIVATE TEST FIXTURE; STRUCTURAL PARSER TEST ONLY; NO PUBLIC AUTHORIZATION')
 for kind,ref in refs.items():d['policy_migration'][kind]=ref;d['evidence'].append(ref)
 return d
for kind in valid:
 for value in [False,True,0.0,1,-1,'0',None]:
  d=final(415);review=deepcopy(valid[kind]);review['automatic_promotions']=value;ref=put(f'{kind}-bad-{len(rows)}.json',review);d['policy_migration'][kind]=ref;d['evidence'].append(ref)
  reject(kind+'-promotions-'+repr(value),lambda:m.validate(d,415))
 for field,value in [('status','ADVISORY'),('root_adjudicated',not valid[kind]['root_adjudicated']),('schema','wrong'),('wrapper',m.pin(BASE/'policy_bound_search_438_v2.py')),('validator',m.pin(BASE/'migration_contract_v2.py'))]:
  d=final(415);review=deepcopy(valid[kind]);review[field]=value;ref=put(f'{kind}-bad-{len(rows)}.json',review);d['policy_migration'][kind]=ref;d['evidence'].append(ref)
  reject(kind+'-wrong-'+field,lambda:m.validate(d,415))
 d=final(415);d['evidence'].remove(refs[kind]);reject(kind+'-missing-evidence',lambda:m.validate(d,415))
for number in [415,416,417]:
 d=final(number);m.validate(d,number);rows.append(dict(name=f'{number}-integer-zero-structural-positive',status='PASS-UNADMITTED-FIXTURE'))
 old=m.historical(number)[1]
 for field in ['engine_contract_digest','rules','interfaces','raw_types','component_entrypoint']:
  bad=deepcopy(d);bad[field]='altered';reject(f'{number}-changed-{field}',lambda:m.validate(bad,number))
 bad=deepcopy(d);i=next(i for i,x in enumerate(bad['dependencies']) if x['path']=='AGENTS.md');bad['dependencies'][i]=next(x for x in old['dependencies'] if x['path']=='AGENTS.md');reject(f'{number}-precise-old-policy-pin',lambda:m.validate(bad,number))
 put(f'native-{number}.json',d)
config=json.loads((BASE/'candidate-config-v3.json').read_text())
for key,number in [('native_recorder_principal_extension',415),('native_recorder_continuation_extension',416),('native_principal_product_extension',417)]:config[key]['admission']=m.pin(FIX/f'native-{number}.json')
config['UNADMITTED_PRIVATE_TEST_FIXTURE']=True
config['private_test_authority']='No current alias; no root authorization; bounded structural test only'
fixtureconfig=put('configuration.json',config)
p.live_native_binding(fixtureconfig['path'])
rows.append(dict(name='complete-strict-live-binding-fixture',status='PASS-UNADMITTED-FIXTURE'))
for name,mutate in [
 ('bool-binding-promotions',lambda c:c['policy_bound_native_search'].update(automatic_promotions=False)),
 ('old-wrapper-binding',lambda c:c['policy_bound_native_search'].update(implementation=m.pin(BASE/'policy_bound_search_438_v2.py'))),
 ('archived-active-policy',lambda c:c['policy_bound_native_search'].update(current_policy=m.pin(p.SNAPSHOT))),
 ('old389-info-route',lambda c:c['reviewed_frontier'].update(combined_entrypoint=p.INHERITED_ENTRYPOINT)),
]:
 bad=deepcopy(config);mutate(bad);ref=put(name+'.json',bad);reject(name,lambda:p.configuration_binding(ROOT/ref['path']))
out=dict(schema='Theory438IndependentStrictGateTests-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,tests=rows,current_policy=m.POLICY,wrapper=m.pin(m.WRAPPER),validator=m.pin(m.VALIDATOR),fixture_configuration=fixtureconfig,fixture_authority='Unadmitted private test fixtures; not root admission or public activation')
(HERE/'strict-gate-results-v3.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=out['status'],checks=len(rows),fixture_configuration=fixtureconfig)))
