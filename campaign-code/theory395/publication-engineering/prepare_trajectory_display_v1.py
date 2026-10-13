"""Derive display-only candidates from sealed395 receipts; no public activation."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import ast,copy,json,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory395/';E=D+'publication-engineering/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def require(ok,m):
 if not ok:raise ValueError(m)
def write(p,j):
 b=(json.dumps(j,indent=2,sort_keys=True,allow_nan=False)+'\n').encode();path=R/p
 require(path.resolve().is_relative_to((R/E).resolve()),'Candidate output escapes engineering directory')
 require(not path.exists() or path.read_bytes()==b,'Immutable candidate changed: '+p)
 if not path.exists():path.write_bytes(b)
def check_refs(j):
 if isinstance(j,dict):
  if {'path','bytes','sha256'}<=j.keys():require(pin(j['path'])=={k:j[k]for k in ('path','bytes','sha256')},'Changed pin '+j['path'])
  for v in j.values():check_refs(v)
 elif isinstance(j,list):
  for v in j:check_refs(v)
rawpath=D+'review-runtime/trajectory/evaluation-v1.json';raw=read(rawpath);reviewpath=D+'review-runtime/review-v1.json';review=read(reviewpath)
require(raw['status']==review['status']=='PASS' and raw['automatic_promotions']==review['automatic_promotions']==0,'Runtime did not pass')
require(raw['training_performed'] is False and raw['learned_model_used'] is False,'Unexpected trained model')
previouspath='campaign-code/theory394/review-runtime/current-native-review-v1.json';previous=read(previouspath)
# These exact implementation/admission bytes are necessary inputs to publication,
# not another native mathematical execution or replay.
for key in ('current_runtime','native_implementation','native_admission'):check_refs(previous[key])
config=read('theory394-search-current-v1.json');revision=config['runtime_revision'];extension=config['native_composition_extension']
keys=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
counts={k:raw[{'local_supporting_engine_rules':'local_Euler_supporting_engine_rules','local_supporting_engine_interfaces':'local_Euler_supporting_engine_interfaces'}.get(k,k)]for k in keys}
require(all(type(v)is int and v>=0 for v in counts.values()),'Invalid counts')
require((revision['native_rules'],revision['native_interfaces'])==(counts['inherited_Source_rules'],counts['inherited_Source_interfaces']),'Changed Source count')
require((extension['current_entrypoint_rule_union'],extension['current_entrypoint_interface_union'])==(counts['current_entrypoint_rule_union'],counts['current_entrypoint_interface_union']),'Changed dispatcher count')
require(all(counts[k]==previous[k]for k in keys),'Changed native dependency needs review')
routerpath=E+'current-native-display-review-v1.json'
router=dict(schema='Theory395CurrentNativeBoundaryDisplayReview-v1',status='PASS',automatic_promotions=0,**counts,new_native_rules=0,new_native_interfaces=0,previous_review=pin(previouspath),current_runtime=previous['current_runtime'],native_implementation=previous['native_implementation'],native_admission=previous['native_admission'],configuration=pin('theory394-search-current-v1.json'),actual_native_calls=0,scope='Exact unchanged native dependency and explicit count check for serialization. This does not execute a native construction or admit the two candidate checked services.',fresh_runtime_review=pin(reviewpath))
write(routerpath,router)
scopetext='Raw395 reports Euler supporting engine25/33, inheritedSource427/439 and current dispatcher430/440 separately. Three useful-partial outcomes per policy are companion evaluations within two executed contract families, not six independent discoveries or admissible training samples. Derive display from actual outcomes; retain raw receipts and all holdout bounds.'
scopepath=E+'trajectory-evaluation-qualification-v1.json'
scope=dict(schema='Theory395TrajectoryRuntimeScopeQualification-v1',status='PASS',affected_field='explicit_runtime_counts_and_terminal_display',automatic_promotions=0,**counts,current_receiver_scope=scopetext,evaluation=pin(rawpath),frozen_arithmetic_or_traces_changed=False,native_api_review=pin(routerpath))
write(scopepath,scope)
terminal={k:dict(Counter(o['terminal_class']for o in v['outcomes']))for k,v in raw['policy_results'].items()}
require(all(set(v)<={'validated','useful-partial','invalid','bounded-no-path'}for v in terminal.values()),'Unknown terminal class')
qpath=E+'trajectory-publication-qualification-v1.json'
q=dict(schema='Theory395TrajectoryPublicationQualification-v1',status='PASS',automatic_promotions=0,**counts,raw_evaluation=pin(rawpath),scope_qualification=pin(scopepath),evaluation_and_traces_unchanged=True,training_effective_sample_size=0,terminal_classes_by_policy=terminal,useful_partials_by_policy={k:v.get('useful-partial',0)for k,v in terminal.items()},raw_field_qualification=scopetext)
write(qpath,q)
# Exercise only the display function, never import the publishing module body.
source=R/D/'publication-prep/assemble_records_v10.py';tree=ast.parse(source.read_text());names={'qualify_trajectory_display','qualify_trajectory_display_legacy'};nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in names];require(len(nodes)==2,'Missing display functions')
ctx=dict(require=require,pin=pin,read=read,check_refs=check_refs,raw_bytes=lambda p:(R/p).read_bytes());exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),ctx);f=ctx['qualify_trajectory_display'];rp=pin(rawpath);qr=pin(qpath);before=json.dumps(raw,sort_keys=True);out,meta=f(raw,rp,q,qr);require(json.dumps(raw,sort_keys=True)==before,'Raw evaluation mutated')
require(out['useful_partial_constructions']['counts_by_policy']=={'statement-idf':3,'typed-literal-overlap':3},'Wrong current partial count')
checks=[dict(name='Current explicit schema adapts without raw mutation',result='PASS')]
for label,edit in [
 ('wrong useful partial count',lambda t,x:x['useful_partials_by_policy'].__setitem__('statement-idf',4)),
 ('support count relabeled dispatcher',lambda t,x:t.__setitem__('local_Euler_supporting_engine_rules',430)),
 ('unadmitted native constructor',lambda t,x:t.__setitem__('new_native_rules',1)),
 ('hidden trained policy',lambda t,x:t.__setitem__('learned_model_used',True)),
 ('unknown qualification schema',lambda t,x:x.__setitem__('schema','Unchecked')),
 ('invented terminal class',lambda t,x:next(iter(t['policy_results'].values()))['outcomes'][0].__setitem__('terminal_class','proved-by-ranking')),
 ('ambiguous legacy union',lambda t,x:t.__setitem__('native_runtime_union',{'rules':430,'interfaces':440})),
 ('changed evaluation pin',lambda t,x:x['raw_evaluation'].__setitem__('bytes',0))]:
 t=copy.deepcopy(raw);x=copy.deepcopy(q);edit(t,x)
 try:f(t,rp,x,qr)
 except (ValueError,AssertionError,KeyError):checks.append(dict(name=label,result='REJECTED'))
 else:raise AssertionError(label)
write(E+'trajectory-display-adapter-validation-v1.json',dict(schema='Theory395TrajectoryDisplayAdapterValidation-v1',status='PASS',automatic_promotions=0,checks=checks,implementation=pin(str(source.relative_to(R))),script=pin(E+'prepare_trajectory_display_v1.py'),raw_unchanged=pin(rawpath)==rp,qualification=qr,mathematical_executions_replayed=0,root_adoption_required=True,required_publication_alias=D+'review-runtime/trajectory/publication-qualification-v1.json'))
print(json.dumps(dict(status='PASS',display_schema_checks=len(checks),authoritative_writes=0,root_adoption_required=True)))
