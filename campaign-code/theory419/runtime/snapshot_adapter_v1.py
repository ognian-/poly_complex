"""Execute an explicit local dependency closure from verified byte copies.
No atomic repository snapshot, package hermeticity or mutation-history claim.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,math,os,tempfile,types,sys,numbers
from common419_v1 import ROOT,need,checked

def bounded(p,n):
 with Path(p).open('rb')as f:b=f.read(n+1)
 need(len(b)<=n,'input byte budget');return b
def strict(b):
 def pairs(rows):
  d={}
  for k,v in rows:need(k not in d,'duplicate JSON key');d[k]=v
  return d
 return json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('nonfinite JSON')))
def shape(x,depth=0):
 need(depth<=12,'JSON nesting budget')
 if type(x)is str:need(len(x)<=256,'scalar text budget')
 elif type(x)is int:need(x.bit_length()<=512,'integer bit budget')
 elif type(x)is float:need(math.isfinite(x),'nonfinite number')
 elif type(x)is dict:
  need(len(x)<=32,'object width budget')
  for k,v in x.items():shape(k,depth+1);shape(v,depth+1)
 elif type(x)is list:
  need(len(x)<=4000,'array width budget')
  for v in x:shape(v,depth+1)

def validate(req,spec):
 need(type(req)is dict and req.get('schema')==spec['input_schema'],'exact versioned request schema')
 need(set(req)==set(spec['fields']),'unknown or missing request field')
 need(req.get('receiver')==spec['receiver'],'exact original receiver')
 q={k:v for k,v in req.items()if k not in ['schema','receiver']}
 if spec['call_style']=='quota':
  need(type(q['checkpoint'])in[dict,type(None)],'checkpoint object or null required')
  if q['checkpoint']is not None:
   need(type(q['checkpoint'].get('history'))is list and len(q['checkpoint']['history'])<=3000,'checkpoint validation work budget')
  need(type(q['budget'])is int and 1<=q['budget']<=100000,'bounded recorder budget 1..100000')
 return q

def snapshot(spec,parent):
 repo=Path(parent)/'repository';repo.mkdir()
 selected=[]
 for r in spec['dependencies']:
  raw=checked(r);rel=r['snapshot_path'];dest=(repo/rel).resolve()
  need(dest.is_relative_to(Path(parent).resolve()),'dependency escapes snapshot root')
  need(not dest.exists(),'snapshot path collision')
  dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw);dest.chmod(0o444)
  selected.append(dict(path=r['path'],snapshot_path=rel,bytes=len(raw),sha256=sha256(raw).hexdigest()))
 return repo,selected

def invoke(spec,req,repo):
 entry=repo/spec['entrypoint'];raw=entry.read_bytes();m=types.ModuleType('theory419_snapshot_'+spec['family'].replace('-','_'));m.__file__=str(entry);m.__package__=None
 old=os.getcwd()
 try:
  os.chdir(repo);exec(compile(raw,str(entry),'exec'),m.__dict__)
  f=getattr(m,spec['function']);q=validate(req,spec)
  if spec['call_style']=='dict':out=f(req)
  elif spec['call_style']=='without-receiver':out=f({k:v for k,v in req.items()if k!='receiver'})
  elif spec['call_style']=='kwargs':out=f(**q)
  elif spec['call_style']=='quota':out=f(q['bits'],q['quota'],q['budget'],q['checkpoint'])
  else:raise ValueError('unknown call style')
 finally:os.chdir(old)
 need(type(out)is dict and out.get('automatic_promotions')==0,'producer authority guard')
 if spec['producer_schema'] is not None:need(out.get('schema')==spec['producer_schema'],'producer response schema')
 if spec['call_style']=='quota':out=dict(out,schema=spec['producer_schema']or'Theory419QuotaRecorderOutput-v1')
 need(out.get('status')in spec['accepted_statuses'],'producer refused request')
 if out.get('status')=='BUDGET_EXHAUSTED':out=dict(out,producer_status='BUDGET_EXHAUSTED',status='budget-stop-reachable-checkpoint')
 return out

def exact_json(x):
 if x is None or type(x) in [str,int,bool]:return x
 if type(x)is float:
  need(math.isfinite(x),'nonfinite output');return x
 if isinstance(x,numbers.Integral):return int(x)
 if type(x)is list or type(x)is tuple:return [exact_json(v)for v in x]
 if type(x)is dict:
  need(all(type(k)is str for k in x),'nonstring output key');return {k:exact_json(v)for k,v in x.items()}
 raise TypeError('Unsupported exact output type: '+type(x).__name__)

def run(manifest_path,manifest_sha,input_path):
 raw=bounded(ROOT/manifest_path,1000000);need(sha256(raw).hexdigest()==manifest_sha,'dependency manifest changed');spec=strict(raw)
 req=strict(bounded(input_path,spec['max_input_bytes']));shape(req);validate(req,spec)
 with tempfile.TemporaryDirectory(prefix='poly-t419-source-snapshot-')as tmp:
  repo,selected=snapshot(spec,tmp);out=invoke(spec,req,repo)
  for r in spec['dependencies']:checked(r)
 out['native_composable']=False;out.pop('registered_service',None);out['registry_admission_requires_external_root_record']=True
 out['runtime_snapshot']={'kind':'explicit-local-dependency-byte-copies','selected_files':selected,'source_file_checks':2*len(selected),'producer_calls':1,'atomic_cross_file_snapshot':False,'external_packages_snapshotted':False,'permanent_ABA_detection':False}
 out=exact_json(out);encoded=json.dumps(out,allow_nan=False);need(len(encoded.encode())<=spec['max_output_bytes'],'output byte budget')
 return out

def main(manifest_path,manifest_sha):
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:print(json.dumps(run(manifest_path,manifest_sha,args.input),sort_keys=True,allow_nan=False));return 0
 except(ValueError,TypeError,KeyError,OSError,OverflowError,ZeroDivisionError,RecursionError,AssertionError)as e:
  print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0,native_composable=False)));return 2
