from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
checks=[]
def need(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok):need(ok,name);checks.append(dict(name=name,status='PASS'))
def reject(name,run):
 try:run()
 except(ValueError,KeyError,FileNotFoundError)as e:checks.append(dict(name=name,status='PASS',hostile='REJECTED',reason=str(e)));return
 raise ValueError('Hostile accepted: '+name)
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((ROOT/path).read_bytes())
def check_refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():need(pin(x['path'])=={k:x[k]for k in ('path','bytes','sha256')},'Stale pin '+x['path'])
  for y in x.values():check_refs(y)
 elif isinstance(x,list):
  for y in x:check_refs(y)
source=OUT/'proposed-publication-v5/assemble_records_v5.py';script=source.read_text();tree=ast.parse(script)
functions=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='qualify_trajectory_display']
need(len(functions)==1,'Missing pure display boundary')
ns=dict(require=need,pin=pin,read=read,check_refs=check_refs)
exec(compile(ast.Module(body=functions,type_ignores=[]),str(source),'exec'),ns);qualify=ns['qualify_trajectory_display']
rawref=pin('campaign-code/theory391/review-runtime/trajectory/evaluation-v1.json');raw=read(rawref['path']);before=json.dumps(raw,sort_keys=True)
qref=pin('campaign-code/theory391/review-runtime/trajectory/publication-qualification-v1.json');q=read(qref['path'])
out,runtime=qualify(raw,rawref,q,qref)
counts={k:v['terminal_classes']['useful-partial']for k,v in raw['policy_results'].items()}
check('partial counts derive exactly from frozen terminal classes',out['useful_partial_constructions']['counts_by_policy']==counts=={'typed-overlap':1,'shortest-known-route':1,'hostile-priority':1})
check('count derivation agrees with actual outcome terminal classes',all(counts[k]==sum(o['terminal_class']=='useful-partial'for o in v['outcomes'])for k,v in raw['policy_results'].items()))
check('no nonexistent policy useful_partials scalar is required',all('useful_partials'not in row for row in raw['policy_results'].values()))
check('raw evaluation dictionary and pinned bytes remain unchanged',json.dumps(raw,sort_keys=True)==before and pin(rawref['path'])==rawref)
check('Source dispatcher and supporting engine counts remain distinct',runtime['inherited_Source_rules']==427 and runtime['inherited_Source_interfaces']==439 and runtime['current_entrypoint_rule_union']==430 and runtime['current_entrypoint_interface_union']==440 and runtime['local_supporting_engine_rules']==25 and runtime['local_supporting_engine_interfaces']==33)
check('both model card and manifest pin qualification and runtime scope',script.count('publication_qualification=qualification_ref,qualified_runtime_scope=qualified_runtime')==2)
check('Theory391 generated work filenames and prose corrected',"f'evidence/Theory391-work-{n}-v1.json'"in script and 'Theory391 root-adjudicated mathematical phase.'in script and 'Theory390-work-'not in script and 'Theory390 root-adjudicated mathematical phase.'not in script)
oldrunner=(ROOT/'campaign-code/theory391/publication-prep/run_publication_v4.py').read_text();newrunner=(OUT/'proposed-publication-v5/run_publication_v5.py').read_text()
check('runner change is only assembler script target',newrunner==oldrunner.replace("'assemble':'assemble_records_v4.py'","'assemble':'assemble_records_v5.py'"))
reject('missing qualification',lambda:qualify(raw,rawref,None,qref))
reject('stale qualification pin',lambda:qualify(raw,rawref,q,dict(qref,sha256='0'*64)))
reject('stale raw evaluation pin',lambda:qualify(raw,dict(rawref,sha256='0'*64),q,qref))
reject('mismatched partial display counts',lambda:qualify(raw,rawref,dict(q,useful_partials_by_policy=dict(counts,**{'typed-overlap':2})),qref))
reject('supporting engine relabeled as dispatcher',lambda:qualify(raw,rawref,dict(q,current_entrypoint_rule_union=25,current_entrypoint_interface_union=33),qref))
changed=deepcopy(q);changed['current_router_review']['sha256']='0'*64
reject('stale actual router evidence',lambda:qualify(raw,rawref,changed,qref))
reject('qualification permits altered raw arithmetic',lambda:qualify(raw,rawref,dict(q,evaluation_and_traces_unchanged=False),qref))
reject('qualification claims automatic promotion',lambda:qualify(raw,rawref,dict(q,automatic_promotions=1),qref))
reject('qualification claims training',lambda:qualify(raw,rawref,dict(q,training_effective_sample_size=1),qref))
changed=deepcopy(raw);changed['useful_partial_constructions']=dict(source=rawref,counts_by_policy=dict(counts,**{'typed-overlap':0}))
reject('existing display cannot override exact counts',lambda:qualify(changed,rawref,q,qref))
report=dict(schema='Theory391PublicationV5ProposalReview-v1',status='PASS',automatic_promotions=0,root_adoption_required=True,authority_writes=0,checks=checks,count=len(checks),implementation=pin(__file__),raw_evaluation=rawref,qualification=qref,proposed_assembler=pin(source),proposed_runner=pin(OUT/'proposed-publication-v5/run_publication_v5.py'),previous_assembler=pin('campaign-code/theory391/publication-prep/assemble_records_v4.py'),previous_runner=pin('campaign-code/theory391/publication-prep/run_publication_v4.py'),limitations=['The pure display boundary and exact minimal source diff were tested; root must run full publication preflight/plan before installation.','No raw arithmetic, traces, prior evidence or native rules were rewritten.'])
b=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();p=OUT/'publication-v5-proposal-review-v1.json';need(not p.exists()or p.read_bytes()==b,'Immutable review differs');p.write_bytes(b)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(p)),indent=2))
