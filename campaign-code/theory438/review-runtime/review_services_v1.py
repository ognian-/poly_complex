"""Independent actual CLI tests of four frozen advisory service wrappers."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor,as_completed
import json,gzip,subprocess
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
CAND=ROOT/'campaign-code/theory438/publication/candidate-services-v1.json';WRAPPER='campaign-code/theory438/publication/services/checked_services_v1.py';FIX=HERE/'service-hostiles-v1';FIX.mkdir(exist_ok=True)
def pin(path):
 path=Path(path);path=path if path.is_absolute() else ROOT/path;raw=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def checked(ref):assert pin(ref['path'])==ref,ref['path']
manifest=json.loads(CAND.read_text());candidate_pin=pin(CAND)
assert len(manifest['services'])==4 and manifest['root_adjudicated'] is False and type(manifest['automatic_promotions']) is int and manifest['automatic_promotions']==0
jobs=[];refs=[]
for service in manifest['services']:
 sid=service['id'];refs.extend([service['implementation'],*service['dependencies'],*service['evidence']])
 for label,ref,valid in [('positive',service['positive'],True),('changed',service['changed'],True),*[(f'additional-valid-{i}',ref,True) for i,ref in enumerate(service['additional_valid'])],*[(f'hostile-{i}',ref,False) for i,ref in enumerate(service['hostiles'])]]:
  checked(ref);jobs.append((sid,label,ref,valid))
 base=json.loads((ROOT/service['positive']['path']).read_text())
 extra=dict(base,independent_forbidden_authority='native');path=FIX/(sid+'-extra.json');path.write_text(json.dumps(extra)+'\n');jobs.append((sid,'independent-extra-key',pin(path),False))
 first=next(iter(base));raw=json.dumps(base).rstrip('}')+','+json.dumps(first)+':'+json.dumps(base[first])+'}';path=FIX/(sid+'-duplicate.json');path.write_text(raw);jobs.append((sid,'independent-duplicate-key',pin(path),False))
 raw=json.dumps(base).rstrip('}')+',"nonfinite":NaN}';path=FIX/(sid+'-nonfinite.json');path.write_text(raw);jobs.append((sid,'independent-nonfinite-json',pin(path),False))
for ref in refs:checked(ref)

def run(job):
 sid,label,ref,valid=job;argv=['python3','-B',WRAPPER,sid,ref['path']]
 process=subprocess.run(argv,cwd=ROOT,text=True,capture_output=True,timeout=265)
 try:value=json.loads(process.stdout)
 except Exception:raise AssertionError((sid,label,process.returncode,process.stdout,process.stderr))
 assert process.returncode==(0 if valid else 2),(sid,label,process.returncode,process.stdout,process.stderr)
 assert value['schema']=='Theory438CheckedServiceResponse-v1' and type(value['automatic_promotions']) is int and value['automatic_promotions']==0
 assert value['status']==('checked' if valid else 'guard-rejected'),(sid,label,value)
 if valid:assert value['native_composable'] is False and value['native_source_port'] is False and value['atlas_mutations']==0
 if sid=='t438-octic-full36-pham-checked-v1' and not valid and 'child_output' in value:assert value['child_output_channel']=='stderr' and value['child_output']['status']=='REJECTED'
 return dict(service=sid,case=label,status='PASS' if valid else 'EXPECTED-REJECTION',input=ref,argv=argv,returncode=process.returncode,output=value,stderr=process.stderr)
rows=[]
with ThreadPoolExecutor(max_workers=4) as pool:
 tasks={pool.submit(run,job):job for job in jobs}
 for future in as_completed(tasks):
  row=future.result();rows.append(row);print(row['service'],row['case'],row['status'],flush=True)
for ref in refs:checked(ref)
assert pin(CAND)==candidate_pin
path=HERE/'service-call-outputs-v1.json.gz';path.write_bytes(gzip.compress(json.dumps(sorted(rows,key=lambda r:(r['service'],r['case'])),sort_keys=True).encode(),mtime=0))
summary=dict(schema='Theory438IndependentServiceRuntimeReview-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,candidate_manifest=candidate_pin,wrapper=pin(WRAPPER),specifications=pin('campaign-code/theory438/publication/services/specifications-v1.json'),tests=len(rows),positive_changed_additional=sum(r['status']=='PASS' for r in rows),hostile_rejections=sum(r['status']=='EXPECTED-REJECTION' for r in rows),services=sorted({r['service'] for r in rows}),outputs=pin(path),unchanged_dependency_and_evidence_pins=len({r['path'] for r in refs}),native_ports=0,native_composable=False,qualification='Actual wrapper/subprocess interface and pinned-child responses reviewed. Candidate services remain advisory until separate root mathematical/runtime admission; no geometric theorem or native composition promoted.')
(HERE/'service-runtime-review-v1.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n');print(json.dumps(summary),flush=True)
