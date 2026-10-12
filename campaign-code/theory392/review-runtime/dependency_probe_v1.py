"""Fresh changed execution to observe repository imports and actual data reads."""
from pathlib import Path
import sys,json,runpy,builtins
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(Path(__file__).parent))
from common_v1 import pin,read
sid=sys.argv[1];reg=read('campaign-code/theory392/root/proposed-service-registry-v3.json');row=next(r for r in reg['services']if r['id']==sid)
data=next(c['input']for c in read('campaign-code/theory392/review-runtime/prospective-services-v1.json')['cases']if c['service']==sid and c['id']=='changed')
reads=set();orig_open=builtins.open;orig_read_bytes=Path.read_bytes;orig_read_text=Path.read_text

def remember(p):
 try:
  q=Path(p).resolve()
  if q.is_relative_to(R) and q.is_file():reads.add(str(q.relative_to(R)))
 except(TypeError,ValueError,OSError):pass

def tracked_open(p,*a,**k):
 if not a or ('w'not in str(a[0])and'a'not in str(a[0])):remember(p)
 return orig_open(p,*a,**k)
def rb(p,*a,**k):remember(p);return orig_read_bytes(p,*a,**k)
def rt(p,*a,**k):remember(p);return orig_read_text(p,*a,**k)
builtins.open=tracked_open;Path.read_bytes=rb;Path.read_text=rt
sys.path.insert(0,str((R/row['implementation']['path']).parent));m=runpy.run_path(str(R/row['implementation']['path']),run_name='dependency_probe');result=m['execute'](data)
builtins.open=orig_open;Path.read_bytes=orig_read_bytes;Path.read_text=orig_read_text
mods=set()
for module in list(sys.modules.values()):
 f=getattr(module,'__file__',None)
 if f:
  p=Path(f).resolve()
  if p.is_file() and p.is_relative_to(R) and not p.is_relative_to(Path(__file__).parent):mods.add(str(p.relative_to(R)))
expected={r['path']for r in [row['implementation'],*row['dependencies']]};required=mods|{p for p in reads if not p.endswith('.pyc') and '/review-runtime/'not in p};missing=required-expected
print(json.dumps(dict(service=sid,changed_input_sha256=__import__('hashlib').sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest(),actual_imports=[pin(p)for p in sorted(mods)],actual_reads=[pin(p)for p in sorted(reads)if not p.endswith('.pyc')],missing_dependency_paths=sorted(missing),status='PASS'if not missing else'GAP',output_status=result.get('status','checked-constructor'),automatic_promotions=0),sort_keys=True))
