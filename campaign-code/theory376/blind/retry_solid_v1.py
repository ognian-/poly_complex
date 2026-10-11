#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess,time
from datetime import datetime,timezone
R=pathlib.Path(__file__).resolve().parents[3];O=pathlib.Path(__file__).resolve().parent;D=O/'condensed-perfectoid--SolidBaseChange-retry'
D.mkdir()
def utc():return datetime.now(timezone.utc).isoformat()
def pin(p):
 p=str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,sort_keys=True,indent=2);f.write('\n')
q=json.loads((O/'question-manifest-v1.json').read_text());probe=next(p for p in q['probes'] if p['id']=='condensed-perfectoid--SolidBaseChange')
before=[pin(p['path']) for p in q['source_pins']];assert before==q['source_pins']
save(D/'retry-plan-v1.json',{'schema':'Theory376BlindConcreteFailureRetry-v1','frozen_utc':utc(),'original_question_unchanged':probe,'original_rejection':pin(str((O/probe['id']/'receipt-v1.json').relative_to(R))),'reason':'Concrete current-owner metadata route rejection requires one fresh owner; original rejected evidence retained unchanged.','root_reported_possible_cause':'Root reports new untracked top-level theory376-baseline.json and theory376-goal-v1.json created while probes ran; may explain changed route metadata, not a proven diagnosis. Root freezes top-level/authoritative metadata and Git until retry completion.','source_pins':before,'timeout_seconds':180,'automatic_promotions':0})
start=utc();t=time.monotonic()
try:
 r=subprocess.run(probe['argv'],cwd=R,capture_output=True,timeout=180);rc=r.returncode;out=r.stdout;err=r.stderr
except subprocess.TimeoutExpired as e:rc=124;out=e.stdout or b'';err=e.stderr or b''
(D/'stdout.json').write_bytes(out);(D/'stderr.txt').write_bytes(err)
after=[pin(p['path']) for p in q['source_pins']]
save(D/'receipt-v1.json',{'id':probe['id']+'-retry','start_utc':start,'end_utc':utc(),'elapsed_seconds':time.monotonic()-t,'argv':probe['argv'],'returncode':rc,'stdout':pin(str((D/'stdout.json').relative_to(R))),'stderr':pin(str((D/'stderr.txt').relative_to(R))),'source_pins_unchanged':before==after,'retry_plan':pin(str((D/'retry-plan-v1.json').relative_to(R))),'automatic_promotions':0})
print(json.dumps({'returncode':rc,'source_pins_unchanged':before==after,'receipt':pin(str((D/'receipt-v1.json').relative_to(R)))}))
