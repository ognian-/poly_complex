#!/usr/bin/env python3
"""Independent public-wrapper integration checks; child math separately reviewed."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,sys,gzip,importlib.util
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory439/publication'))
import publish_admitted_v1 as pub
from bind_services_v2 import bind
candidate=ROOT/'campaign-code/theory439/publication/candidate-services-v2.json';data=json.loads(candidate.read_text());refs={}
for row in data['services']:
 for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:
  assert pub.pin(ref['path'])==ref;refs[ref['path']]=ref
spec=json.loads((ROOT/'campaign-code/theory439/publication/services/specifications-v2.json').read_text())
assert all(not set(r['required_input_keys'])&set(r['optional_input_keys'])for r in spec['services'].values())
old=json.loads((ROOT/'campaign-code/theory439/publication/services/specifications-v1.json').read_text())
changed=[]
for ident,row in spec['services'].items():
 for k,v in row.items():
  if v!=old['services'][ident][k]:changed.append([ident,k])
assert changed==[['t439-octic-orbit-descent-checked-v1','required_input_keys']]
try:bind('campaign-code/theory439/root/service-bindings-v1.json')
except ValueError as e:assert str(e)=='Required and optional fields must be disjoint'
else:raise AssertionError('Old overlapping binding accepted')
cases=[]
for row in data['services']:
 for kind in ['positive','changed']:
  cases.append((row['id'],kind,row[kind]['path'],True))
 cases.append((row['id'],'semantic-hostile',row['hostiles'][0]['path'],False))
 for j,ref in enumerate(row['additional_valid']):cases.append((row['id'],f'additional-valid-{j}',ref['path'],True))
 for kind,raw in [('duplicate','{"schema":"x","schema":"y"}'),('nonfinite','{"value":NaN}'),('authority',json.dumps(dict(json.loads((ROOT/row['positive']['path']).read_text()),automatic_promotions=0)))]:
  path=HERE/f"wrapper-{row['id']}-{kind}-request-v2.json";path.write_text(raw);cases.append((row['id'],kind,str(path.relative_to(ROOT)),False))
wrapper='campaign-code/theory439/publication/services/checked_services_v2.py'
def run(case):
 ident,name,path,expected=case
 p=subprocess.run([sys.executable,wrapper,ident,path],cwd=ROOT,capture_output=True,text=True,timeout=265)
 value=json.loads(p.stdout);assert p.returncode==(0 if expected else 2),(ident,name,p.stderr,p.stdout)
 assert value['status']==('checked'if expected else'guard-rejected')
 assert type(value['automatic_promotions'])is int and value['automatic_promotions']==0
 out=HERE/f'wrapper-{ident}-{name}-output-v2.json.gz';out.write_bytes(gzip.compress(p.stdout.encode(),mtime=0))
 return dict(service=ident,case=name,expected_accept=expected,exit_code=p.returncode,status=value['status'],evidence=pub.pin(str(out.relative_to(ROOT))))
with ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(run,cases))
for ref in refs.values():assert pub.pin(ref['path'])==ref
old_wrapper='campaign-code/theory439/publication/services/checked_services_v1.py';octic=next(r for r in data['services']if'octic'in r['id'])
p=subprocess.run([sys.executable,old_wrapper,octic['id'],octic['positive']['path']],cwd=ROOT,capture_output=True,text=True);v=json.loads(p.stdout);assert p.returncode==2 and v['reason']=='Exact admitted request fields required'
result=dict(schema='Theory439IndependentWrapperReview-v2',status='PASS-ADVISORY',candidate_services=pub.pin(str(candidate.relative_to(ROOT))),wrapper=pub.pin(wrapper),specifications=pub.pin('campaign-code/theory439/publication/services/specifications-v2.json'),binder=pub.pin('campaign-code/theory439/publication/bind_services_v2.py'),correction=pub.pin('campaign-code/theory439/root/service-binding-correction-v1.json'),literal_protocol_change=changed,old_overlap_binding_refused=True,old_failed_wrapper_preserved_and_refuses=True,pins_verified_before_after=len(refs),tests=results,accepted=sum(c[3]for c in cases),rejected=sum(not c[3]for c in cases),independence='Publisher/wrapper/configuration review independent of their author. Moving child was authored by this reviewer; its receiver mathematics is independently reviewed elsewhere. These are routing/contract checks, not a second independent mathematical reconstruction.',configured_public_execution_pending=True,automatic_promotions=0)
(HERE/'service-runtime-review-v2.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=result['status'],accepted=result['accepted'],rejected=result['rejected'],pins=len(refs)),indent=2))
