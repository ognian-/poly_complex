"""Independent exact-byte publication stage audit; never installs outputs."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
P='campaign-code/theory427/publication-engineering/publication-stage-v1.json'
def raw(p):return (R/p).read_bytes()
def pin(p):
 b=raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def checked(p):
 assert pin(p['path'])=={k:p[k]for k in ['path','bytes','sha256']};return json.loads(raw(p['path']))
m=json.loads(raw(P));a=checked(m['root_admission']);assert a['root_adjudicated']is True and a['adjudicated_by']=='root' and a['automatic_promotions']==0
assert not m['aliases_activated'] and not m['closure_performed']
outs={r['destination']:r for r in m['outputs']};assert len(outs)==len(m['outputs'])
for dest,row in outs.items():
 assert pin(row['staged']['path'])==row['staged'];b=raw(row['staged']['path']);assert len(b)<100_000_000 and row['expected']==dict(path=dest,bytes=len(b),sha256=sha256(b).hexdigest())
 if row['mutable']:assert dest=='global-relation-complex-roadmap.md' and pin(dest)==row['expected_previous'] and b.startswith(raw(dest)+b'\n')
def obj(dest):return json.loads(raw(outs[dest]['staged']['path']))
cfg=obj('theory427-search-current-v1.json');old=json.loads(raw('theory426-search-current-v1.json'))
assert cfg['data']==old['data'] and cfg['runtime_revision']==old['runtime_revision'] and cfg['entrypoint']==old['entrypoint']
assert cfg['reviewed_frontier']['entrypoint']=='apoly/reviewed_frontier_qualified_427.py'
assert cfg['reviewed_frontier']['combined_entrypoint']=='apoly/current_atlas_search_qualified_427.py'
quals=checked(cfg['reviewed_frontier']['current_receiver_qualifications']);assert len(quals['qualifications'])==879
records=obj('atlas-deltas/theory427/reviewed-records-v1.json');selected=checked(a['selected_records']);assert records['records']==selected['records'] and len(records['records'])==33
oldregistry=checked(old['checked_source_services']['manifest']);registry=obj('atlas-deltas/theory427/checked-source-services-v1.json')
assert registry['services'][:325]==oldregistry['services'] and len(registry['services'])==340 and registry['new_services']==15
newproposal=checked(a['new_service_contracts']);assert registry['services'][325:]==newproposal['services']
q=checked(registry['receiver_qualifications']);oldq=checked(oldregistry['receiver_qualifications']);assert q['qualifications'][:len(oldq['qualifications'])]==oldq['qualifications']
servicead=obj('campaign-code/theory427/root/checked-service-admission-v1.json');decisions={r['id']:r for r in servicead['decisions']}
for r in registry['services']:
 b=json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode();assert decisions[r['id']]['record_sha256']==sha256(b).hexdigest()
pub=obj('theory427-scoped-math-publication-v1.json');assert (pub['cumulative_reviewed_records'],pub['cumulative_scoped'],pub['cumulative_pending'],pub['new_checked_services'],pub['total_checked_services'])==(4064,3818,246,15,340)
assert pub['new_native_rules']==pub['new_native_interfaces']==0
library=obj('atlas-deltas/theory427/reviewed-frontier-manifest-v1.json');oldlibrary=checked(old['reviewed_frontier']['manifest']);assert library['libraries'][:-1]==oldlibrary['libraries']
grammar=obj('atlas-deltas/theory427/grammar-manifest.json');assert grammar['parent_manifest']=='atlas-deltas/theory426/grammar-manifest.json' and grammar['delta_length']==33
atlas=obj('atlas-deltas/theory427/atlas/manifest.json');assert atlas['parent_manifest']=='atlas-deltas/theory426/atlas/manifest.json' and atlas['collections']['nodes']['delta_length']==33
manual=raw(outs['theory427-search-manual-v1.md']['staged']['path']).decode()
for token in ['{total}','{scoped}','{pending}','{services}','{new_services}']:assert token not in manual
assert '4064 records' in manual and '3818 scoped' in manual and '246 pending' in manual and '340' in manual and 'existence_certified=false'in manual
for r in newproposal['services']:assert r['id']in manual and r['positive']['path']in manual and r['changed']['path']in manual
assert a['runtime_review']['path'].endswith('review-publication/software-review-v1.json')
out=dict(schema='Theory427IndependentStagedPublicationReview-v1',status='PASS',stage=pin(P),root_admission=m['root_admission'],output_count=len(outs),records=33,reviewed_total=4064,scoped_total=3818,pending_total=246,old_registry_rows_exact=325,new_services=15,current_services=340,current_qualifications=879,old_service_qualifications_exact=True,native_configuration_unchanged=True,library_prefix_unchanged=True,roadmap_append_only=True,documented_service_inputs_complete=True,automatic_promotions=0,depth='Staged bytes, selection/authority equality, counts, historical prefixes and config/manual entrypoints. Actual installed CLI validation remains separate.',inputs=[pin(P),m['root_admission'],a['selected_records'],a['new_service_contracts'],cfg['reviewed_frontier']['current_receiver_qualifications']])
(D/'staged-publication-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='inputs'}))
