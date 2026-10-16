from pathlib import Path
import json,hashlib,datetime
D=Path(__file__).parent;seen={};bad=[];checked=0

def check(v,origin):
 global checked
 if isinstance(v,dict):
  if isinstance(v.get('path'),str)and isinstance(v.get('sha256'),str):
   p=Path(v['path'])
   if str(p)not in seen:
    seen[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()if p.exists()else None
   checked+=1
   if seen[str(p)]!=v['sha256']:bad.append(dict(origin=str(origin),path=str(p),expected=v['sha256'],actual=seen[str(p)]))
  for x in v.values():check(x,origin)
 elif isinstance(v,list):
  for x in v:check(x,origin)
for p in sorted(D.glob('*.json')):
 if p.name in ['pin-validation-v1.json','seal-v1.json']:continue
 check(json.load(open(p)),p)
val=dict(schema='Theory424GeometryPinValidation-v1',status='PASS'if not bad else'FAIL',checked_pin_occurrences=checked,unique_paths=len(seen),mismatches=bad,automatic_promotions=0)
(D/'pin-validation-v1.json').write_text(json.dumps(val,indent=2)+'\n');assert not bad,dict(mismatch_count=len(bad),first=bad[:2])
files=[]
for p in sorted(D.rglob('*')):
 if not p.is_file()or p.name=='seal-v1.json':continue
 b=p.read_bytes();files.append(dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
seal=dict(schema='Theory424GeometrySeal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),owned_directory=str(D),files=files,file_count=len(files),automatic_promotions=0,frozen_files_must_not_be_modified=True,append_only_root_authorized_addenda_allowed=True,root_adoption_required=True)
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n');print(json.dumps(val));print('SEALED',len(files))
