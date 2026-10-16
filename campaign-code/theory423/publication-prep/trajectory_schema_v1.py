"""Read-only validation of the actual423 routing traces, not predecessor receipts."""
import copy,json,posixpath
from hashlib import sha256
from pathlib import PurePosixPath
from collections import Counter,defaultdict
D='campaign-code/theory423/'
def need(ok,why):
 if not ok:raise ValueError(why)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def canonical_path(p):
 need(type(p)is str and p and not PurePosixPath(p).is_absolute()and posixpath.normpath(p)==p and '..'not in PurePosixPath(p).parts,'Contained literal pin required');return p
def canonical_pin(r):return dict(path=canonical_path(r['path']),bytes=r['bytes'],sha256=r['sha256'])
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(canonical_path(x['path']))==canonical_pin(x),'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def compared_output(x,pin):return copy.deepcopy(x.get('output',x))
def validate(t,read,pin):
 zero(t,'trajectory');need(t['schema']=='Theory423TrajectoryEvaluation-v1','Actual423 evaluation schema')
 need(t['equal_cap']==dict(checker_calls=3,constructors=1)and t['default_changed']is False,'Actual equal finite cap and unchanged default')
 mapping=read(D+'runtime/publication-role-map-v1.json');mr=mapping['trajectory_manifest'];need(mr==pin(mr['path']),'Exact operative trajectory manifest');manifest=read(mr['path']);pin_tree(manifest,pin);need(read(manifest['evaluation']['path'])==t,'Exact operative evaluation role');ed=read(manifest['episodes']['path']);cd=read(manifest['canonical']['path']);search=read(ed['search']['path']);reg=read(search['registry']['path']);model=read(manifest['model_card']['path']);protocol=read(manifest['protocol']['path'])
 for x in (ed,cd,search,reg,model,protocol):zero(x,'current evidence');pin_tree(x,pin)
 need(model['training']is model['RL']is model['return_conditioning']is False and model['training_ESS']==0,'Training readiness boundary')
 need(protocol['checker_budget']==3 and protocol['constructor_budget']==1 and protocol['trained_model']is protocol['reinforcement']is protocol['return_conditioning']is False,'Current prospective caps/readiness')
 cards={r['id']:r for r in reg['records']};es=ed['episodes'];need(len(cards)==7 and len(es)==46 and len(cd['records'])==22,'Actual bounded experiment dimensions')
 groups=defaultdict(list);shared=set();partials=Counter();hostiles=0
 for i,e in enumerate(es):
  zero(e,'episode');need(e['id']=='episode-'+str(i)and e['campaign']==423 and e['root_adjudicated']is False,'Episode identity/advisory boundary')
  need(e['authority_after']=='advisory-routing-only'and e['additional_constructor_calls']==0,'Routing cannot rerun or promote')
  s=copy.deepcopy(e['initial_state']);need(s['checker_budget']==3 and s['constructor_budget']==1,'Episode initial cap')
  need(e['checker_calls']==len(e['steps'])<=3,'Actual episode cap')
  for n,step in enumerate(e['steps']):
   need(step['id']=='step'+str(n)and step['depends']==([]if n==0 else['step'+str(n-1)])and step['op']=='check-reviewed-contract','Finite sequential typed action DAG')
   need(digest(s)==step['before'],'Actual before-state hash');s['checker_budget']-=1;s['last_guard']=step['guard'];need(digest(s)==step['after'],'Actual after-state hash')
   g=step['guard'];need(type(g['accepted'])is bool,'Exact guard truth value')
   if g['accepted']:
    need(g['contract']in cards,'Accepted guard must name actual reviewed contract')
    c=cards[g['contract']]
    need(e['source_interface']==c['receiver'],'Accepted literal receiver differs')
    if e['case']=='local':need(e['target_interface']in c['outputs'],'Accepted requested output unavailable')
    else:need(e['case']=='partial'and e['target_interface']=='larger-original-interface'and c['missing'],'Partial must retain actual absent larger interface')
  accepted=any(x['guard']['accepted']for x in e['steps']);want='useful-partial'if e['case']=='partial'and accepted else'validated-local-route'if accepted else'bounded-abstention';need(e['terminal']==want,'Actual terminal differs')
  if e['case']=='hostile':need(not accepted and e['actual_checked_output']is None,'Changed receiver must abstain');hostiles+=1
  if e['terminal']=='useful-partial':partials[e['policy']]+=1
  if e['actual_checked_output']is not None:
   ref=e['actual_checked_output'];need(ref==pin(ref['path']),'Changed shared checked output');out=read(ref['path']);zero(out,'checked output');need(out['status']=='CHECKED-INSTANCE'and out['native_composable']is False,'Shared receipt authority');shared.add(ref['sha256'])
  need(e['construction_ast']==[dict(id=s['id'],op=s['op'],depends=s['depends'])for s in e['steps']],'AST differs from trace')
  groups[(e['lineage'],e['case'],e['source_interface'],e['target_interface'])].append(i)
 need(len(groups)==22 and len(shared)==4 and hostiles==7 and sum(partials.values())==7,'Canonical shared/hostile/partial counts')
 for r in cd['records']:
  key=(r['lineage'],r['case'],r['source'],r['target']);need(r['episode_indices']==groups.pop(key),'Canonical grouping differs');need(r['terminal_by_policy']=={es[i]['policy']:es[i]['terminal']for i in r['episode_indices']},'Canonical policy terminal differs')
 need(not groups and cd['raw_records']==46 and cd['canonical_records']==22 and cd['training_rows']==0 and cd['mathematical_families']==7 and cd['unavailable_original_marking_control']==1,'Canonical counts and no-training boundary')
 metrics={}
 for r in search['results']:
  q=r['question']
  for policy,z in r['policies'].items():
   m=metrics.setdefault(policy,dict(checker_calls=0,displayed=0,family_occurrences=0,questions=0,useful_questions=0));need(z['checker_calls']==len(z['checks'])<=3 and len(z['display'])<=5,'Search finite caps');m['checker_calls']+=len(z['checks']);m['displayed']+=len(z['display']);m['family_occurrences']+=sum(x['accepted']for x in z['checks']);m['questions']+=1;m['useful_questions']+=any(x['accepted']for x in z['checks'])
 need(metrics==search['metrics']==t['search_metrics'],'Exact search metrics differ')
 need(t['hostile_receiver_abstentions']==t['hostile_receiver_cases']==hostiles and t['useful_partials']==sum(partials.values())and t['full_original_target_completions']==0,'Scope counts differ')
 need(len(t['whole_lineage_holdouts'])==7 and all(x['trained_on_lineage']is False and x['parameters_fitted']==0 for x in t['whole_lineage_holdouts']),'Whole-lineage evaluation is not training')
 need(t['temporal_holdout']==dict(producers_campaign=423,predecessor_campaign=422,training_rows=0,author_informed=True,generalization_claim=False)and t['leakage_audit']['training_ESS']==0,'Temporal/leakage authority boundary')
 return dict(status='PASS',executed_mathematical_families=7,canonical_records=22,raw_episodes=46,independent_lineages=7,training_effective_sample_size=0,useful_partials_by_policy=dict(partials),shared_existing_execution_receipts=4,new_constructor_calls_by_trajectory=0,search_metrics=metrics,automatic_promotions=0)
