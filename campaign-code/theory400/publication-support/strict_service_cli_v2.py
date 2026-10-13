"""Finite, strict transport adapters for unchanged Theory400 candidate kernels.

The service selector is frozen in the registry, never supplied in request JSON.
Only declared fields reach the primary kernel; no output path is supported.
"""
from pathlib import Path
from fractions import Fraction
import argparse, importlib.util, json, os, re, resource, signal, stat, sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
SPECS={
 'quantile':('analytic/original_quantile_v1.py','Theory400OriginalQuantileRequest-v1','Theory400OriginalQuantileResponse-v1',4096,90),
 'continuation':('analytic/changed_continuation_v1.py','Theory400ChangedContinuationRequest-v1','Theory400ChangedContinuationResponse-v1',2048,60),
 'observer':('integral-history/observer_dag_v1.py','OriginalObserverDAG-v1','Theory400ObserverDAGResponse-v1',16384,90),
 'one-motive':('geometry/puncture_one_motive_service_v1.py','Theory400PunctureOneMotiveRequest-v1','Theory400PunctureOneMotiveResult-v1',65536,30),
 'nested':('root/nested_partition_service_v2.py','Theory400NestedPartitionRequest-v1','Theory400NestedPartitionResponse-v1',65536,120)}

def need(ok,message):
 if not ok:raise ValueError(message)
def unique(pairs):
 d={}
 for k,v in pairs:
  need(k not in d,'duplicate JSON key: '+k);d[k]=v
 return d
def nonfinite(value):raise ValueError('nonfinite JSON constant: '+value)
def rational(x):
 need(type(x)is str and len(x)<=64 and re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',x) is not None,'bounded literal rational string required')
 q=Fraction(x);need(max(abs(q.numerator).bit_length(),q.denominator.bit_length())<=128,'rational height exceeds128 bits');return q
def label(x):return type(x)is str and re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]{0,31}',x) is not None
def request(raw,key):
 path,schema,output_schema,cap,seconds=SPECS[key]
 need(len(raw)<=cap,'request byte budget')
 o=json.loads(raw,object_pairs_hook=unique,parse_constant=nonfinite)
 need(type(o)is dict and o.get('schema')==schema,'exact request schema required')
 if key=='quantile':
  need(set(o)=={'schema','probability','degree','bisections','stream','other_streams'},'exact quantile fields required')
  need(0<rational(o['probability'])<1,'interior probability required')
  need(type(o['degree'])is int and 32<=o['degree']<=128,'degree integer32..128 required')
  need(type(o['bisections'])is int and 0<=o['bisections']<=8,'bisections integer0..8 required')
  others=o['other_streams'];need(label(o['stream']) and type(others)is list and len(others)<=16 and all(label(x)for x in others),'bounded literal stream labels required')
  need(len(set(others))==len(others)and o['stream']not in others,'distinct retained stream labels required')
 elif key=='continuation':
  need(set(o)=={'schema','epsilon','tail_ratio','levels'},'exact continuation fields required')
  need(0<rational(o['epsilon'])<Fraction(1,16)and 0<rational(o['tail_ratio'])<1,'epsilon/ratio guard')
  need(type(o['levels'])is int and 1<=o['levels']<=30,'levels integer1..30 required')
 elif key=='observer':
  # Fraction accepts decimal exponent notation; reject it before any power
  # allocation. The kernel's rational-height guard remains independently active.
  nodes=o.get('nodes')
  if type(nodes)is list:
   for n in nodes:
    if type(n)is dict and n.get('op')=='rational'and 'value'in n:
     x=n['value'];need(type(x)is str and len(x)<=128 and re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',x)is not None,'observer literal rational syntax/length guard')
 elif key=='one-motive':
  points=o.get('points')
  if type(points)is list:
   for row in points:
    if type(row)is list:
     for x in row:need(type(x)is str and len(x)<=24 and re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',x)is not None,'period-coordinate literal rational syntax/length guard')
 return o
def load(key):
 path=ROOT/'campaign-code/theory400'/SPECS[key][0]
 sys.path.insert(0,str(path.parent))
 spec=importlib.util.spec_from_file_location('theory400_fixed_'+key.replace('-','_'),path)
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def alarm(signum,frame):raise TimeoutError('finite wall/CPU execution budget')
def read_input(path,cap):
 if path is None:return sys.stdin.buffer.read(cap+1)
 fd=os.open(path,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW)
 try:
  need(stat.S_ISREG(os.fstat(fd).st_mode),'regular non-symlink request file required')
  with os.fdopen(fd,'rb',closefd=False)as f:return f.read(cap+1)
 finally:os.close(fd)
def main():
 p=argparse.ArgumentParser();p.add_argument('--service',choices=sorted(SPECS),required=True);p.add_argument('--input');a=p.parse_args()
 seconds=SPECS[a.service][4]
 signal.signal(signal.SIGALRM,alarm);signal.signal(signal.SIGXCPU,alarm)
 resource.setrlimit(resource.RLIMIT_CPU,(seconds,seconds+1));signal.alarm(seconds)
 try:
  o=request(read_input(a.input,SPECS[a.service][3]),a.service)
  # The inherited observer prefix resolves its immutable module relative to ROOT.
  os.chdir(ROOT);m=load(a.service)
  if a.service in ('quantile','continuation'):
   inner={k:v for k,v in o.items()if k!='schema'};out=m.quantile(inner)if a.service=='quantile'else m.check(inner)
   out=dict(schema=SPECS[a.service][2],status='checked-instance',**out)
  elif a.service=='observer':out=dict(schema=SPECS[a.service][2],status='checked-instance',native_ports=0,**m.check(o))
  elif a.service=='one-motive':out=m.check(o)
  else:out=m.run(o)
  print(json.dumps(out,sort_keys=True,allow_nan=False));return 0
 except TimeoutError as e:
  print(json.dumps(dict(status='budget-stop',reason=str(e),automatic_promotions=0,mathematical_obstruction_claimed=False)));return 3
 except(ValueError,TypeError,KeyError,UnicodeError,OSError,RecursionError,ZeroDivisionError)as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));return 2
 finally:signal.alarm(0)
if __name__=='__main__':sys.exit(main())
