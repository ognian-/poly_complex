"""Execute the publisher's actual qualification-validation AST on hostile rows.

This is a guard unit test, not full publication staging. No authority is granted.
"""
from pathlib import Path
from hashlib import sha256
import ast,json,copy,subprocess
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
source=ROOT/'campaign-code/theory440/runtime/publication/publish_admitted_v1.py'
raw=source.read_bytes();tree=ast.parse(raw)
stage=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='stage')
loops=[n for n in stage.body if isinstance(n,ast.For)and ast.unparse(n.iter)=="overlay['qualifications']"]
assert len(loops)==1
code=compile(ast.Module(body=loops,type_ignores=[]),str(source),'exec')
def need(v,m):
 if not v:raise ValueError(m)
def zero(v):return type(v)is int and v==0
def digest(x):return sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
proof=pin(ROOT/'campaign-code/theory440/review-octic/review-v1.md')
prior={'record_id':'test-row','current_statement':'Historical bounded construction.','current_guards':['Smooth domain only','Exceptional coefficient not computed'],'evidence':[proof],'current_actual_receiver':'actual smooth receiver','completed_local_bindings':['old-equation']}
historical={'id':'test-row','statement':'Frozen original'}
base={'record_id':'test-row','historical_record_sha256':digest(historical),'inherited_qualification_context':prior,'current_statement':prior['current_statement']+' Current source computation.','current_guards':prior['current_guards']+['Integral Betti receiver only'],'current_remaining_operand':'Integral algebraic representative remains pending.','current_next_exact_test':'Construct an actual cycle.','current_actual_receiver':prior['current_actual_receiver'],'completed_local_bindings':prior['completed_local_bindings'],'evidence':[proof],'native_execution':False,'automatic_promotions':0}
class Store:
 def observe(self,ref):need(pin(ROOT/ref['path'])==ref,'Changed input pin')
cases=[]
def test(name,row,valid=False):
 env={'overlay':{'qualifications':[row]},'all_records':{'test-row':historical},'old_effective':{'test-row':prior},'digest':digest,'need':need,'zero':zero,'store':Store()}
 try:exec(code,env)
 except (ValueError,TypeError,KeyError)as e:
  assert not valid,(name,str(e));cases.append({'case':name,'status':'REJECTED','reason':str(e)});return
 assert valid,'Accepted hostile '+name;cases.append({'case':name,'status':'PASS'})
test('complete-retention',copy.deepcopy(base),True)
replacement=copy.deepcopy(base);replacement['current_guards'].remove('Exceptional coefficient not computed');replacement['current_guards'].append('Exceptional coefficients vanish in the retained sector only')
replacement['superseded_guard_refinements']=[{'previous_guard':'Exceptional coefficient not computed','current_guard':'Exceptional coefficients vanish in the retained sector only','reason':'New receiver-specific exact computation supersedes only the uncomputed claim.','evidence':[proof]}]
test('typed-supported-replacement',copy.deepcopy(replacement),True)
for name,fn in [('drop-prior-guard',lambda q:q['current_guards'].remove('Smooth domain only')),('drop-evidence',lambda q:q.update(evidence=[])),('drop-context',lambda q:q.pop('inherited_qualification_context')),('change-context',lambda q:q['inherited_qualification_context'].update(current_statement='changed')),('erase-history',lambda q:q.update(current_statement='Only new statement.')),('change-receiver',lambda q:q.update(current_actual_receiver='different')),('drop-bindings',lambda q:q.pop('completed_local_bindings')),('missing-next',lambda q:q.update(current_next_exact_test='')),('authority-bool',lambda q:q.update(automatic_promotions=False)),('native-promotion',lambda q:q.update(native_execution=True))]:
 q=copy.deepcopy(base);fn(q);test(name,q)
for name,fn in [('replacement-no-reason',lambda q:q['superseded_guard_refinements'][0].update(reason='')),('replacement-no-evidence',lambda q:q['superseded_guard_refinements'][0].update(evidence=[])),('replacement-unknown-old',lambda q:q['superseded_guard_refinements'][0].update(previous_guard='not inherited')),('replacement-not-active',lambda q:q['current_guards'].remove('Exceptional coefficients vanish in the retained sector only')),('replacement-still-active',lambda q:q['current_guards'].append('Exceptional coefficient not computed')),('replacement-extra-field',lambda q:q['superseded_guard_refinements'][0].update(authority=True)),('replacement-duplicate',lambda q:q['superseded_guard_refinements'].append(copy.deepcopy(q['superseded_guard_refinements'][0]))),('replacement-pin-change',lambda q:q['superseded_guard_refinements'][0]['evidence'][0].update(bytes=0))]:
 q=copy.deepcopy(replacement);fn(q);test(name,q)
template=ROOT/'campaign-code/theory440/runtime/publication/admission-template-v1.json'
p=subprocess.run(['python3','-B',str(source),'--admission',str(template.relative_to(ROOT)),'--version','99101'],cwd=ROOT,capture_output=True,text=True)
assert p.returncode!=0 and 'Explicit root publication admission required' in p.stderr
assert not (source.parent/'outputs-v99101').exists()
cases.append({'case':'actual-unadmitted-publication-template','status':'REJECTED','returncode':p.returncode})
assert source.read_bytes()==raw
out={'schema':'Theory440IndependentPublicationGuardReview-v1','status':'PASS','publisher':pin(source),'cases':cases,'scope':'Production validation AST executed on isolated rows, plus actual unadmitted CLI rejection. Full admitted candidate stage is a separate required check.','automatic_promotions':0}
(HERE/'qualification-guards-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','cases':len(cases)}))
