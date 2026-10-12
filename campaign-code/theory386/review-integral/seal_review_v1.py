from pathlib import Path
from hashlib import sha256
import json,gzip
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
r=json.loads((D/'review-v1.json').read_text());assert len(r['records'])==17 and r['automatic_promotions']==0 and r['whole_parents_closed']==0
for n in ['independent-moore-v1.json','independent-operations-v1.json','independent-geometry-history-v1.json','service-review-v1.json','integrity-and-coverage-v1.json']:assert json.loads((D/n).read_text())['status']=='checked',n
cov=json.loads(gzip.decompress((D/'coverage-family-qualifications-v1.json.gz').read_bytes()));assert len(cov['binding_qualifications'])==753 and len(cov['facet_qualifications'])==260 and len(cov['parent_qualifications'])==30
assert len(json.loads((D/'source-action-review-v1.json').read_text())['rows'])==22
assert len(json.loads((D/'public-services-reviewed-v1.json').read_text())['services'])==5
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name not in ['review-seal-v1.json','seal-v1.json']]
seal=dict(schema='Theory386IntegralIndependentReviewSeal-v1',status='complete-bounded-advisory-review',primary_seal=r['primary_seal'],review=pin(D/'review-v1.json'),files=files,counts=dict(candidates=17,parents=30,facets=260,bindings=753,contexts=1899,source_actions=22,completed_inputs=19,public_services=5,new_service_executions=20),append_only_correction=pin(D/'chart-domain-correction-v1.md'),automatic_promotions=0,native_ports=0,root_adjudicated=False,primary_files_mutated=False,corpus_mutations=0)
(D/'review-seal-v1.json').write_text(json.dumps(seal,sort_keys=True,indent=2)+'\n');print('review seal',sha256((D/'review-seal-v1.json').read_bytes()).hexdigest(),len(files),'files')
