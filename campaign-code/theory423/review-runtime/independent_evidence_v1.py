from pathlib import Path
from hashlib import sha256
import json,sys,copy,collections,subprocess,importlib.util
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;RT=R/'campaign-code/theory423/runtime';T=R/'campaign-code/theory423/trajectory'
def read(p):return json.loads(Path(p).read_text())
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,x):(D/name).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
seen={};errors=[];pointers=0
def walk(x):
 global pointers
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   key=(x['path'],x['bytes'],x['sha256'])
   if key not in seen:
    try:seen[key]=pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']}
    except Exception as e:seen[key]=False
    if not seen[key]:errors.append(dict(pin=x,error='pin drift or missing'))
  if 'json_pointer'in x and 'manifest'in x:
   try:
    v=read(R/x['manifest']['path'])
    for c in x['json_pointer'].split('/')[1:]:
     c=c.replace('~1','/').replace('~0','~');v=v[int(c)]if isinstance(v,list)else v[c]
    pointers+=1
   except Exception as e:errors.append(dict(error='pointer',reference=x,detail=str(e)))
  for y in x.values():walk(y)
 elif isinstance(x,list):
  for y in x:walk(y)
role=read(RT/'publication-role-map-v1.json');reg=read(RT/'proposed-service-registry-v1.json');old=read(R/'atlas-deltas/theory422/checked-source-services-v1.json');contracts=read(RT/'producer-contracts-v2.json');episodes=read(T/'episodes-v2.json')['episodes'];can=read(T/'canonical-trajectories-v2.json');ev=read(T/'evaluation-v2.json');exp=read(RT/'search-experiment-v2.json');cards={x['id']:x for x in contracts['records']}
for x in [role,read(RT/'advisory-v1.json'),contracts,read(RT/'conditioned-halo-v2.json'),read(T/'manifest-v2.json'),exp,*reg['services'][-5:]]:walk(x)
checks={}
checks['registry_303_prefix_byte_semantics_equal']=reg['services'][:303]==old['services']
checks['registry_308_unique']=len(reg['services'])==308 and len({x['id']for x in reg['services']})==308
checks['candidate_authority_pending']=reg['root_adjudicated']is False and reg['root_admission_pending']is True and reg['native_ports']==0
checks['new_rows_v4_exact_schema']=all(x['implementation']['path'].endswith('published_candidates_v4.py')and x['output_schema']=='Theory423PublishedCandidateResponse-v4'and x['automatic_promotions']==0 and x['native_source_port']is False for x in reg['services'][-5:])
state_count=0;groups={};errors_guard=[]
for i,e in enumerate(episodes):
 s=copy.deepcopy(e['initial_state']);steps=e['steps']
 assert s['checker_budget']==3 and s['constructor_budget']==1
 for n,st in enumerate(steps):
  assert st['before']==sha256(canon(s)).hexdigest();s['checker_budget']-=1;s['last_guard']=st['guard'];assert s['checker_budget']>=0;assert st['after']==sha256(canon(s)).hexdigest();state_count+=2
  assert st['depends']==([]if n==0 else['step'+str(n-1)])
  g=st['guard']
  if g.get('contract'):
   c=cards[g['contract']]
   if e['case']=='local':accepted=c['receiver']==e['source_interface']and e['target_interface']in c['outputs'];assert accepted==g['accepted']
   elif e['case']=='hostile':assert c['receiver']!=e['source_interface'] and not g['accepted']
   elif e['case']=='partial':assert c['receiver']==e['source_interface'] and e['target_interface']not in c['outputs'];assert g['accepted']==(n==1)
 assert e['checker_calls']==len(steps) and e['additional_constructor_calls']==0
 assert e['automatic_promotions']==0 and e['authority_after']=='advisory-routing-only'
 k=(e['lineage'],e['case'],e['source_interface'],e['target_interface']);groups.setdefault(k,[]).append(i)
 assert e['terminal']==('useful-partial'if e['case']=='partial'and any(x['guard']['accepted']for x in steps)else'validated-local-route'if any(x['guard'].get('accepted')for x in steps)else'bounded-abstention')
checks['46_episodes_22_groups']=len(episodes)==46 and len(groups)==22 and len(can['records'])==22
for row in can['records']:
 k=(row['lineage'],row['case'],row['source'],row['target']);assert groups[k]==row['episode_indices']
metrics={}
for policy in exp['metrics']:
 z=[q['policies'][policy]for q in exp['results']]
 metrics[policy]=dict(questions=len(z),useful_questions=sum(any(c['accepted']for c in q['checks'])for q in z),checker_calls=sum(len(q['checks'])for q in z),displayed=sum(len(q['display'])for q in z),family_occurrences=sum(sum(c['accepted']for c in q['checks'])for q in z))
 assert all(len(q['checks'])<=3 and len(q['display'])<=5 for q in z)
checks['metrics_reconstructed']=metrics==exp['metrics']==ev['search_metrics']
checks['7_hostile_7_partial']=sum(e['case']=='hostile'and e['terminal']=='bounded-abstention'for e in episodes)==7 and sum(e['case']=='partial'and e['terminal']=='useful-partial'for e in episodes)==7
checks['family_ess_upper_bound_7']=len({c['family']for c in cards.values()})==7 and can['source_family_ESS_upper_bound']==7
checks['no_training_or_generalization']=ev['temporal_holdout']['training_rows']==0 and ev['temporal_holdout']['author_informed']is True and ev['temporal_holdout']['generalization_claim']is False and ev['default_changed']is False
checks['all_four_no_gates']=len(read(RT/'conditioned-halo-v2.json')['clients'])==4 and all(x['hard_gates_discharged']==0 for x in read(RT/'conditioned-halo-v2.json')['clients'])
# Independent fault injection verifies operational exceptions remain nonmathematical.
sys.path.insert(0,str(RT));import published_candidates_v4 as w
original=w.execute;faults=[]
for kind in ['runtime','timeout']:
 def fail(*a):
  if kind=='runtime':raise RuntimeError('independent invalid child output injection')
  raise subprocess.TimeoutExpired(['independent-checker'],0.01)
 w.execute=fail;o=w.safe_execute('moment5',D/'unneeded.json');faults.append(dict(kind=kind,response=o));assert o['status']=='guard-rejected'and o['mathematical_obstruction']is False and o['reason_kind']=='bounded-operational-refusal'
w.execute=original
checks['pin_integrity']=not errors
put('independent-evidence-checks-v1.json',dict(schema='Theory423IndependentEvidenceReview-v1',checks=checks,all_passed=all(checks.values()),unique_pins_checked=len(seen),pointers_resolved=pointers,state_hashes_reconstructed=state_count,pin_errors=errors,reconstructed_metrics=metrics,operational_fault_injections=faults,limitations=['Temporal and whole-lineage labels describe zero-training informed comparisons, not independent statistical holdout generalization.','Seven contracts carry extra manual relevance annotation absent from the lexical baselines; unannotated rows are unresolved, not negative.','Checker count is equal cap 3, not equal expenditure; diverse search consumes seven calls versus twenty-one aliases.','No original target is completed and no mathematical theorem is promoted by runtime checks.'],role_map=pin(RT/'publication-role-map-v1.json'),automatic_promotions=0))
print(json.dumps(dict(all_passed=all(checks.values()),unique_pins=len(seen),pointers=pointers,state_hashes=state_count,errors=errors)))
