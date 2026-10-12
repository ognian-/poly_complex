"""Exercise actual transport boundaries without inventing a stronger canonicalizer."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse,contextlib,hashlib,io,json,runpy,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;OUT=HERE/'boundary'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def write(p,x):
 assert not p.exists(),p;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def main():
 p=argparse.ArgumentParser();p.add_argument('--config',required=True);a=p.parse_args();cfg=read(a.config);reg=read(cfg['checked_source_services']['manifest']['path']);q=read(HERE/'case-freeze-v1.json');rows={r['id']:r for r in reg['services']};cases=[];OUT.mkdir(exist_ok=True)
 def add(service,role,raw,expected):
  path=OUT/(service+'--'+role+'-input.json');assert not path.exists();path.write_bytes(raw if isinstance(raw,bytes)else raw.encode());cases.append(dict(id=service+'--'+role,service=service,input=pin(path),expected=expected))
 fields={'t383-bar3':'rank','t383-k3-product':'exponent','t383-supported-rees':'a','t383-exterior-second':'rank','t383-fiveary':'power','t383-building-chains':'dimension','t383-eml-projective':'left','t383-source376-branch':'radix','CM-Nygaard-inverse-Frobenius-divisors':'cut','t383-erlang':'bits','t383-angular':'q','t383-higher':'degree','t383-thorin':'subdivisions','t383-independent':'bits'}
 for f in q['families']:
  key=f['id'];base=read(next(c['input']['path']for c in q['cases']if c['service']==key and c['role']=='positive'))
  z=dict(base);z['schema']='WrongReceiver-v1';add(key,'wrong-schema',json.dumps(z),'reject')
  z=dict(base);z['unknown_requested_promotion']=True;add(key,'unknown-field',json.dumps(z),'reject')
  z=dict(base);z[fields[key]]=[True,1]if fields[key]=='left'else True;add(key,'bool-type',json.dumps(z),'reject')
  raw=json.dumps(base).encode();raw+=b' '*(rows[key]['max_input_bytes']+1-len(raw));add(key,'original-byte-budget',raw,'reject')
 key='CM-Nygaard-inverse-Frobenius-divisors';base=read(next(c['input']['path']for c in q['cases']if c['service']==key and c['role']=='positive'));raw=json.dumps(base);valid=json.dumps(base['schema'])
 add(key,'malformed-json','{','reject')
 add(key,'duplicate-invalid-then-valid','{"schema":"Wrong-v1",'+raw[1:],'accept-last-key')
 add(key,'duplicate-valid-then-invalid',raw[:-1]+',"schema":"Wrong-v1"}','reject')
 z=dict(base);z['cut']=1.0;add(key,'float-type',json.dumps(z),'reject')
 z=dict(base);z['cut']='1';add(key,'string-integer',json.dumps(z),'reject')
 z=dict(base);z['cut']=None;add(key,'null-type',json.dumps(z),'reject')
 z=dict(base);z['cut']=float('nan');add(key,'nonfinite-json',json.dumps(z),'reject')
 add(key,'nested-root','['*1500+'0'+']'*1500,'reject-without-checked-output')
 z=dict(base);del z['cut'];add(key,'nested-field',json.dumps(z)[:-1]+',"cut":'+'['*1500+'0'+']'*1500+'}','reject-without-checked-output')
 write(OUT/'case-freeze-v1.json',dict(schema='Theory383TransportBoundaryFreeze-v1',status='FROZEN-BEFORE-TRANSPORT-PROBES',configuration=pin(a.config),registry=cfg['checked_source_services']['manifest'],cases=cases,duplicate_boundary='Last key wins in outer dispatcher; child receives canonical JSON.',automatic_promotions=0))
 basecmd=[sys.executable,'apoly/checked_source_service.py','--config',a.config];results=[]
 def execute(c):
  cmd=basecmd+['execute',c['service'],'--input',c['input']['path']];t=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=rows[c['service']]['timeout_seconds']+30)
  op=OUT/(c['id']+'-stdout.txt');ep=OUT/(c['id']+'-stderr.txt');op.write_text(r.stdout);ep.write_text(r.stderr)
  def parse(s):
   try:return json.loads(s)
   except(ValueError,TypeError):return None
  o,e=parse(r.stdout),parse(r.stderr)
  if c['expected']=='accept-last-key':ok=r.returncode==0 and isinstance(o,dict)and o.get('status')=='checked'and o.get('output',{}).get('status')=='checked'
  elif c['expected']=='reject':ok=r.returncode==2 and ((isinstance(e,dict)and e.get('status')=='rejected')or(isinstance(o,dict)and o.get('status')=='guard-rejected'))
  else:ok=r.returncode!=0 and (not isinstance(o,dict)or o.get('status')not in('checked','checked-partial'))
  row=dict(**c,invocation=cmd,exit_code=r.returncode,stdout=pin(op),stderr=pin(ep),elapsed_seconds=time.monotonic()-t,stdout_status=o.get('status')if isinstance(o,dict)else None,stderr_status=e.get('status')if isinstance(e,dict)else None,structured_rejection=bool((isinstance(e,dict)and e.get('status')=='rejected')or(isinstance(o,dict)and o.get('status')=='guard-rejected')),pass_=ok)
  print(json.dumps(dict(case=c['id'],pass_=ok,exit_code=r.returncode)),flush=True);return row
 with ThreadPoolExecutor(max_workers=2)as pool:
  for job in as_completed([pool.submit(execute,c)for c in cases]):results.append(job.result())
 results.sort(key=lambda x:x['id']);assert all(r['pass_']for r in results),[r for r in results if not r['pass_']]
 # The frozen public implementation is unchanged. This isolated injection tests
 # its existing exception/exit branch, not wall-clock enforcement or mathematics.
 module=runpy.run_path(str(ROOT/'apoly/checked_source_service.py'));oldrun=subprocess.run;oldargv=sys.argv[:];sout=io.StringIO();serr=io.StringIO()
 def timeout(*args,**kwargs):raise subprocess.TimeoutExpired(args[0],kwargs.get('timeout',1))
 try:
  subprocess.run=timeout;sys.argv=['checked_source_service.py','--config',a.config,'execute',key,'--input',next(c['input']['path']for c in q['cases']if c['service']==key and c['role']=='positive')]
  with contextlib.redirect_stdout(sout),contextlib.redirect_stderr(serr):code=module['main']()
 finally:subprocess.run=oldrun;sys.argv=oldargv
 out=json.loads(serr.getvalue());assert code==3 and out['status']=='budget-stop'and out['mathematical_obstruction_claimed']is False
 timeoutreceipt=dict(isolated_subprocess_timeout_injection=True,actual_elapsed_timeout_claimed=False,public_CLI_invocation=False,exit_code=code,stderr=out,automatic_promotions=0);write(OUT/'isolated-timeout-control-v1.json',timeoutreceipt)
 write(OUT/'receipt-v1.json',dict(schema='Theory383IndependentTransportBoundary-v1',status='PASS-WITH-DOCUMENTED-TRANSPORT-LIMITS',freeze=pin(OUT/'case-freeze-v1.json'),configuration=pin(a.config),cases=results,actual_public_invocations=len(results),all_controls_pass=True,isolated_timeout_control=pin(OUT/'isolated-timeout-control-v1.json'),limits={'duplicate_keys':'Public JSON uses last-key-wins before canonical child input; direct child duplicate rejection is not a public guarantee.','byte_budget':'Original bytes, including whitespace, are bounded before JSON decoding.','depth':'Only the two literal 1500-deep forms in this Python runtime were tested; no universal depth bound or cross-runtime structured rejection guarantee.','types':'Every new service rejects an exact-type Boolean hostile; additional integer float/string/null controls are tested on the symbolic CM receiver.','timeout':'An isolated TimeoutExpired injection checks the existing catch/exit branch; no actual elapsed timeout was fabricated.','partial_math':'Outer checked does not imply full target success; nested statuses and histories retain stops.'},automatic_promotions=0))
 print(json.dumps(dict(status='PASS',actual_public_invocations=len(results))))
if __name__=='__main__':main()
