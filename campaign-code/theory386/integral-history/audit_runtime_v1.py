from pathlib import Path
import sys,runpy,json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];name=sys.argv[1];mapping={'composition':'signed_composition_v1.py','derived':'exterior_derived_v1.py','product-law':'initialized_product_law_v1.py','sevenary-descent':'sevenary_service_v1.py','tag-inverse':'tag_service_v1.py'};seen=set();writes=[];enabled=True
# Record actual repository dependencies of each positive public execution.
def audit(event,args):
 if not enabled or event!='open' or not args or not isinstance(args[0],str):return
 p=Path(args[0]).resolve()
 if not p.is_relative_to(ROOT):return
 seen.add(p)
 mode=args[1]
 if isinstance(mode,str)and any(c in mode for c in 'wax+'):writes.append(str(p))
sys.addaudithook(audit);sys.argv=[str(D/mapping[name]),'--input',str(D/f'{name}-positive-input-v1.json')]
try:runpy.run_path(str(D/mapping[name]),run_name='__main__')
except SystemExit as e:assert not e.code
finally:
 enabled=False
 def pin(p):
  b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 assert not writes,writes
 deps=[pin(p)for p in sorted(seen)if p.is_file()];(D/f'{name}-runtime-dependencies-v1.json').write_text(json.dumps(dict(service=name,actual_opened_repository_files=deps,repository_writes=writes,no_repository_writes=True,external_libraries='Sage10.9/Python3.12 runtime; versions, not vendored code'),indent=2))
