"""Independent bounded opening review; never applies or promotes the opening."""
import copy,gzip,hashlib,importlib.util,json,sys
from pathlib import Path
P=Path('campaign-code/theory418/opening-continuity');E=Path('campaign-code/theory418/publication-engineering')
def read(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
sys.path.insert(0,str(E));from discussion_guards_v1 import validate_supplement
scope_ref=pin('planning/after-theory417/scope-v1.json');scope=read(scope_ref['path']);portfolio=read(scope['complete_current_inputs']['portfolio']['path']);view=read(scope['operative_view']['path'])
p='campaign-code/theory418/root/discussion-supplement-v1.json';s=read(p);proposal=read(P/'discussion-supplement-proposal-v1.json');checks=[];hostiles=[]
def check(name,condition):assert condition,name;checks.append(name)
def checked(ref):return pin(ref['path'])==ref
ids=validate_supplement(s,scope_ref,view,portfolio['tests'],checked)
check('five independent persistent IDs',len(ids)==5 and ids==sorted(r['persistent_question_id'] for r in proposal['commitments']))
check('all54 exact discussion consumers',sum(len(r['consumer_test_ordinals']) for r in s['commitments'])==54 and all(a['consumer_test_ordinals']==b['consumer_test_ordinals'] for a,b in zip(s['commitments'],proposal['commitments'])))
check('zero duplicate historical parents facets contexts',all(s[k]==0 for k in ['added_parent_count','added_literal_binding_count','added_historical_context_count']))
check('all referenced bindings remain pending',all([r['commitment_id'],r['facet_id']] in view['operative_pairs'] for q in s['commitments'] for r in q['parent_bindings']))
check('all exact source references preserved',all(a['source_refs']==b['source_refs'] for a,b in zip(s['commitments'],proposal['commitments'])))
check('all success predicates and guards preserved',all(a['success_predicate']==b['success_predicate'] and a['guards']==b['guards'] for a,b in zip(s['commitments'],proposal['commitments'])))
check('all54 consumer pairs unique',len({(q['persistent_question_id'],n) for q in s['commitments'] for n in q['consumer_test_ordinals']})==54)
check('octic premise restricted to rational22 sector', 'rational (2,2) classes in the rank24 sector' in s['commitments'][2]['question'])
check('sustained octic equations and true target class required', all(w in s['commitments'][2]['success_predicate'] for w in ['divisor equations','degree64','exceptional corrections','saturated proper-image ideals','marked cohomology class']))
check('Picard0 Brauer and finite-jet guards explicit',any('Brauer' in g for g in s['commitments'][3]['guards']) and any('finite-order' in g.lower() for g in s['commitments'][2]['guards']))
for label,mut in [
 ('root authority removed',lambda x:x.update(root_adjudicated=False)),
 ('unknown literal parent',lambda x:x['commitments'][0]['parent_bindings'][0].update(commitment_id='invented-parent')),
 ('missing consumer list',lambda x:x['commitments'][2].update(consumer_test_ordinals=[])),
 ('duplicate consumer',lambda x:x['commitments'][2]['consumer_test_ordinals'].append(77)),
 ('out of range consumer',lambda x:x['commitments'][2].update(consumer_test_ordinals=[90])),
 ('boolean ordinal',lambda x:x['commitments'][2].update(consumer_test_ordinals=[True])),
 ('duplicate persistent ID',lambda x:x['commitments'][1].update(persistent_question_id=x['commitments'][0]['persistent_question_id'])),
 ('changed source pin',lambda x:x['commitments'][2]['source_refs'][0].update(sha256='0'*64)),
 ('no guards',lambda x:x['commitments'][2].update(guards=[])),
 ('changed predecessor',lambda x:x['predecessor_scope'].update(sha256='0'*64)),
 ('automatic promotion',lambda x:x.update(automatic_promotions=1))]:
 q=copy.deepcopy(s);mut(q)
 try:validate_supplement(q,scope_ref,view,portfolio['tests'],checked)
 except (ValueError,AssertionError,KeyError,TypeError):hostiles.append(label)
 else:raise AssertionError('Accepted hostile '+label)
inv=read(P/'inventory-v1.json');cap=read(E/'predecessor-input-pins-v1.json');c=cap['reconstructed_counts'];i=inv['counts']
for key,other in [('tests','tests'),('pending_bindings','pending_bindings'),('completed_bindings','completed_bindings'),('pending_facets','pending_facets'),('parents','pending_parents'),('historical_contexts','historical_contexts'),('active_contexts','pending_contexts'),('completed_contexts','completed_contexts'),('discovery_identities','discovery_ids'),('discovery_consumers','discovery_consumers'),('source_identities','source_ids'),('source_consumers','source_consumers')]:check('independent count '+key,c[key]==i[other])
source=read(E/'prepare_opening_scope_v2.py') if False else (E/'prepare_opening_scope_v2.py').read_text()
check('opening deep copies all original tests with source only',"{k:v for k,v in t.items() if k != 'source'} == original['tests'][i]" in source)
check('opening resolves exact historical questions and contexts unchanged','assert resolve_questions(scope) == questions_before' in source and "context_inventory(scope)['contexts'] == contexts_before['contexts']" in source)
check('new goal five campaign declaration','authorized_campaigns=[418,419,420,421,422], requested_campaign_count=5, campaign_index=1' in source)
check('discussion persistent successor rule retained','discussion_successor_requirement=' in source and 'mandatory_discussion_question_ids=' in source)
check('fresh batch completion list reset','completed_campaigns_in_batch=[]' in source)
check('opening cap strict decimal100MB', 'assert len(new) < 100_000_000' in source)
check('root applies only after exact ledger prefix validation','validate_registration(registration' in source and "assert live_ledger in (ledger, new)" in source)
review={'schema':'Theory418IndependentOpeningContinuityReview-v1','status':'PASS-BOUNDED-PREPARATION','root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'mathematical_execution_credit':0,'source_execution_credit':0,'actual_opening_executed':False,'actual_root_supplement':pin(p),'independent_inventory':pin(P/'inventory-v1.json'),'prepared_engineering_files':[pin(x) for x in sorted(E.glob('*.py'))],'positive_checks':checks,'hostile_checks':hostiles,'actual_historical_tests':89,'discussion_questions':5,'discussion_consumers':54,'scope':'Read exact preparation code, actual predecessor/source/test/discovery records and root discussion input. Pure guard controls verify rejection; no root publication or ledger write occurs here. Full root opening preview/apply remains a separate root operation.','findings_resolved':['Use final417 successor portfolio rather than historical scope counts/current_execution_test_portfolio.','Use992 current source consumers rather than766 historical static source-array consumers.','Reset completed_campaigns_in_batch at new five-campaign opening while retaining prior batch history.'],'remaining_requirement':'Compare actual frozen opening after root application; successor closure must preserve or literally discharge all five persistent question IDs and54 initial consumer pairs, while adding new findings.'}
put(P/'opening-preparation-review-v1.json',review);print(json.dumps({'status':review['status'],'positive':len(checks),'hostile':len(hostiles),'review':pin(P/'opening-preparation-review-v1.json')}))
