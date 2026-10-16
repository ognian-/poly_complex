"""Explicit root publication decision for the independently reviewed frozen inputs."""
from pathlib import Path
from hashlib import sha256
import argparse,json
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory426/root'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
def put(n,x):
 p=D/n;b=json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()+b'\n'
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
 return pin(p)
ap=argparse.ArgumentParser();ap.add_argument('--review',required=True);args=ap.parse_args();review=pin(args.review);rv=read(review['path']);assert str(rv.get('status','')).startswith('PASS'),rv.get('status')
a=read('campaign-code/theory426/publication-engineering/publication-admission-template-v4.json')
fields=dict(selected_records='root/selected-records-input-v2.json',receiver_qualifications='root/reviewed-record-receiver-qualifications-v4.json',service_receiver_qualifications='root/checked-service-receiver-qualifications-v3.json',new_service_contracts='runtime/candidate-service-contract-proposals-v1.json',mathematical_adjudication='root/mathematical-adjudication-v1.json',continuity_assembly='publication-engineering/assembled-v6/assembly-report.json',effort='root/effort-publication-v2.json',trajectory='trajectory/manifest-v1.json',halo='root/conditioned-halo-v1.json',source_context='root/source-context-v1.json',manual_input='runtime/postseal-frontend-v2/manual-input-v1.md',receiver_field_policy='root/search-receiver-field-policy-v2.json',roadmap_append='root/roadmap-append-input-v2.md',synthesis='root/synthesis-input-v1.md',successor_narrative='root/successor-narrative-input-v1.md')
for k,p in fields.items():a[k]=pin('campaign-code/theory426/'+p)
a.update(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,combined_search_frontend=pin('apoly/current_atlas_search_qualified_426.py'),runtime_review=review,independent_reviews=[pin('campaign-code/theory426/review-math-a/review-v1.json'),pin('campaign-code/theory426/review-math-b/review-v1.json'),review],coordinates=read('campaign-code/theory426/root/coordinate-input-v1.json'),root_decision='Admit31 scoped results and one bounded pending question; eleven separate strict services; preserve all historical evidence, explicit guard substitutions and full continuity. Root has read the derivations, independent reviews, exact corrections and public manual. Stage/install immutable files now; actual public checks precede alias activation and canonical closure. No native or whole-parent closure is admitted.')
print(json.dumps(put('publication-admission-v1.json',a)))
