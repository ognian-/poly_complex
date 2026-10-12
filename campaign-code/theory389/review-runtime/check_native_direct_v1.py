"""Primitive domain guards and actual engine admission dependency boundary."""
import sys,json,copy,ast
from pathlib import Path
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(Path(__file__).parent))
from prepare_review_v1 import pin,read,freeze,D,closure
import theory389_interval_native as native
import current_atlas_search_389 as router
checks=[]
def rejects(name,fn):
 try:fn()
 except (ValueError,TypeError,KeyError,ZeroDivisionError):checks.append(name)
 else:raise AssertionError(name+' accepted')
bits=128;one=native.primitive('literal',['1'],bits);zero=native.primitive('literal',['0'],bits)
assert one==dict(sort='OutwardRealInterval388',bits=bits,lo='1',hi='1');checks.append('exact literal')
rejects('grid',lambda:native.primitive('log',[dict(one,lo='1/3')],bits))
rejects('precision mismatch',lambda:native.primitive('log',[dict(one,bits=64)],bits))
rejects('precision boolean',lambda:native.primitive('literal',['1'],True))
rejects('precision lower cap',lambda:native.primitive('literal',['1'],63))
rejects('precision upper cap',lambda:native.primitive('literal',['1'],257))
rejects('zero division',lambda:native.primitive('div',[one,zero],bits))
rejects('log zero',lambda:native.primitive('log',[zero],bits))
rejects('reversed interval',lambda:native.primitive('exp',[dict(one,lo='2')],bits))
rejects('unknown operation',lambda:native.primitive('sin',[one],bits))
rejects('wrong arity',lambda:native.primitive('mul',[one],bits))
rejects('wrong sort',lambda:native.primitive('add',[dict(one,sort='forged'),one],bits))
rejects('unexpected interval key',lambda:native.primitive('exp',[dict(one,extra=1)],bits))
cfg=read('campaign-code/theory389/root/native-probes/configuration-v1.json');admission=router.extension(cfg)
given=read('campaign-code/theory389/root/native-probes/positive-given-v1.json');eng=native.engine(given)
router.verify_engine_admission(eng,admission);checks.append('all actual engine dependency hashes fixed in admission')
for path in eng._pins:
 bad=copy.deepcopy(admission);bad['dependencies']=[p for p in bad['dependencies']if p['path']!=path]
 rejects('missing engine pin '+path,lambda b=bad:router.verify_engine_admission(eng,b))
bad=copy.deepcopy(admission);bad['dependencies'][0]['sha256']='0'*64
rejects('changed engine digest',lambda:router.verify_engine_admission(eng,dict(admission,dependencies=[dict(p,sha256='0'*64)if p['path']=='apoly/theory389_interval_native.py'else p for p in admission['dependencies']])))
# Whole-module AST traversal sees dormant callbacks and historical source paths
# that are never reached by this disjoint Euler route. Check module-level
# import closure separately, then trace every actual callback file below.
def module_imports(path):
 tree=ast.parse((R/path).read_text());names=[]
 class Imports(ast.NodeVisitor):
  def visit_FunctionDef(self,node):pass
  def visit_AsyncFunctionDef(self,node):pass
  def visit_ClassDef(self,node):pass
  def visit_Import(self,node):names.extend(x.name for x in node.names)
  def visit_ImportFrom(self,node):
   if node.module:names.append(node.module)
 Imports().visit(tree)
 paths=[Path('apoly')/Path(*n.split('.')).with_suffix('.py') for n in names]
 return sorted({str(p) for p in paths if (R/p).is_file()})
files=set();edges=[];stack=['apoly/theory389_interval_native.py']
while stack:
 p=stack.pop()
 if p in files:continue
 files.add(p)
 for q in module_imports(p):edges.append([p,q]);stack.append(q)
assert files<={p['path']for p in admission['dependencies']};checks.append('module-level static import closure included')
executed=set()
def profile(frame,event,arg):
 if event=='call':
  p=Path(frame.f_code.co_filename)
  if p.is_absolute() and p.is_relative_to(R/'apoly'):executed.add(str(p.relative_to(R)))
changed=copy.deepcopy(given);changed[0]['value'].update(a='4/521',b='3/7',n=16,bits=128,budget=1000)
sys.setprofile(profile)
try:
 e=native.engine(changed);g=e.bind('Euler-normalization388',['source']).to_dict()
 output=e.execute(e.plan(g,max_steps=3),goal=g,reviewer='independent-runtime',evidence='frozen baseline',checker_budget=3)
finally:sys.setprofile(None)
assert output['status']=='constructed' and executed<={p['path']for p in admission['dependencies']}
checks.append('changed execution callback dependency closure included')
assert router.extension(read('search-current.json'))is None;checks.append('historical configuration has no component admission')
# Check absence of extension dispatch without initializing the unchanged large
# Source owner. Replacing only the backend loader makes that boundary explicit.
class BackendReached(Exception):pass
old=router.frozen.load_backend;router.frozen.load_backend=lambda config:(_ for _ in ()).throw(BackendReached())
args=router.frozen.parser().parse_args(['native','--given','campaign-code/theory389/root/native-probes/positive-given-v1.json','--request','campaign-code/theory389/root/native-probes/positive-request-v1.json'])
try:
 try:router.dispatch_native(args,cfg,None)
 except BackendReached:checks.append('no admission dispatches inherited backend, never Euler component')
 else:raise AssertionError('unadmitted Euler dispatched')
finally:router.frozen.load_backend=old
freeze('native-direct-validation-v1.json',dict(schema='Theory389NativeDirectReview-v1',status='PASS',checks=checks,engine_pins=[pin(p)for p in sorted(eng._pins)],AST_module_import_closure=[pin(p)for p in sorted(files)],actual_changed_execution_closure=[pin(p)for p in sorted(executed)],import_edges=edges,automatic_promotions=0,limitations=['No-admission native dispatch boundary is tested with a sentinel backend loader; the unchanged full Source owner is not initialized. Primitive domain probes are direct and are not represented as public raw-certificate routes.','Conservative whole-module AST scan also reaches dormant inherited callbacks and historical experiment string literals. Those are outside the actual Euler route; module initialization imports and changed execution calls are separately captured.']))
print(json.dumps(dict(status='PASS',checks=len(checks))))
