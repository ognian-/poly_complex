"""Verified local byte closure and isolated worker; no global history theorem."""
from common421_v1 import *
import argparse,subprocess,tempfile,math,os
from byte_cache_v1 import get as cache_bytes

def strict(raw):
 def pairs(rows):
  d={}
  for k,v in rows:need(k not in d,'duplicate JSON key');d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON constant')))
def shape(x,depth=0):
 need(depth<=16,'nesting budget')
 if type(x)is str:need(len(x)<=256,'string budget')
 elif type(x)is int:need(x.bit_length()<=512,'integer budget')
 elif type(x)is float:need(math.isfinite(x),'nonfinite number')
 elif type(x)is dict:
  need(len(x)<=32,'object width budget')
  for k,v in x.items():shape(k,depth+1);shape(v,depth+1)
 elif type(x)is list:
  need(len(x)<=12000,'array width budget')
  for v in x:shape(v,depth+1)
def validate(req,spec):
 need(type(req)is dict and set(req)==set(spec['fields']),'exact request fields')
 need(req['schema']==spec['input_schema'],'versioned request schema')
 need(req['receiver']==spec['receiver'],'original receiver guard')
 if spec['family'] in ['fractional-selected-laplace','GEM-tail']:
  from fractions import Fraction
  import re
  for k in spec['rational_fields']:
   v=req[k];need(type(v)is str and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',v),'canonical rational string required')
   need(str(Fraction(v))==v,'reduced rational required')
 elif spec['family']=='a5-cyclotomic':
  need(type(req['prime'])is int and req['prime']==3,'genuine integer prime 3')
 elif spec['family']=='moment-ternary':
  need(type(req['g'])is int and abs(req['g'])<=1000000,'integer g with operational absolute bound one million')

def run(manifest_path,manifest_sha,input_path):
 raw=(ROOT/manifest_path).read_bytes();need(sha256(raw).hexdigest()==manifest_sha,'manifest digest changed');spec=strict(raw)
 with Path(input_path).open('rb')as f:raw=f.read(spec['max_input_bytes']+1)
 need(len(raw)<=spec['max_input_bytes'],'input byte budget');req=strict(raw);shape(req);validate(req,spec)
 hits=0
 with tempfile.TemporaryDirectory(prefix='poly-t421-call-')as tmp:
  repo=Path(tmp)/'repository';repo.mkdir()
  for r in spec['dependencies']:
   raw=checked(r)
   if 'relocation'in r:
    z=r['relocation'];need(raw.count(z['old'].encode())==z['count']==1,'exact relocation precondition');raw=raw.replace(z['old'].encode(),z['new'].encode())
   need(sha256(raw).hexdigest()==r['snapshot_sha256'],'executed dependency digest')
   raw,hit=cache_bytes(raw,r['snapshot_sha256'],Path(tempfile.gettempdir())/'poly-complex-theory421-byte-cache-v1');hits+=int(hit);dest=(repo/r['snapshot_path']).resolve();need(dest.is_relative_to(repo),'snapshot escape');need(not dest.exists(),'dependency collision');dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw);dest.chmod(0o444)
  worker=Path(tmp)/'worker.py';worker.write_bytes(checked(spec['worker']))
  sp=Path(tmp)/'spec.json';sp.write_text(json.dumps(spec));ip=Path(tmp)/'input.json';ip.write_text(json.dumps(req,allow_nan=False))
  command=['bash',str(ROOT/'campaign-code/theory361/run-python.sh'),'-I','-B',str(worker),str(sp),str(ip)]
  process=subprocess.run(command,cwd=repo,text=True,capture_output=True,timeout=spec['worker_timeout_seconds'])
  need(process.returncode==0,'isolated worker refused: '+process.stdout.strip()[-600:]+process.stderr[-400:]);out=strict(process.stdout)
  for r in spec['dependencies']:
   checked(r);need(sha256((repo/r['snapshot_path']).read_bytes()).hexdigest()==r['snapshot_sha256'],'snapshot file mutated')
 out['runtime_snapshot']=dict(kind='explicit-local-byte-closure-isolated-worker',files=len(spec['dependencies']),fresh_process=True,python_isolated_flag=True,observed_closure_complete_for_this_invocation=True,external_packages_snapshotted=False,atomic_cross_file_snapshot=False,permanent_ABA_detection=False,shared_result_cache=False,byte_cache='digest-keyed-lock-atomic-publish-verify-every-hit',byte_cache_hits=hits)
 out['registry_admission_requires_external_root_record']=True;need(len(json.dumps(out).encode())<=5000000,'output budget');return out
def main(manifest_path,manifest_sha):
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:print(json.dumps(run(manifest_path,manifest_sha,a.input),sort_keys=True,allow_nan=False));return 0
 except(ValueError,TypeError,KeyError,OSError,RecursionError,subprocess.SubprocessError)as e:
  print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0,native_composable=False)));return 2
