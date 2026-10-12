from common_v1 import *
import subprocess,sys,gzip,shutil
cmd=['/usr/bin/python3','apoly/checked_source_service_qualified.py','--config',str(D/'unadmitted-candidate-config-v1.json'),'execute','t393-conditional-dpp-chain-checker','--input','campaign-code/theory393/root/experiments/dpp-positive-input-v1.json']
p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=120);assert p.returncode==2 and 'Explicit root V2' in p.stderr
freeze('unadmitted-public-cli-v1.json',dict(schema='Theory393ActualUnadmittedPublicCLI-v1',status='PASS',command=cmd,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,automatic_promotions=0))
seen={};failures=[]
def walk(v):
 if isinstance(v,dict):
  if {'path','sha256','bytes'}<=set(v)and isinstance(v['path'],str):
   key=(v['path'],v['sha256'],v['bytes'])
   if key not in seen:
    try:
     path=Path(v['path']);path=path if path.is_absolute()else R/path;data=path.read_bytes();assert len(data)==v['bytes']and sha256(data).hexdigest()==v['sha256'],('changed digest',v['path']);seen[key]=True
    except Exception as e:failures.append(dict(reference=v,error=str(e)))
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for f in sorted(D.rglob('*.json')):walk(json.loads(f.read_bytes()))
# Tampered hostile manifests deliberately contain changed metadata, not admissible pins.
allowed={'campaign-code/theory387/root/chain_metric_service_v2.py','campaign-code/theory361/run-python.sh'}
assert all(x['reference']['path']in allowed for x in failures),failures
freeze('pin-validation-v1.json',dict(schema='Theory393RuntimePinValidation-v1',status='PASS',valid_distinct_pins=len(seen),deliberate_hostile_pin_failures=failures,scope='Only explicitly named mutation fixture digests differ; their actual public loader rejection is separately pinned. All advisory/report references verify.',automatic_promotions=0))
for p in D.rglob('__pycache__'):
 if p.is_dir():shutil.rmtree(p)
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file() and p.name not in ['manifest-v1.json','seal-v1.json']]
manifest=freeze('manifest-v1.json',dict(schema='Theory393RuntimeReviewManifest-v1',status='SEALED-ADVISORY',review=pin(D/'review-v1.json'),feedback=pin(D/'question-proposal-probe-feedback-v1.json'),derivations=pin(D/'review-derivations-v1.md'),files=files,root_adjudicated=False,automatic_promotions=0))
freeze('seal-v1.json',dict(schema='Theory393RuntimeReviewSeal-v1',status='SEALED-ADVISORY',manifest=manifest,review=pin(D/'review-v1.json'),total_files=len(files),root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED',files=len(files),verified_pins=len(seen),deliberate_hostile_pins=len(failures))))
