#!/usr/bin/env python3
"""Exercise the installed documented dispatcher, preserving every public load check."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
CFG='theory435-search-current-v1.json';DISPATCH='apoly/checked_source_service_context_429.py'
def pin(path):
 raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def run(label,args,expected):
 cmd=[sys.executable,'-B',DISPATCH,'--config',CFG,*args]
 p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=300)
 assert p.returncode==expected,(label,p.returncode,p.stderr.decode()[-3000:])
 out=json.loads(p.stdout);dest=HERE/('public-service-'+label+'-v1.json');dest.write_bytes(p.stdout)
 if expected==0 and args[0]=='execute':assert out['status']=='checked' and out['output']['status']=='checked'
 if expected==2:assert out['status']=='guard-rejected'
 if args[0]=='execute':
  assert out['automatic_promotions']==0 and out['atlas_mutated'] is False and out['native_source_port'] is False
  assert out['admitted_service_context']['guards'] and out['admitted_service_context']['automatic_promotions']==0
 return dict(label=label,argv=cmd,returncode=p.returncode,status=out.get('status','discovery'),evidence=pin(str(dest.relative_to(ROOT))))
start=time.monotonic();checks=[run('discovery',['list','--query','Theory435'],0)]
listing=json.loads((HERE/'public-service-discovery-v1.json').read_text());assert len(listing['matches'])==2
for short,identifier,cases in [
 ('k3','t435-k3-family-identities-checked-v1',[
  ('positive','campaign-code/theory435/k3/requests/a2.json',0),
  ('changed','campaign-code/theory435/review-runtime/k3-five-halves-request.json',0),
  ('hostile','campaign-code/theory435/k3/requests/hostile_transcendental.json',2)]),
 ('octic','t435-octic-CI-residue-checked-v1',[
  ('positive','campaign-code/theory435/octic/ci-original-request-v1.json',0),
  ('changed','campaign-code/theory435/review-runtime/octic-pair-permuted-request.json',0),
  ('hostile','campaign-code/theory435/publication/services/octic-call-request.json',2)])]:
 for label,path,expected in cases:checks.append(run(short+'-'+label,['execute',identifier,'--input',path],expected))
result=dict(schema='Theory435IndependentPublicServiceReview-v1',status='PASS',configuration=pin(CFG),dispatcher=pin(DISPATCH),checks=checks,total_service_count=429,new_discovery_count=2,native_ports_added=0,automatic_promotions=0,elapsed_seconds=round(time.monotonic()-start,3))
(HERE/'public-services-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status='PASS',calls=len(checks),elapsed_seconds=result['elapsed_seconds'])))
