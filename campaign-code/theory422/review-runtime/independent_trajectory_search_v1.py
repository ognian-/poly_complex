from pathlib import Path
from hashlib import sha256
import json,sys,importlib.util,copy,ast,re
ROOT=Path.cwd();D=ROOT/'campaign-code/theory422';OUT=D/'review-runtime';checks=[]
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def check(n,c,**kw):checks.append(dict(name=n,passed=bool(c),**kw));assert c,n
es=read('campaign-code/theory422/trajectory/episodes-v1.json')['episodes'];cs=read('campaign-code/theory422/trajectory/canonical-trajectories-v1.json')['records'];ss=read('campaign-code/theory422/trajectory/state-reconstruction-v1.json')['states'];ev=read('campaign-code/theory422/trajectory/evaluation-v1.json');base=read('campaign-code/theory422/runtime/base-requests-v1.json')['changed']
check('30 actual episodes',len(es)==30);check('canonical indices partition episodes',sorted(i for c in cs for i in c['episode_indices'])==list(range(30)))
for idx,(e,states)in enumerate(zip(es,ss)):
 state=copy.deepcopy(states['initial_state']);expected_receiver=base[e['family']]['receiver'];calls=0
 check('Initial state '+str(idx),states['episode_index']==idx and state['receiver']==e['initial_state']['receiver']and state['goal']==e['initial_state']['goal'] and state['family']==e['family']and state['checker_budget']==2 and state['constructor_budget']==1)
 for j,(step,st)in enumerate(zip(e['steps'],states['states'])):
  check('Exact state continuity '+str((idx,j)),st['before']==state and digest(state)==step['state_before'])
  allowed=step['action']=='construct-local'and state['receiver']==expected_receiver
  check('Independently reconstructed guard '+str((idx,j)),step['guard_passed'] is allowed and step['checker_call']==j+1)
  if allowed:
   req=read(step['request']['path']);out=read(step['response']['path']);check('Constructor pins and receiver '+str((idx,j)),pin(step['request']['path'])==step['request'] and pin(step['response']['path'])==step['response']and req['parameters']['receiver']==expected_receiver and req['service']==e['family']and out['status']=='CHECKED-INSTANCE' and out['request_sha256']==digest(req)and not out['native_composable']);state['actual_output']=state['available_output'];calls+=1
  check('Exact state transition '+str((idx,j)),st['after']==state and digest(state)==step['state_after'])
 check('Episode budget and terminal '+str(idx),calls==e['constructor_calls']<=1 and len(e['steps'])==e['checker_calls']<=2 and e['terminal']==('bounded-no-path'if e['case']=='hostile'else'validated-local-instance'if e['case']=='valid'else'useful-partial'))
 if e['case']=='partial':check('Partial retains missing typed producer '+str(idx),state['goal']!=state['available_output']and e['remaining_producer']==state['missing_producer']and bool(e['remaining_producer']))
for c in cs:
 rows=[es[i]for i in c['episode_indices']];check('Independent canonical pair '+c['family']+c['case'],len(rows)==2 and len(set(r['policy']for r in rows))==2 and all((r['family'],r['case'],r['terminal'])==(c['family'],c['case'],c['terminal'])for r in rows))
check('Families and conservative lineages',len(set(e['family']for e in es))==5 and len(set(e['lineage']for e in es))==4)
for policy,m in ev['metrics'].items():
 rows=[r for r in es if r['policy']==policy];actual=dict(episodes=len(rows),checker_calls=sum(r['checker_calls']for r in rows),constructor_calls=sum(r['constructor_calls']for r in rows),local_success=sum(r['terminal']=='validated-local-instance'for r in rows),useful_partial=sum(r['terminal']=='useful-partial'for r in rows),hostile_abstention=sum(r['case']=='hostile'and r['constructor_calls']==0 for r in rows));check('Actual exact metrics '+policy,actual==m)
check('No training and explicit author informed disclosure',ev['leakage_audit']['training_rows']==0 and ev['temporal_holdout']['author_informed']and not ev['temporal_holdout']['independent_generalization_claim'] and not ev['learned_policy']and not ev['RL_enabled']and not ev['return_conditioning_enabled'])
# Extract pure parser function without rerunning/writing producer episodes.
node=next(n for n in ast.parse((D/'trajectory/evaluate_v1.py').read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='validate_ast');env={};exec(compile(ast.Module(body=[node],type_ignores=[]),'isolated-reviewed-parser','exec'),env)
for name,a,b in [('forward',[dict(id='a',op='construct-local',depends=['b']),dict(id='b',op='construct-local',depends=[])],2),('duplicate',[dict(id='a',op='construct-local',depends=[]),dict(id='a',op='construct-local',depends=[])],2),('float-budget',[dict(id='a',op='construct-local',depends=[])],2.0),('unknown-cast',[dict(id='a',op='prove-hodge',depends=[])],2)]:
 try:env['validate_ast'](a,b);rejected=False
 except ValueError:rejected=True
 check('Changed hostile DAG '+name,rejected)
# Actual pinned written backend, independently reconstruct all four rankings.
sys.path.insert(0,str(ROOT/'apoly'));from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
owner=QualifiedReviewedFrontier(read('theory421-search-current-v1.json'));rows=[owner.current_view(x)for x in owner._records];exp=read('campaign-code/theory422/runtime/search-experiment-v2.json');ranks=[]
terms=lambda x:set(re.findall('[a-z0-9]+',x.casefold()))
for q in exp['queries']:
 text=q['query'];t=terms(text);rr={}
 for focused,name in [(False,'current-full-row'),(True,'core-fields')]:
  scored=[]
  for row in rows:
   body=' '.join(str(row.get(k,''))for k in ['title','actual_receiver','statement','construction'])if focused else canonical(row).decode()
   overlap=t&terms(body);exact=text in [row['id'],*row['parents']]
   if exact or overlap:scored.append((-(1000*exact+len(overlap)),row['id'],row))
  scored.sort(key=lambda z:z[:2]);expected=q[name]['matches'];check('Independent rank '+name+' '+text,[r[1]for r in scored[:5]]==[r['id']for r in expected]);check('Full record guards preserved '+name+' '+text,all(sha256(canonical(a[2])).hexdigest()==b['record_sha256'] and sha256(canonical(a[2]['guards'])).hexdigest()==b['guards_sha256']for a,b in zip(scored[:5],expected)))
  rr[name]=[r[1]for r in scored[:5]]
 actual=owner.query(text,5);check('Actual backend ordering '+text,actual['full_eligible_order'][:5]==rr['current-full-row']);ranks.append(dict(query=text,rankings=rr))
owner.verify();owner.close()
# Stage namespace audit, only evaluate literal freeze path expressions.
collisions=[]
for p in (D/'publication-staging/helpers-v1').rglob('*.py'):
 tree=ast.parse(p.read_text())
 for n in ast.walk(tree):
  if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id=='freeze'and n.args:
   arg=n.args[0];path=None
   if isinstance(arg,ast.Constant)and isinstance(arg.value,str):path=arg.value
   elif isinstance(arg,ast.BinOp)and isinstance(arg.op,ast.Add)and isinstance(arg.left,ast.Name)and arg.left.id=='D'and isinstance(arg.right,ast.Constant):path='campaign-code/theory422/'+arg.right.value
   if path and (ROOT/path).exists():collisions.append(dict(helper=str(p.relative_to(ROOT)),line=n.lineno,path=path,current=pin(path)))
output=dict(schema='Theory422IndependentTrajectorySearchReview-v1',checks=checks,status='PASS-BOUNDED-DIAGNOSTICS-PUBLICATION-COLLISION-REQUIRES-REPAIR',search_rankings=ranks,literal_freeze_collisions=collisions,qualification='Historical v1 constructor episodes are authentic bounded diagnostics; future repaired public services need separate current evidence. Neither overlap nor author-built policy fixtures establish generalization.',automatic_promotions=0)
(OUT/'trajectory-search-checks-v1.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(checks=len(checks),passed=sum(c['passed']for c in checks),collisions=collisions),indent=2))
