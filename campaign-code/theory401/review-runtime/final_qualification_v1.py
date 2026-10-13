from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 p=R/p if isinstance(p,str)else p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=D/n;raw=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw);return pin(p)
# Missing-file failure is operational, never a certified mathematical obstruction.
cmd=[sys.executable,'-B',str(D/'typed_service_cli_v3.py'),'--service','cech','--input',str(D/'intentionally-absent-input.json')]
p=subprocess.run(cmd,cwd=R,capture_output=True,text=True);assert p.returncode==1 and not p.stdout and 'FileNotFoundError'in p.stderr
save('failure-distinction-v1.json',dict(schema='Theory401RuntimeFailureDistinction-v1',command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr,status='expected-operational-failure',mathematical_guard_rejection=False,automatic_promotions=0))
save('qualification-v1.json',dict(schema='Theory401RuntimeQualification-v1',review=pin(D/'review-v1.json'),failed_attempt=pin(D/'runtime-run-v1.txt'),failed_attempt_inputs=pin(D/'input-pins-v1.json'),successful_run=pin(D/'runtime-run-v2.txt'),successful_inputs=pin(D/'input-pins-v2.json'),changes=['v1 exit/schema adapter retained as unexecuted draft.','v2 actual Sage invocation failed because sys.executable is not a host path; no mathematical result accepted from that run.','v3 executes frozen calculator definitions through runpy in the current interpreter; exact math and input guards unchanged; core parent timeout remains 120 seconds.','First completed review is review-v1.json, consuming exact root contracts v3.'],failure_distinction=pin(D/'failure-distinction-v1.json'),environment_entrypoints=[pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')],automatic_promotions=0,public_admission_performed=False,registry_mutated=False))
print('Runtime qualification sealed')
