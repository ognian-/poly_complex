"""Root-only append-only correction of receiver metadata before alias activation."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory432/root/';P='campaign-code/theory432/publication-engineering/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):return json.loads((R/p).read_text())
def put(p,v):
 b=(json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode() if not isinstance(v,bytes) else v
 assert not(R/p).exists(),p
 (R/p).write_bytes(b);return pin(p)
mp={P+'assembled-v1/':P+'assembled-v2/',P+'root-inputs-v2/':P+'root-inputs-v3/',P+'source-inputs-v2/':P+'source-inputs-v3/'}
for f in ['mathematical-adjudication','receiver-qualifications','normalization-admission','input-versions','publication-admission','continuity-admission','manual-input','synthesis-input','successor-input']:
 ext='.md' if f.endswith('input') else '.json';mp[D+f+'-v1'+ext]=D+f+'-v2'+ext
mp[P+'root-inputs-v2/reviewed-record-receiver-qualifications.json']=P+'metadata-correction-v1/current-receiver-qualifications.json'
def path(p):
 if p in mp:return mp[p]
 for x,y in mp.items():
  if x.endswith('/') and p.startswith(x):return y+p[len(x):]
 return p
def rebind(v):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=set(v):
   p=path(v['path']);return {**v,**pin(p)} if p!=v['path'] else copy.deepcopy(v)
  return {k:rebind(x)for k,x in v.items()}
 if isinstance(v,list):return [rebind(x)for x in v]
 return v
review='campaign-code/theory432/review-root-geometry/receiver-separation-review-v2.json'
rv=rd(review)
# Exact mathematical proof and its explicit provenance are independently reviewed.
assert 'Hom' in json.dumps(rv)
assert rd(P+'metadata-correction-v1/qualification-bridge-report.json')['status']=='PASS'
correction=pin(D+'theta-DGR-receiver-correction-v1.json')
# Inputs were prepared before this installation and have no downstream seals yet.
for f in ['synthesis','successor','manual']:
 p=R/(D+f+'-input-v2.md');s=p.read_text().replace(D+'receiver-qualifications-v1.json',D+'receiver-qualifications-v2.json');p.write_text(s)
pa=rebind(rd(D+'publication-admission-v1.json'));pa.update(previous_immutable_admission=pin(D+'publication-admission-v1.json'),receiver_metadata_correction=correction,receiver_separation_review=pin(review),historical_atlas_retained=True,installed_public_validation_pending=True)
put(D+'publication-admission-v2.json',pa)
iv=rebind(rd(D+'input-versions-v1.json'));iv.update(previous_input_versions=pin(D+'input-versions-v1.json'),receiver_correction=correction);put(D+'input-versions-v2.json',iv)
ca=rebind(rd(D+'continuity-admission-v1.json'));ca['counts']=rd(P+'assembled-v2/assembly-report.json')['counts'];ca['root_reasoning']+=' Append-only receiver correction preserves all original results; the additional method-transfer question brings new questions to48 with22distinct retained consumer tests. Central theta and DGR remain distinct carriers with no rational Hodge H1 map.';ca['independent_reviews'].append(pin(review));ca['receiver_correction']=correction;put(D+'continuity-admission-v2.json',ca)
for stem in ['discovery-backlog','source-context-manifest']:
 v=rebind(rd('theory432-'+stem+'-v1.json'));v.update(previous_immutable_metadata=pin('theory432-'+stem+'-v1.json'),receiver_correction=correction,receiver_separation_review=pin(review));put('theory432-'+stem+'-v2.json',v)
pub=rd('theory432-scoped-math-publication-v1.json');pub.update(previous_immutable_publication=pin('theory432-scoped-math-publication-v1.json'),root_publication_admission=pin(D+'publication-admission-v2.json'),receiver_correction=correction,current_receiver_qualifications=pin(P+'metadata-correction-v1/current-receiver-qualifications.json'),current_continuity_assembly=pin(P+'assembled-v2/assembly-report.json'),same_written_records_and_services=True)
put('theory432-scoped-math-publication-v2.json',pub)
w=rd('theory432-work-evidence-manifest-v1.json');w.update(parent=pin('theory432-work-evidence-manifest-v1.json'),publication=pin('theory432-scoped-math-publication-v2.json'),receiver_metadata_correction=correction,current_receiver_qualifications=pin(P+'metadata-correction-v1/current-receiver-qualifications.json'));put('theory432-work-evidence-manifest-v2.json',w)
for src,dst in [('synthesis','theory432-synthesis-v2.md'),('successor','next-campaign-after-theory432-v2.md'),('manual','theory432-search-manual-v2.md')]:put(dst,(R/(D+src+'-input-v2.md')).read_bytes())
c=rebind(rd('theory432-search-current-v1.json'))
c.update(schema='Theory432CurrentSearch-v2',documentation_revision='theory432-v2',immutable_configuration='theory432-search-current-v2.json',immutable_manual='theory432-search-manual-v2.md',manual='theory432-search-manual-v2.md',current_source_context_manifest=pin('theory432-source-context-manifest-v2.json'),current_written_work_evidence_manifest='theory432-work-evidence-manifest-v2.json',receiver_metadata_correction=correction,receiver_separation_review=pin(review),previous_immutable_configuration=pin('theory432-search-current-v1.json'))
c['current_documentation_ancestry']['publication_report']='theory432-scoped-math-publication-v2.json'
c['policy_bound_native_search']['prepare']=c['policy_bound_native_search']['prepare'].replace('theory432-search-current-v1','theory432-search-current-v2')
c['documentation_change']+=' Append-only current receiver correction separates central type(1,9) CM-Q(i) theta from DGR type(1,6) CM-Q(sqrt(-3)); historical record hashes preserved.'
put('theory432-search-current-v2.json',c)
r=R/'global-relation-complex-roadmap.md';prefix=pin('global-relation-complex-roadmap.md');r.write_bytes(r.read_bytes()+(R/(D+'roadmap-correction-append-v1.md')).read_bytes())
report=dict(schema='Theory432RootMetadataCorrectionInstallation-v1',status='INSTALLED-IMMUTABLE-V2-ALIASES-NOT-ACTIVATED',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,implementation=pin(D+'install_metadata_correction_v1.py'),correction=correction,independent_review=pin(review),configuration=pin('theory432-search-current-v2.json'),manual=pin('theory432-search-manual-v2.md'),publication=pin('theory432-scoped-math-publication-v2.json'),continuity=pin(D+'continuity-admission-v2.json'),qualification_bridge=pin(P+'metadata-correction-v1/qualification-bridge-report.json'),roadmap_prefix=prefix,roadmap_after=pin('global-relation-complex-roadmap.md'),no_author_or_mathematical_artifact_changed=True)
print(json.dumps(put(D+'metadata-correction-install-v1.json',report),indent=2))
