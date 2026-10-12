"""Bounded independent publication audit: typed deltas, pins and handoff, no math replay."""
from pathlib import Path
import hashlib,json,re,runpy
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
D='campaign-code/theory385/'
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def exact(ref):
 assert pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},ref['path'];return read(ref['path'])
def write(name,x):
 p=OUT/name;assert not p.exists(),p;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
versions=read(D+'root/input-versions-v1.json');assert versions['root_adjudicated']and versions['automatic_promotions']==0
for ref in versions['inputs'].values():exact(ref)
selected=exact(versions['inputs']['selected_records'])['records'];prior=read(D+'root/selected-records-input-v1.json')['records']
reviewed=exact(versions['inputs']['reviewed_mathematics']);assert reviewed['root_adjudicated']
publication=read('theory385-scoped-math-publication-v1.json');contract=read(D+'root/publication-contract-v1.json');assert contract['root_adjudicated']
records=exact(publication['records'])['records'];assert records==selected and len(records)==contract['record_count']==37
assert len({r['id']for r in records})==len(records)
for r in records:
 assert r['record_kind']=='scoped-result'and r['root_adjudicated']
 assert not r['semantic_executable']and not r['full_parent_closed']and not r['receiver_scope_binding']and r['native_ports']==r['automatic_promotions']==0
 for ref in r['evidence']:assert pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')}
# Review the deliberate pre-publication source correction against literal reviewed action rows.
source=read(D+'review-geometry/source-review-v1.json')['actions']
expected={0:3,1:3,2:15,3:2,4:9,5:12,6:15,7:6,8:7,9:0,10:5,11:4};observed=[]
for index,r in enumerate(records):
 for item in r['source_action_results']:
  if item['lane']!='geometry':continue
  n=item['row']['ordinal'];assert item['row']==source[n]and expected[n]==index
  assert item['original_literal_source_action_preserved']and 'not evidence of a construction on a different receiver'in item['association_guard']
  assert item['association_kind']==('independently-scoped-source-action-adjunct'if n in {2,3,6,9}else'receiver-specific-source-application')
  observed.append(n)
assert sorted(observed)==list(range(12))
for x,y in zip(prior,records):assert {k:v for k,v in x.items()if k!='source_action_results'}=={k:v for k,v in y.items()if k!='source_action_results'}
for i,r in enumerate(read(D+'geometry/candidate-records-v2.json')['rows']):
 assert all(r[k]==records[i][k]for k in ['parents','watched_facets','receiver_targets','residual'])
old=read('atlas-deltas/theory384/checked-source-services-v1.json')['services'];registry=exact(publication['checked_service_registry'])['services']
assert registry[:len(old)]==old and len(old)==70 and len(registry)==88
assert publication['new_checked_services']==contract['new_checked_services']==len(registry)-len(old)==18
seen={}
for r in registry[len(old):]:
 assert r['capability']=='checked-instance'and r['native_source_port']is False and r['automatic_promotions']==0 and 0<r['timeout_seconds']<=300
 for ref in [r['implementation'],*r['dependencies'],*r['evidence']]:
  key=ref['path'];expected_ref={k:ref[k]for k in ('path','bytes','sha256')}
  if key not in seen:seen[key]=pin(key)
  assert seen[key]==expected_ref,key
new=registry[len(old):];assert len({x['id']for x in registry})==len(registry)
serviceids={r['id']for r in registry}
for r in records:
 for s in r['callable_services']:assert (s if isinstance(s,str)else s.get('id',s.get('service_id')))in serviceids
library=exact(publication['search_library']);oldlib=read('atlas-deltas/theory384/reviewed-frontier-manifest-v1.json')
assert library['libraries'][:-1]==oldlib['libraries']
allrows=[]
for l in library['libraries']:allrows.extend(exact(l['records'])['records'])
assert len(allrows)==publication['cumulative_reviewed_records']==755
assert sum(x['record_kind']=='scoped-result'for x in allrows)==publication['cumulative_scoped']==510
assert sum(x['record_kind']=='pending-question'for x in allrows)==publication['cumulative_pending']==245
cfg=read('theory385-search-current-v1.json');oldcfg=read('theory384-search-current-v1.json')
assert cfg['root_input_versions']==pin(D+'root/input-versions-v1.json')
for k in ['data','data_dependency','runtime_revision']:assert cfg[k]==oldcfg[k]
assert cfg['runtime_revision']['native_rules']==427 and cfg['runtime_revision']['native_interfaces']==439
assert cfg['checked_source_services']['services']==88 and cfg['checked_source_services']['native_ports']==0
assert publication['new_native_rules']==publication['new_native_interfaces']==publication['pending_new_questions']==publication['automatic_promotions']==0
# Check actual append records, preserving parent manifests and native boundaries.
atlas=exact(publication['atlas']);parent=read(atlas['parent_manifest']);assert atlas['parent_manifest_sha256']==pin(atlas['parent_manifest'])['sha256']
newids={r['id']for r in records};delta_counts={}
for col,ref in atlas['deltas'].items():
 b=(ROOT/ref['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==ref['file_sha256']
 xs=[json.loads(line)for line in b.splitlines()];meta=atlas['collections'][col]
 assert len(xs)==meta['delta_length']==ref['record_count']and meta['target_length']==meta['parent_length']+len(xs)
 assert meta['parent_length']==parent['collections'][col]['target_length']
 assert [x['ordinal']for x in xs]==list(range(meta['parent_length'],meta['target_length']))
 delta_counts[col]=len(xs)
 if col=='nodes':
  assert {x['payload']['id']for x in xs}==newids
  for x in xs:
   a=x['payload'];b=next(y for y in records if y['id']==a['id']);assert all(a[k]==v for k,v in b.items())and a['executor']is None
 if col in {'edges','proof_routes','residual_signatures'}:
  for x in xs:assert x['payload']['automatic_promotions']==0 and not x['payload']['semantic_executable']
assert delta_counts==publication['new_counts']
grammar=exact(publication['grammar']);gp=ROOT/grammar['delta_path'];raw=gp.read_bytes();assert hashlib.sha256(raw).hexdigest()==grammar['delta_sha256']
gs=[json.loads(l)['payload']for l in raw.splitlines()];assert len(gs)==grammar['delta_length']==37
assert {r['receiver_record_id']for r in gs}==newids
for r in gs:assert not r['semantic_executable']and r['native_binding']is None and r['automatic_promotions']==0
coordinates=exact(publication['coordinates']);assert coordinates['new_count']==contract['coordinate_count']
assert all(r['carrier']in newids and not r['semantic_executable']and r['automatic_promotions']==0 for r in coordinates['records'])
assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory385-search-current-v1.json').read_bytes()
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory385-search-manual-v1.md').read_bytes()
manual=(ROOT/'theory385-search-manual-v1.md').read_text();assert not any('{'+x+'}'in manual for x in ['total','scoped','pending','new_records','new_services','services'])
commands=runpy.run_path(str(OUT/'manual-validation/execute_v1.py'))['commands_from'](manual)
assert len(commands)==28
result=dict(schema='Theory385IndependentPublishedAudit-v1',status='PASS',inputs=[pin(p)for p in [D+'root/input-versions-v1.json',versions['inputs']['selected_records']['path'],versions['inputs']['reviewed_mathematics']['path'],D+'root/source-association-correction-v1.json','theory385-scoped-math-publication-v1.json','theory385-search-current-v1.json','theory385-search-manual-v1.md']],script=pin(str(Path(__file__).relative_to(ROOT))),selected_records=37,geometry_source_action_mapping_corrected=True,standalone_adjunct_guards_preserved=[2,3,6,9],geometry_parent_facet_receiver_residual_preserved=13,source_review_rows_preserved=12,new_services=18,inherited_services=70,total_services=88,unique_new_service_dependency_pins_checked=len(seen),reviewed_library=dict(total=755,scoped=510,pending=245),atlas_delta_counts=delta_counts,written_grammar_records=37,native_rules=427,native_interfaces=439,new_native_rules=0,new_native_interfaces=0,manual_literal_commands=28,manual_execution_receipt='campaign-code/theory385/review-publication/manual-validation/review-v1.json',manual_execution_separately_required=True,automatic_promotions=0)
write('published-audit-v1.json',result);print(json.dumps({'status':'PASS','records':37,'services':88,'manual_commands':28,'automatic_promotions':0}))
