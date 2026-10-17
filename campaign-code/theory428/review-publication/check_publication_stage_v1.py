"""Independent publication-stage content and join checks; no install."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
P=R/'campaign-code/theory428/publication-engineering/publication-stage-v1.json'
def pin(p):
 if type(p)is str:p=R/p
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(p):
 b=(R/p['path']).read_bytes();assert len(b)==p['bytes']and sha256(b).hexdigest()==p['sha256'],p['path'];return b
def read(p):return json.loads(checked(p))
m=json.loads(P.read_bytes());assert pin(P)['sha256']=='96b620b31b26c19b91b9fefdfbbdf5866924fb5b8eb3fe030b38c871cceba087'
a=read(m['root_admission']);assert a['root_adjudicated']is True and a['adjudicated_by']=='root'
outputs={r['destination']:r for r in m['outputs']};assert len(outputs)==len(m['outputs'])==36
for dest,r in outputs.items():
 b=checked(r['staged']);assert r['expected']==dict(path=dest,bytes=len(b),sha256=sha256(b).hexdigest())
 assert r['mutable']==(dest=='global-relation-complex-roadmap.md')
 if r['mutable']:
  prev=r['expected_previous'];assert len(b)>prev['bytes']and sha256(b[:prev['bytes']]).hexdigest()==prev['sha256']
for p in m['inputs']:checked(p)
def staged(dest):return json.loads(checked(outputs[dest]['staged']))
records=staged('atlas-deltas/theory428/reviewed-records-v1.json')['records'];selected=read(a['selected_records'])
assert records==selected['records']and len(records)==35
assert all(r['semantic_executable']is False and r['full_parent_closed']is False and r['native_ports']==0 for r in records)
ids={r['id']for r in records};assert len(ids)==35
config=staged('theory428-search-current-v1.json');base=json.loads((R/'theory427-search-current-v2.json').read_bytes())
assert all(config[k]==base[k]for k in ['data','runtime_revision','entrypoint'])
assert config['reviewed_frontier']['entrypoint']=='apoly/reviewed_frontier_qualified_428.py'
assert config['reviewed_frontier']['combined_entrypoint']=='apoly/current_atlas_search_qualified_428.py'
for p in [a['reviewed_search_frontend'],a['combined_search_frontend']]:
 checked(p);assert p in config['reviewed_frontier']['operator_dependencies']
assert config['reviewed_frontier']['current_receiver_qualifications']==a['receiver_qualifications']
quals=read(a['receiver_qualifications']);assert len(quals['qualifications'])==914
assert {q['record_id']for q in quals['qualifications']}==set(config['reviewed_frontier']['required_qualification_record_ids'])
oldreg=read(base['checked_source_services']['manifest']);reg=staged('atlas-deltas/theory428/checked-source-services-v1.json');new=read(a['new_service_contracts'])['services']
assert reg['services'][:340]==oldreg['services']and reg['services'][340:]==new and len(new)==14 and len(reg['services'])==354
assert {x for r in records for x in r.get('callable_services',[])}=={s['id']for s in new}
assert all(s['implementation']['path']=='campaign-code/theory428/publication-engineering/service-inputs-v2/checked_services_v1.py'for s in new)
serviceadm=staged('campaign-code/theory428/root/checked-service-admission-v1.json');assert len(serviceadm['decisions'])==354
canonical=lambda v:json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
assert {d['id']:d['record_sha256']for d in serviceadm['decisions']}=={s['id']:sha256(canonical(s)).hexdigest()for s in reg['services']}
lib=staged('atlas-deltas/theory428/reviewed-frontier-manifest-v1.json');oldlib=read(base['reviewed_frontier']['manifest']);assert lib['libraries'][:-1]==oldlib['libraries']
assert lib['libraries'][-1]['records']==outputs['atlas-deltas/theory428/reviewed-records-v1.json']['expected']
mathadm=staged('campaign-code/theory428/root/scoped-math-publication-admission-v1.json');assert {d['id']:d['record_sha256']for d in mathadm['decisions']}=={r['id']:sha256(canonical(r)).hexdigest()for r in records}
atlas=staged('atlas-deltas/theory428/atlas/manifest.json');assert atlas['parent_manifest']=='atlas-deltas/theory427/atlas/manifest.json'
newnodes=[]
for col,d in atlas['deltas'].items():
 b=checked(outputs[d['path']]['staged']);assert sha256(b).hexdigest()==d['file_sha256'];rows=[json.loads(x)for x in b.splitlines()]
 assert len(rows)==d['record_count']==atlas['collections'][col]['delta_length']
 if col=='nodes':newnodes=[x['payload']for x in rows]
 assert all(x['payload'].get('semantic_executable',False)is False for x in rows)
assert {r['id']for r in newnodes}==ids
for n in newnodes:
 old=next(r for r in records if r['id']==n['id']);assert all(n[k]==v for k,v in old.items())
grammar=staged('atlas-deltas/theory428/grammar-manifest.json');assert grammar['parent_manifest']=='atlas-deltas/theory427/grammar-manifest.json'and grammar['delta_length']==35
grows=[json.loads(x)['payload']for x in checked(outputs['atlas-deltas/theory428/grammar.jsonl']['staged']).splitlines()]
assert {g['receiver_record_id']for g in grows}==ids and all(g['semantic_executable']is False and g['native_binding']is None for g in grows)
coords=staged('theory428-coordinate-delta.json');assert coords['new_count']==8
assert all(r['guards']==next(x['guards']for x in records if x['id']==r['carrier'])for r in coords['records'])
works=[i for g in a['work_groups']for i in g['record_ids']];assert len(works)==35 and set(works)==ids
pub=staged('theory428-scoped-math-publication-v1.json');assert pub['cumulative_reviewed_records']==4099 and pub['new_checked_services']==14 and pub['total_checked_services']==354
assert pub['new_native_rules']==pub['new_native_interfaces']==0
report=dict(schema='Theory428IndependentPublicationStageReview-v1',status='PASS-BOUNDED-ADVISORY',root_adjudicated=False,automatic_promotions=0,stage=pin(P),root_admission=m['root_admission'],checks=dict(exact_staged_outputs=36,all_input_pins_verified=True,selected_records_exact=35,old_service_prefix_exact=340,new_service_rows_exact=14,total_services=354,all_service_links_resolved=True,qualified_records=914,exact_installed_runtime_pins=True,unchanged_native_data_runtime_entrypoint=True,atlas_nodes=35,written_grammar_additions=35,guarded_coordinate_records=8,work_groups_cover_exact35=True,roadmap_prefix_exact=True,cumulative_written_records=4099),prior_review=pin(D/'refresh-addendum-v1.json'),implementation=pin(Path(__file__)),effort=dict(additional_substantive_minutes_estimate=2,protected_paper_execution_minutes=0),limitations=['No old mathematical reconstruction or full old-atlas replay.','Static/content validation of staged publication; actual public execution and canonical closure remain separate.','No alias activation, publication installation or ledger writes performed by reviewer.'])
(D/'publication-stage-review-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(pin(D/'publication-stage-review-v1.json')))
