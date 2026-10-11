"""Literal public transport controls and clearly isolated timeout injection."""
from pathlib import Path
import argparse,contextlib,hashlib,importlib.util,io,json,subprocess,sys
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;OUT=HERE/'boundary-v2'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):
 assert not p.exists(),p;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def main():
 a=argparse.ArgumentParser();a.add_argument('--config',required=True);args=a.parse_args();OUT.mkdir(exist_ok=True)
 cfg=json.loads((ROOT/args.config).read_text());reg=json.loads((ROOT/cfg['checked_source_services']['manifest']['path']).read_text());q=json.loads((HERE/'case-freeze-v1.json').read_text());ids={f['id']for f in q['families']};rows={r['id']:r for r in reg['services']if r['id']in ids};base=[sys.executable,'apoly/checked_source_service.py','--config',args.config];receipts=[]
 def call(service,role,raw,expected):
  inp=OUT/(service+'--'+role+'-input.json');inp.write_bytes(raw);r=subprocess.run(base+['execute',service,'--input',str(inp.relative_to(ROOT))],cwd=ROOT,text=True,capture_output=True,timeout=40)
  sp=OUT/(service+'--'+role+'-stdout.txt');ep=OUT/(service+'--'+role+'-stderr.txt');sp.write_text(r.stdout);ep.write_text(r.stderr)
  if expected=='transport-rejected':
   assert r.returncode==2 and not r.stdout;v=json.loads(r.stderr);assert v['status']=='rejected'and v['automatic_promotions']==0
  elif expected=='guard-rejected':
   assert r.returncode==2;v=json.loads(r.stdout);assert v['status']=='guard-rejected'and not v['atlas_mutated']and v['automatic_promotions']==0
  elif expected=='last-key-wins-checked':
   assert r.returncode==0;v=json.loads(r.stdout);assert v['status']=='checked'and v['output']['cut']==1
  elif expected=='bounded-depth-control':
   assert not r.stdout and ((r.returncode==1 and 'RecursionError'in r.stderr) or (r.returncode==2 and json.loads(r.stderr)['status']=='rejected'))
  receipts.append(dict(service=service,role=role,expected=expected,exit_code=r.returncode,input=pin(inp),stdout=pin(sp),stderr=pin(ep),mathematical_obstruction_claimed=False))
 for sid,row in sorted(rows.items()):
  d=json.loads((ROOT/row['positive_example']['path']).read_text())
  call(sid,'wrong-schema',json.dumps(dict(d,schema='UnavailableWrongSchema-v1')).encode(),'transport-rejected')
  call(sid,'unknown-field',json.dumps(dict(d,unreviewed_field=True)).encode(),'guard-rejected')
  call(sid,'actual-byte-budget',json.dumps(d).encode()+b' '*(row['max_input_bytes']+1),'transport-rejected')
 sid='supersingular-elliptic-Nygaard';row=rows[sid];d=json.loads((ROOT/row['positive_example']['path']).read_text());d['cut']=1;raw=json.dumps(d)
 for role,text in [('duplicate-parameter','{"cut":0,'+raw[1:]),('duplicate-schema','{"schema":"invalid-first-value",'+raw[1:])]:call(sid,role,text.encode(),'last-key-wins-checked')
 call(sid,'malformed-json',b'{oops','transport-rejected')
 call(sid,'deep-root-array',b'['*1500+b'0'+b']'*1500,'transport-rejected')
 deep=dict(d);deep.pop('basis');raw=json.dumps(deep)[:-1]+',"basis":'+'['*1500+'0'+']'*1500+'}'
 call(sid,'deep-canonical-object',raw.encode(),'bounded-depth-control')
 # The authority is the real root config. Only subprocess.run is replaced, to
 # test catch/exit semantics without changing a checker or fabricating admission.
 spec=importlib.util.spec_from_file_location('checked_source_boundary',ROOT/'apoly/checked_source_service.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 stdout,stderr=io.StringIO(),io.StringIO();oldargv=sys.argv
 try:
  sys.argv=['checked_source_service.py','--config',args.config,'execute',sid,'--input',row['positive_example']['path']]
  with patch.object(module.subprocess,'run',side_effect=subprocess.TimeoutExpired('ISOLATED-INJECTED-BOUNDARY',row['timeout_seconds'])),contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):code=module.main()
 finally:sys.argv=oldargv
 timeout=json.loads(stderr.getvalue());assert code==3 and not stdout.getvalue()and timeout['status']=='budget-stop'and timeout['mathematical_obstruction_claimed']is False
 write(OUT/'timeout-injection-v1.json',dict(schema='Theory382IsolatedTimeoutBoundary-v1',status='PASS',injected=True,real_elapsed_timeout_test=False,real_root_admission_used=True,admitted_timeout_seconds=row['timeout_seconds'],exit_code=code,stderr=timeout,claim='The unchanged main catches child TimeoutExpired as a resource stop; no mathematical obstruction or actual delayed computation claimed.',automatic_promotions=0))
 write(OUT/'receipt-v1.json',dict(schema='Theory382PublicBoundaryReview-v1',status='PASS-WITH-DOCUMENTED-TRANSPORT-LIMITS',configuration=pin(args.config),dispatcher=pin('apoly/checked_source_service.py'),actual_public_invocations=len(receipts),cases=receipts,timeout_injection=pin(OUT/'timeout-injection-v1.json'),old_services_replayed=0,limits={'duplicate_keys':'Public transport applies Python JSON last-key-wins before canonical child input; direct duplicate-key rejection is not a public guarantee.','depth':'A 1500-deep root array is parsed then rejected for wrong schema in Python3.14; a schema-bearing deeply nested object is tested separately. No universal structured depth guard or mathematical acceptance is claimed.','byte_budget':'Actual original input bytes, including whitespace, are bounded before decoding.','timeout':'Isolated injected boundary only; no 300-second delayed checker run.'},automatic_promotions=0))
 print(json.dumps(dict(status='PASS-WITH-LIMITS',actual_public_invocations=len(receipts))))
if __name__=='__main__':main()
