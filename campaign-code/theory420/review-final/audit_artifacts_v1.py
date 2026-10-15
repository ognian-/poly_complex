#!/usr/bin/env python3
"""Independent read-only artifact scan. Outputs only in this review directory."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict, Counter
import json, gzip, subprocess, datetime, argparse, time
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
CAM=ROOT/'campaign-code/theory420'
p=argparse.ArgumentParser(); p.add_argument('--phase',default='prepublication');a=p.parse_args()
started=time.monotonic(); errors=[]; refs=defaultdict(set); pinclaims=defaultdict(dict); counts=Counter(); inputs=[]
def read_json(f):
 raw=f.read_bytes(); return json.loads(gzip.decompress(raw) if f.name.endswith('.gz') else raw)
def pin(f):
 f=Path(f); raw=f.read_bytes();return dict(path=str(f.relative_to(ROOT))if f.is_relative_to(ROOT)else str(f),bytes=len(raw),sha256=sha256(raw).hexdigest())
def walk(x,origin,at=''):
 if isinstance(x,list):
  for i,y in enumerate(x):walk(y,origin,at+'/'+str(i))
 elif isinstance(x,dict):
  if {'path','sha256','bytes'}<=x.keys() and isinstance(x['path'],str) and isinstance(x['sha256'],str) and isinstance(x['bytes'],int):
   key=(x['bytes'],x['sha256']);pinclaims[x['path']].setdefault(key,origin+'#'+at);counts['pin_occurrences']+=1
  if isinstance(x.get('manifest'),dict) and isinstance(x.get('json_pointer'),str):
   mf=x['manifest']; q=x['json_pointer']
   if isinstance(mf.get('path'),str): refs[mf['path']].add(q);counts['json_pointer_occurrences']+=1
  for k,y in x.items():walk(y,origin,at+'/'+str(k).replace('~','~0').replace('/','~1'))
files=sorted(f for f in CAM.rglob('*') if f.is_file() and HERE not in f.parents and (f.name.endswith('.json')or f.name.endswith('.json.gz')))
for f in files:
 rel=str(f.relative_to(ROOT));inputs.append(pin(f))
 try:walk(read_json(f),rel)
 except Exception as e:errors.append(dict(kind='json_parse',path=rel,error=str(e)))
actuals={}
for path,claims in sorted(pinclaims.items()):
 f=ROOT/path
 try:
  raw=f.read_bytes();act=(len(raw),sha256(raw).hexdigest());actuals[path]=act
  for expected,origin in claims.items():
   if act!=expected:errors.append(dict(kind='pin',path=path,origin=origin,expected_bytes=expected[0],expected_sha256=expected[1],actual_bytes=act[0],actual_sha256=act[1]))
 except Exception as e:errors.append(dict(kind='pin_read',path=path,error=str(e)))
for path,pointers in sorted(refs.items()):
 try:doc=read_json(ROOT/path)
 except Exception as e:errors.append(dict(kind='pointer_parse',path=path,error=str(e)));continue
 for q in pointers:
  try:
   z=doc
   if q:
    assert q.startswith('/'), 'not RFC6901 pointer'
    for t in q.split('/')[1:]:
     t=t.replace('~1','/').replace('~0','~');z=z[int(t)] if isinstance(z,list) else z[t]
   counts['unique_json_pointers']+=1
  except Exception as e:errors.append(dict(kind='json_pointer',path=path,pointer=q,error=str(e)))
large=[]
for f in CAM.rglob('*'):
 if f.is_file() and f.stat().st_size>=100000000:large.append(dict(path=str(f.relative_to(ROOT)),bytes=f.stat().st_size))
changed=subprocess.check_output(['git','ls-files','--modified','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
changed_large=[dict(path=x,bytes=(ROOT/x).stat().st_size)for x in changed if x and (ROOT/x).is_file() and (ROOT/x).stat().st_size>=100000000]
checks=[]
for version in [1,2,3]:
 mf=CAM/f'publication-engineering/publication-helper-stage-map-v{version}.json';data=read_json(mf)
 mismatches=[]
 for row in data['files']:
  if pin(ROOT/row['staged']['path']) != row['staged']: mismatches.append(row['destination'])
  if version==3 and pin(ROOT/row['destination'])['sha256']!=row['staged']['sha256']: mismatches.append(row['destination']+' installed')
 checks.append(dict(check='stage-map-v'+str(version),map=pin(mf),files=len(data['files']),mismatches=mismatches))
 if mismatches:errors.append(dict(kind='staged_helper',version=version,mismatches=mismatches))
report=dict(schema='Theory420IndependentFinalArtifactScan-v1',phase=a.phase,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS'if not errors and not large and not changed_large else 'NEEDS-CLASSIFICATION',scope='All Theory420 JSON and gzipped JSON artifacts existing at scan start; immutable file hashes and RFC6901 pointer resolution, no mathematical replay; historical live-path pins require explicit classification.',input_files=inputs,counts=dict(counts),unique_pin_paths=len(pinclaims),unique_pointer_files=len(refs),errors=errors,helper_checks=checks,theory420_files_over_decimal100MB=large,changed_files_over_decimal100MB=changed_large,source_implementation_credit=0,automatic_promotions=0,elapsed_seconds=round(time.monotonic()-started,3))
out=HERE/(a.phase+'-artifact-scan-v1.json');out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in report.items()if k not in ['input_files','helper_checks','errors']},indent=2));print('errors',len(errors));print(json.dumps(errors[:25],indent=2));print('output',out)
