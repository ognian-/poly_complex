from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
old=rd('campaign-code/theory413/review-continuity/source-followups-v1.json')['additional_source_followups'];ob={r['id']:r for r in old};new=rd('campaign-code/theory414/geometry/new-source-followups-v1.json')['rows'];nb={r['source_id']:r for r in new}
w='campaign-code/theory408/integral-history/source-read-windows-v1.json.gz';wr=next(r for r in rd(w)['windows']if r['source_id']=='2609.27916-polarized-lattice')
assert wr['source']==nb['t413-joint-CM15-torus']['pin'];assert ob['dembele-honda-tate-2023-dieudonne-kernel']['source_window']==nb['dembele-2023-Dieudonne']['pin']
rows=[dict(raw_id='t413-joint-CM15-torus',canonical_id='2609.27916-polarized-lattice',same_content=wr['source'],inherited_window_manifest=pin(w),literal_content_equality=True),dict(raw_id='dembele-2023-Dieudonne',canonical_id='dembele-honda-tate-2023-dieudonne-kernel',same_content=nb['dembele-2023-Dieudonne']['pin'],inherited_source_manifest=pin('campaign-code/theory413/review-continuity/source-followups-v1.json'),literal_content_equality=True)]
for r in rows:assert pin(r['same_content']['path'])==r['same_content']
terms=['2609.17233','2609.35724','2609.23722','2609.33491'];checks=[]
for p in ['campaign-code/theory413/review-continuity/source-followups-v1.json','campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json','campaign-code/theory389/root/source-association-classification-v2.json']:
 text=json.dumps(rd(p));assert not any(t in text for t in terms);checks.append(pin(p))
out=dict(schema='Theory414SourceIdentityContentAudit-v1',status='PASS',alias_rows=rows,new_identity_terms=terms,new_identity_scope='No matching accepted identity in inherited94 supplemental plus46 literal source actions and their original literal/classification manifests; corpus census membership is a different fact.',new_identity_search_manifests=checks,new_source_identity_count=4,current_geometry_applications=pin('campaign-code/theory414/geometry/new-source-followups-v1.json'),new_paper_execution_credit=0,automatic_promotions=0)
b=(json.dumps(out,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode();p=O/'source-alias-identity-evidence-v1.json';assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print('PASS: two content-identical aliases; four new accepted source identities.')
