"""Create deterministic review archives from the exact author-frozen directories."""
from pathlib import Path
from hashlib import sha256
import json, zipfile
R=Path(__file__).resolve().parents[3];C=R/'campaign-code/theory442';O=C/'packages';O.mkdir(exist_ok=True)
rows=[]
for name,parts in [('k3-review-v1.zip',['k3']),('octic-review-with-moving-v1.zip',['octic','moving'])]:
 files=sorted(p for part in parts for p in (C/part).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
 with zipfile.ZipFile(O/name,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in files:
   info=zipfile.ZipInfo(str(p.relative_to(C)),date_time=(2026,10,22,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,p.read_bytes())
 raw=(O/name).read_bytes();assert len(raw)<100_000_000
 with zipfile.ZipFile(O/name) as z:
  assert z.testzip() is None
  assert len(z.namelist())==len(files)
  for p in files: assert z.read(str(p.relative_to(C)))==p.read_bytes()
 rows.append(dict(path=str((O/name).relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest(),files=len(files),author_manifests=[dict(path=part+'/manifest-v1.json',sha256=sha256((C/part/'manifest-v1.json').read_bytes()).hexdigest()) for part in parts]))
(O/'manifest-v1.json').write_text(json.dumps(dict(schema='Theory442ReviewArchives-v1',archives=rows,archive_bytes_verified=True,external_submission=False,automatic_promotions=0),indent=2)+'\n')
print(json.dumps(rows,indent=2))
