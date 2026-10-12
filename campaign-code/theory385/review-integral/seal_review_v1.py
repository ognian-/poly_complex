from pathlib import Path
from hashlib import sha256
import json,gzip,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=ROOT/'campaign-code/theory385/integral-history'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
seal=D/'review-seal-v1.json'
assert not seal.exists(),'Review seal already exists; later work must be an append-only supplement.'
primary=read(P/'primary-seal-v1.json')
for row in primary['files']:
 assert pin(ROOT/row['path'])==row, row['path']
r=read(D/'review-v1.json');cov=read(D/'coverage-family-qualifications-v1.json.gz');sources=read(D/'source-action-review-v1.json')
assert len(r['records'])==11 and len(cov['binding_qualifications'])==753 and len(sources['rows'])==22
assert len({(x['commitment_id'],x['facet_id'])for x in cov['binding_qualifications']})==753
assert all(x['retained_residual']and x['mandatory_qualification']for x in cov['binding_qualifications'])
files=[p for p in D.rglob('*')if p.is_file()and '__pycache__'not in p.parts]
out=dict(schema='Theory385IntegralIndependentReviewSeal-v1',status='sealed',sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline=primary['baseline'],primary=pin(P/'primary-seal-v1.json'),primary_immutable_files_rechecked=len(primary['files']),files=[pin(p)for p in sorted(files)],review=pin(D/'review-v1.json'),readable_review=pin(D/'reconstruction-v1.md'),coverage=pin(D/'coverage-family-qualifications-v1.json.gz'),source_actions=pin(D/'source-action-review-v1.json'),source_supplements=pin(D/'source-action-supplements-v1.json'),root_adjudicated=False,automatic_promotions=0,native_ports=0,whole_parents_closed=0,immutable_after_seal=True)
seal.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='SEALED',files=len(files),candidates=11,bindings=753,source_actions=22,verdict_counts=r['verdict_counts'],primary_unchanged=True)))
