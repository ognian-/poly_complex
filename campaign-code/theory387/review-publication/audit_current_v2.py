"""Audit the additive deployment repair against actual current public receipts."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
D='campaign-code/theory387/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def exact(x):assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']};return read(x['path'])if x['path'].endswith('.json')else None
old=read('theory387-search-current-v1.json');new=read('theory387-search-current-v2.json');repair=read('theory387-search-deployment-repair-v1.json')
assert repair['root_adjudicated'] and repair['new_math_records']==repair['new_service_implementations']==repair['new_native_rules']==repair['new_native_interfaces']==0
for k in ['initial_publication','old_admission','new_admission','old_configuration','new_configuration','old_manual','new_manual','failure']:exact(repair[k])
assert (R/'search-current.json').read_bytes()==(R/'theory387-search-current-v2.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory387-search-manual-v2.md').read_bytes()
for k in ['data','data_dependency','runtime_revision','reviewed_frontier','current_written_atlas','current_written_grammar','current_written_coordinates','root_input_versions']:assert new[k]==old[k],('changed mathematical input',k)
assert {k:v for k,v in old['checked_source_services'].items()if k!='admission'}=={k:v for k,v in new['checked_source_services'].items()if k!='admission'}
a=exact(old['checked_source_services']['admission']);b=exact(new['checked_source_services']['admission'])
assert a['schema']=='RootCheckedServiceAdmission-v1' and b['schema']=='CheckedSourceServiceAdmission-v1'
assert a['decisions']==b['decisions'] and len(b['decisions'])==134 and b['adjudicated_by']=='root' and b['status']=='ADMITTED-CHECKED-INSTANCES' and b['automatic_promotions']==0
assert exact(new['checked_source_services']['manifest'])['services'][:109]==read('atlas-deltas/theory386/checked-source-services-v1.json')['services']
actual=[]
for n in ['current-service-list-v2.json','current-service-execute-v2.json','current-paper-query-v2.json']:
 p=D+'review-publication/'+n;d=read(p);assert d['configuration']['sha256']==pin('theory387-search-current-v2.json')['sha256'] and d['automatic_promotions']==0;actual.append(pin(p))
listing=read(D+'review-publication/current-service-list-v2.json');assert len(listing['matches'])==25 and listing['execution_requires_literal_input']
assert all(s['native_source_port']is False and s['capability']=='checked-instance'for s in listing['matches'])
execution=read(D+'review-publication/current-service-execute-v2.json');assert execution['status']=='checked' and execution['service']=='t387-exact-metric-profile' and execution['child_returncode']==0
assert not execution['native_source_port'] and not execution['atlas_mutated'] and not execution['geometry_or_unsupplied_receiver_inferred'] and execution['output']['affine_rank']==3
query=read(D+'review-publication/current-paper-query-v2.json')['result']['reviewed_frontier'];assert query['matches'][0]['id']=='t387-work2-source-saddle-variance' and query['library_records']==866 and query['native_checker_calls']==0 and query['Source_instances']==0 and not query['native_input_inferred']
assert any('2609.17252v1'in x['source_papers']for x in query['matches'][0]['record']['source_mechanism_applications'])
report=dict(schema='Theory387IndependentCurrentDeploymentAudit-v2',status='PASS',initial_mathematical_publication=pin('theory387-scoped-math-publication-v1.json'),initial_artifact_audit=pin(D+'review-publication/published-audit-v1.json'),initial_audit_scope_qualification=pin(D+'review-publication/publication-audit-scope-qualification-v1.json'),repair=pin('theory387-search-deployment-repair-v1.json'),current_configuration=pin('theory387-search-current-v2.json'),current_manual=pin('theory387-search-manual-v2.md'),active_aliases_equal_snapshots=True,unchanged_math_records=63,unchanged_registry_services=134,exact_inherited_prefix=109,new_service_contracts=25,actual_default_configuration_calls=actual,current_source_paper_query_rank=1,actual_metric_profile_affine_rank=3,checked_instance_is_not_native_source=True,native_rules=427,native_interfaces=439,prior_failed_deployment_preserved=True,separate_full_manual_and_all25_validation_required=True,automatic_promotions=0)
p=O/'published-audit-v2.json';data=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==data;p.write_bytes(data)
print(json.dumps(dict(status='PASS',current='Theory387-v2',actual_calls=3,new_services_discovered=25)))
