from pathlib import Path
from hashlib import sha256
import ast,copy,json,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory394/';P=R/D/'publication-prep'
sys.path.insert(0,str(P));import publication_io_v1 as io
from preflight_v3 import check_refs
names={'qualify_trajectory_display','qualify_trajectory_display_legacy'}
source=P/'assemble_records_v10.py';tree=ast.parse(source.read_text());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in names]
assert len(nodes)==2
ctx=dict(require=io.require,pin=io.pin,read=io.read,check_refs=check_refs,raw_bytes=io.raw_bytes)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),ctx)
f=ctx['qualify_trajectory_display'];path=D+'review-runtime/trajectory/evaluation-v1.json';qp=D+'review-runtime/trajectory/publication-qualification-v1.json';raw=io.read(path);q=io.read(qp);rp=io.pin(path);qr=io.pin(qp)
before=json.dumps(raw,sort_keys=True);out,meta=f(raw,rp,q,qr);assert json.dumps(raw,sort_keys=True)==before
assert out['useful_partial_constructions']['counts_by_policy']=={'statement-idf':1,'typed-literal-overlap':1}
assert(meta['current_entrypoint_rule_union'],meta['current_entrypoint_interface_union'])==(430,440)
checks=[dict(name='Current outcomes adapt without changing raw receipt',result='PASS')]
for label,edit in [
 ('wrong useful partial count',lambda t,x:x['useful_partials_by_policy'].__setitem__('statement-idf',2)),
 ('wrong explicit support count',lambda t,x:t.__setitem__('local_Euler_supporting_engine_rules',430)),
 ('unadmitted native constructor',lambda t,x:t.__setitem__('new_native_rules',1)),
 ('hidden trained policy',lambda t,x:t.__setitem__('learned_model_used',True)),
 ('unknown qualification schema',lambda t,x:x.__setitem__('schema','UncheckedSchema')),
 ('invented terminal class',lambda t,x:next(iter(t['policy_results'].values()))['outcomes'][0].__setitem__('terminal_class','proved-by-ranking')),
 ('ambiguous legacy alias in new schema',lambda t,x:t.__setitem__('native_runtime_union',{'rules':430,'interfaces':440})),
 ('changed execution pin',lambda t,x:x['raw_evaluation'].__setitem__('bytes',0))]:
 t=copy.deepcopy(raw);x=copy.deepcopy(q);edit(t,x)
 try:f(t,rp,x,qr)
 except (ValueError,AssertionError,KeyError):checks.append(dict(name=label,result='REJECTED'))
 else:raise AssertionError(label)
# The historical branch still qualifies the existing immutable393 schema.
old='campaign-code/theory393/review-runtime/trajectory/';t,m=f(io.read(old+'evaluation-v1.json'),io.pin(old+'evaluation-v1.json'),io.read(old+'publication-qualification-v1.json'),io.pin(old+'publication-qualification-v1.json'))
assert t['useful_partial_constructions']['counts_by_policy']=={'current-whole-json-formula':2,'statement-receiver-symbolic':2}
checks.append(dict(name='Retained393 raw schema still qualifies',result='PASS'))
receipt=dict(schema='Theory394TrajectoryDisplayAdapterValidation-v1',status='PASS',automatic_promotions=0,checks=checks,implementation=io.pin(str(source.relative_to(R))),script=io.pin(str(Path(__file__).relative_to(R))),raw_unchanged=io.pin(path)==rp,qualification=qr,mathematical_executions_replayed=0)
p=R/D/'root/trajectory-display-adapter-validation-v1.json';b=(json.dumps(receipt,indent=2,sort_keys=True)+'\n').encode();assert not p.exists();p.write_bytes(b)
print('PASS',len(checks),'display/schema checks; mathematical execution receipts unchanged')
