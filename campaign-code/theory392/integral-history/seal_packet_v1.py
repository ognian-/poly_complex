from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
pins=[]
for p in sorted(D.rglob('*')):
 if not p.is_file()or '__pycache__'in p.parts or p.name=='seal-v1.json':continue
 b=p.read_bytes();pins.append(dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest()))
out=dict(schema='Theory392IntegralSeal-v1',packet='campaign-code/theory392/integral-history/advisory-packet-v1.json',validation='campaign-code/theory392/integral-history/validation-v1.json',files=pins,files_count=len(pins),superseded_artifacts_must_not_be_admitted='See supersession-v1.json; old versions retained as correction provenance only.',fresh_independent_review='In progress under t392_review_analytic_integral; any further correction will be append-only.',advisory=True,root_admission_required=True,automatic_promotions=0)
(D/'seal-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(len(pins),'files sealed',sha256((D/'seal-v1.json').read_bytes()).hexdigest())
