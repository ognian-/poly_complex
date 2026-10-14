"""Freeze the actual postactivation advisory after its interface check passes."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[4]
D=Path(__file__).resolve().parent
def pin(path):
    path=Path(path);raw=path.read_bytes()
    return dict(path=str(path.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())
review=json.loads((D/'review-advisory-v1.json').read_bytes())
check=json.loads((D/'interface-check-v1.json').read_bytes())
assert review['status']==check['status']=='PASS'
assert review['current_selected_role']['path']=='campaign-code/theory404/root/selected-records-input-v2.json'
assert review['literal_fenced_commands']==18 and len(review['checked_invocations'])==16
assert review['checked_services_discovered']==220
assert len(review['default_before_after'])==6 and len(review['source_before_after'])==3
assert (R/'search-current.json').read_bytes()==(R/'theory404-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory404-search-manual-v1.md').read_bytes()
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and '__pycache__'not in p.parts]
assert all(row['bytes']<100000000 for row in files)
out=dict(schema='Theory404ActualPublicReviewSeal-v1',status='SEALED-PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,review=pin(D/'review-advisory-v1.json'),interface_check=pin(D/'interface-check-v1.json'),files=files,all_individual_files_under_100MB=True,phase1_files_modified=False,actual_publication_checked=True)
target=D/'seal-v1.json';raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
assert not target.exists()or target.read_bytes()==raw
target.write_bytes(raw)
print('SEALED',len(files),'postpublication files')
