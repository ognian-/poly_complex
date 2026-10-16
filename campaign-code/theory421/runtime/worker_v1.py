"""One isolated process; only the explicit local closure may be read as repo data."""
import json,sys,os,types,math,numbers
from pathlib import Path

def need(c,m):
 if not c:raise ValueError(m)
def exact(x):
 if x is None or type(x)in[str,int,bool]:return x
 if isinstance(x,numbers.Integral):return int(x)
 if type(x)is float:need(math.isfinite(x),'nonfinite producer output');return x
 if type(x)in[list,tuple]:return [exact(y)for y in x]
 if type(x)is dict:need(all(type(k)is str for k in x),'string keys');return {k:exact(v)for k,v in x.items()}
 raise TypeError('Unsupported output '+type(x).__name__)
def main():
 root=Path.cwd().resolve();spec=json.loads(Path(sys.argv[1]).read_text());req=json.loads(Path(sys.argv[2]).read_text())
 allowed={str((root/r['snapshot_path']).resolve())for r in spec['dependencies']};observed=set();external_repos=[Path(x).resolve()for x in spec['forbidden_live_roots']]
 def audit(event,args):
  if event!='open' or not isinstance(args[0],(str,bytes,os.PathLike)):return
  p=Path(os.fsdecode(args[0])).resolve()
  if p.is_relative_to(root):
   # SourceFileLoader probes nonexistent bytecode even under -B; no bytecode is executed.
   if p.suffix=='.pyc'and '__pycache__'in p.parts and not p.exists():return
   need(str(p)in allowed,'undeclared local file '+str(p.relative_to(root)))
   need(not isinstance(args[1],str)or not any(k in args[1]for k in 'wax+'),'local writes forbidden')
   observed.add(str(p.relative_to(root)))
  elif any(p.is_relative_to(x)for x in external_repos):raise ValueError('live repository escape '+str(p))
 sys.addaudithook(audit)
 entry=root/spec['entrypoint'];m=types.ModuleType('theory421_candidate');m.__file__=str(entry);m.__package__=None
 exec(compile(entry.read_bytes(),str(entry),'exec'),m.__dict__)
 q={k:v for k,v in req.items()if k not in ['schema','receiver']}
 out=getattr(m,spec['function'])({k:v for k,v in req.items() if k!='schema'}) if spec['call_style']=='dict-no-schema' else getattr(m,spec['function'])(req) if spec['call_style']=='dict' else getattr(m,spec['function'])(**q)
 need(type(out)is dict and type(out.get('automatic_promotions'))is int and out['automatic_promotions']==0,'authority boundary')
 need(out.get('status')in ['PASS','BUDGET_EXHAUSTED'],'producer rejected')
 if out['status']=='BUDGET_EXHAUSTED':out.update(producer_status='BUDGET_EXHAUSTED',status='budget-stop-reachable-checkpoint')
 out['schema']=spec['output_schema'];out['native_composable']=False
 out['local_closure_reads']=sorted(observed)
 print(json.dumps(exact(out),allow_nan=False,sort_keys=True))
if __name__=='__main__':
 try:main()
 except(ValueError,TypeError,KeyError,OSError,OverflowError,ZeroDivisionError,AssertionError)as e:
  print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0,native_composable=False)));sys.exit(2)
