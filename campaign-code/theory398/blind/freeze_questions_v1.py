from pathlib import Path
from hashlib import sha256
import json,subprocess,datetime
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def pin(path):
 p=ROOT/path;b=p.read_bytes();return {'path':path,'bytes':len(b),'sha256':sha256(b).hexdigest()}
def put(name,value):
 p=OUT/name
 if p.exists(): raise RuntimeError('Refusing to overwrite '+str(p))
 p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
assert head=='0f3e1daa15214499ab035429fdff42a5cb833adc'
config=json.loads((ROOT/'search-current.json').read_text())
assert config==json.loads((ROOT/'theory397-search-current-v1.json').read_text())
registry=json.loads((ROOT/'benchmark-clients/manifest.json').read_text())
queries={
 'classical-hodge':'cycle class Chow rational Hodge filtered period comparison',
 'categorical-kahler':'off diagonal response native geometric morphism same object nonlinear moment',
 'discrete-lie':'equivariant chain map measurable boundary building apartment globalization rigidity',
 'condensed-perfectoid':'finite free condensed comparison solid base change tensor limit exchange perfectoid'
}
clients=[]
for row in registry['clients']:
 d=json.loads((ROOT/row['path']).read_text())
 assert d['digest']==row['digest'] and d['spec_version']==31
 clients.append({'client_id':d['client_id'],'spec':pin(row['path']),'spec_internal_digest':d['digest'],
 'question':'Does the pinned current backend expose a guarded construction meeting any exact hard-obligation discharge test on the declared receiver?',
 'query':queries[d['client_id']], 'hard_obligations':d['hard_obligations'],'expected_output_sorts':[r['expected_type'] for r in d['hard_obligations']],
 'type_guards':d['type_guards'],'hostile_controls':d['hostile_controls'],'forbidden_relaxations':d['forbidden_relaxations'],
 'normalized_residuals_before':d['normalized_residuals'],
 'deep_attack_triggers':['Returned construction has a concrete output with a named expected type and all receiver guards.','Returned obstruction explicitly sharpens a named discharge test.','A new construction supplies a missing input after local verification; lexical similarity never triggers.'],
 'reopening_condition':d['reopening_policy']})
paths=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json','theory397-search-current-v1.json','benchmark-clients/manifest.json',
'apoly/current_atlas_search_389.py','apoly/theory368_search.py','apoly/reviewed_frontier_qualified.py','apoly/theory253_global_index.py','campaign-code/theory361/run-python.sh',
'campaign-code/theory395-398/engineering/captures-v1/theory398/predecessor-final-verification-v1.json','campaign-code/theory395-398/engineering/captures-v1/theory398/predecessor-pointer-v1.json']
paths+=list(config['data'].values())+[config['current_written_atlas']['path'],config['current_written_grammar']['path'],config['reviewed_frontier']['manifest']['path'],config['checked_source_services']['manifest']['path']]
for row in registry['clients']:paths.append(row['path'])
q={'schema':'Theory398BlindSentinelQuestions-v1','campaign':398,'role':'fresh-blind-benchmark-sentinel','frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'repository_commit':head,
'baseline_pins':[pin(p) for p in dict.fromkeys(paths)],'actual_entrypoint':config['entrypoint'],'configuration':'theory397-search-current-v1.json','backend':config['backend'],'engine_data':config['data'],
'current_written_atlas':config['current_written_atlas'],'current_written_grammar':config['current_written_grammar'],'clients':clients,
'probe_plan':{'per_client_reviewed_queries':1,'per_obligation_exact_grammar_queries':1,'reviewed_query_limit':4,'grammar_query_limit':4,'cpu_seconds_per_process':12,'wall_seconds_per_process':25,'native_checker_budget':0,'native_checker_calls':0,'max_native_steps':0,'raw_receiver_inputs':[],
'visible_slice':'Pinned current qualified reviewed atlas and exact declarations of configured Source grammar; corpus and campaign398 results excluded.',
'native_boundary':'No supplied raw benchmark witness or independently reviewed native goal. Queries expose candidates/declarations only; no runtime construction or no-path claim.'},
'blindness':{'campaign398_scope_read':False,'campaign398_expected_results_read':False,'corpus_access':False,
'incidental_manual_exposure':['Required search-manual.md contains Theory397 frontiers, current services and historical command examples.','Required benchmark-halo-protocol.md contains Theory224 examples.','Current configuration contains literature routing metadata, but no corpus files or source suggestions were pursued.','Predecessor pointer contains names/digests of successor scope artifacts; none were opened.'],
'question_derivation':'All four query strings and all 15 exact output sorts derive only from standing client specifications; no manual example is queried.'},
'authority':'advisory-only','automatic_promotions':0,'non_claims':['No benchmark gate discharge.','No absence or no-path inference from ranked retrieval or exact declaration absence.','No native construction inferred from a written record or historical executable flag.']}
put('questions-v1.json',q)
put('questions-seal-v1.json',{'schema':'Theory398BlindQuestionSeal-v1','questions':pin(str((OUT/'questions-v1.json').relative_to(ROOT))),'repository_commit':head,'sealed_before_search':True,'automatic_promotions':0})
print(json.dumps({'questions':pin(str((OUT/'questions-v1.json').relative_to(ROOT))),'clients':len(clients),'obligations':sum(len(c['hard_obligations']) for c in clients)}))
