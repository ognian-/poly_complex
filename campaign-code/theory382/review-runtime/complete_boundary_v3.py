"""Adjudicate retained real boundary outputs, without replaying accepted calls."""
from pathlib import Path
import contextlib,hashlib,importlib.util,io,json,sys,subprocess
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;OUT=HERE/'boundary-v2'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):
 assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
config='campaign-code/theory382/root/checked-service-test-config-v1.json';cfg=json.loads((ROOT/config).read_text());registry=json.loads((ROOT/cfg['checked_source_services']['manifest']['path']).read_text());rows={r['id']:r for r in registry['services']};receipts=[]
for inp in sorted(OUT.glob('*-input.json')):
 stem=inp.name[:-len('-input.json')];sid,role=stem.split('--');sp=OUT/(stem+'-stdout.txt');ep=OUT/(stem+'-stderr.txt');stdout,stderr=sp.read_text(),ep.read_text()
 if stdout:
  v=json.loads(stdout);assert v['automatic_promotions']==0 and not v['atlas_mutated']and not v['native_source_port'];code=v['child_returncode']
  if role.startswith('duplicate-'):assert code==0 and v['status']=='checked'and v['output']['cut']==1;status='last-key-wins-checked'
  else:assert code==2 and v['status']=='guard-rejected';status='guard-rejected'
 else:
  v=json.loads(stderr);assert v['status']=='rejected'and v['automatic_promotions']==0;code=2;status='transport-rejected'
 receipts.append(dict(service=sid,role=role,observed=status,exit_code=code,exit_code_source='retained child_returncode envelope, or the structured transport-rejected branch checked before the failed depth expectation',input=pin(inp),stdout=pin(sp),stderr=pin(ep),mathematical_obstruction_claimed=False))
assert len(receipts)==32
sid='supersingular-elliptic-Nygaard';row=rows[sid];spec=importlib.util.spec_from_file_location('checked_source_timeout_boundary',ROOT/'apoly/checked_source_service.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
stdout,stderr=io.StringIO(),io.StringIO();oldargv=sys.argv
try:
 sys.argv=['checked_source_service.py','--config',config,'execute',sid,'--input',row['positive_example']['path']]
 with patch.object(module.subprocess,'run',side_effect=subprocess.TimeoutExpired('ISOLATED-INJECTED-BOUNDARY',row['timeout_seconds'])),contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):code=module.main()
finally:sys.argv=oldargv
timeout=json.loads(stderr.getvalue());assert code==3 and not stdout.getvalue()and timeout['status']=='budget-stop'and timeout['mathematical_obstruction_claimed']is False
write(OUT/'timeout-injection-v1.json',dict(schema='Theory382IsolatedTimeoutBoundary-v1',status='PASS',injected=True,real_elapsed_timeout_test=False,real_root_admission_used=True,admitted_timeout_seconds=row['timeout_seconds'],exit_code=code,stderr=timeout,claim='Only TimeoutExpired catch/exit behavior is tested; no real delayed computation or mathematical obstruction claimed.',automatic_promotions=0))
write(HERE/'boundary-expectation-correction-v2.json',dict(schema='Theory382BoundaryExpectationCorrection-v2',status='REVIEW-HYPOTHESIS-CORRECTED',prior=pin(HERE/'boundary-expectation-correction-v1.json'),failed_script=pin(HERE/'check_boundary_v2.py'),actual_public_invocations_before_assertion=32,cause='Python3.14 also canonicalized the deeply nested schema-bearing object. The actual Nygaard child returned guard-rejected for a non-matrix basis. This is stronger structured handling than the reviewer anticipated; no mathematical acceptance.',completion_method='Retained real stdout/stderr and input pins adjudicated without replay. Only the isolated timeout catch remains injected.',automatic_promotions=0))
write(OUT/'receipt-v1.json',dict(schema='Theory382PublicBoundaryReview-v1',status='PASS-WITH-DOCUMENTED-TRANSPORT-LIMITS',configuration=pin(config),dispatcher=pin('apoly/checked_source_service.py'),actual_public_invocations=32,additional_prior_preserved_calls=31,cases=receipts,timeout_injection=pin(OUT/'timeout-injection-v1.json'),expectation_correction=pin(HERE/'boundary-expectation-correction-v2.json'),old_services_replayed=0,limits={'duplicate_keys':'Public JSON uses last-key-wins before canonical child input; direct duplicate rejection is not a public guarantee.','depth':'Python3.14 rejected the 1500-deep root array by schema and the schema-bearing nested basis by the child matrix guard. No universal depth bound or cross-runtime structured rejection is promised.','byte_budget':'Actual original bytes, including whitespace, are bounded before JSON decoding.','timeout':'Isolated injected catch/exit test; no actual elapsed delay.'},automatic_promotions=0))
print(json.dumps(dict(status='PASS-WITH-DOCUMENTED-LIMITS',retained_public_invocations=32,new_public_invocations=0,isolated_timeout_injections=1)))
