#!/usr/bin/env python3
"""Fresh blind prospective baseline; no campaign scope or corpus consultation."""
import concurrent.futures,datetime,hashlib,json,pathlib,subprocess,time
ROOT=pathlib.Path(__file__).resolve().parents[3]
OUT=pathlib.Path(__file__).resolve().parent
VIEW=ROOT.parent/'poly_complex-t405-blind-policy-view'
BASE='b41bc322153755a372445339cb88624c672f41e5'
def write(name,value):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n');return str(p.relative_to(ROOT))
def pin(p):
 p=ROOT/p;b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def run(name,argv):
 begin=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic()
 p=subprocess.run(argv,cwd=ROOT,text=True,capture_output=True,timeout=180)
 row={'id':name,'cwd':str(ROOT),'argv':argv,'started_utc':begin,'seconds':time.monotonic()-t,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
 write('commands/'+name+'.json',row)
 print(name,p.returncode,round(row['seconds'],2),flush=True)
 return row
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==BASE
config=json.loads((ROOT/'search-current.json').read_text());manifest=json.loads((ROOT/'benchmark-clients/manifest.json').read_text())
paths=['AGENTS.md','benchmark-halo-protocol.md','search-current.json','search-manual.md','theory404-search-current-v1.json','benchmark-clients/manifest.json','apoly/current_atlas_search_389.py','apoly/policy_bound_search_393.py','apoly/theory368_search.py','apoly/theory368_live_search_current.py','campaign-code/theory361/run-python.sh','theory368-search-revision-dependencies.json']+list(config['data'].values())+[config['current_written_atlas']['path'],config['current_written_grammar']['path'],config['reviewed_frontier']['manifest']['path']]+[x['path'] for x in manifest['clients']]
for p in ['search-current.json','search-manual.md','benchmark-clients/manifest.json']+[x['path'] for x in manifest['clients']]:
 q=OUT/'snapshots'/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((ROOT/p).read_bytes())
specs=[json.loads((ROOT/x['path']).read_text()) for x in manifest['clients']]
write('baseline-pins-v1.json',{'baseline_commit':BASE,'pins':[pin(p) for p in sorted(set(paths))],'policy_view':str(VIEW),'configuration':'theory404-search-current-v1.json','automatic_promotions':0,'blind_exclusions':['planning/after-theory404','Theory405 goal/scope/frontier','../poly-assist','source suggestions']})
write('empty-given-v1.json',[])
questions={
'classical-hodge':'CycleClassMap AlgebraicCycleFamily FilteredPeriodComparison rational same object effectivity',
'categorical-kahler':'OffDiagonalResponse GeometricMorphism SameObjectComparison NonlinearMomentCorrespondence',
'discrete-lie':'EquivariantChainMap MeasurableBoundaryMap GlobalBuildingMorphism RigidityRealization',
'condensed-perfectoid':'FiniteFreeCondensedComparison SolidBaseChange TensorLimitExchange PerfectoidRealization'}
probes=[]
for spec in specs:
 client=spec['client_id']
 for obligation in spec['hard_obligations']:
  probes.append((client+'--grammar--'+obligation['id'],['grammar','--output-sort',obligation['expected_type'],'--limit','4']))
 probes.append((client+'--interfaces-target',['interfaces','--output-sort',spec['target_interface'],'--given',str(OUT/'empty-given-v1.json'),'--limit','4']))
 probes.append((client+'--reviewed-near-match',['query',questions[client],'--reviewed-only','--limit','4']))
write('prospective-questions-v1.json',{'baseline_commit':BASE,'probes':[{'id':n,'search_argv':a} for n,a in probes],'bounds':{'grammar_output_exact':True,'grammar_result_limit':4,'interface_result_limit':4,'reviewed_query_limit':4,'catalogue':False,'raw_given':[],'max_subprocess_seconds':180,'checker_calls':0,'native_execution':False},'authority':'advisory typed declarations and interface discovery; no exhaustive route or impossibility claim','automatic_promotions':0})
run('policy-view-prepare',['python3','-B','apoly/policy_bound_search_393.py','prepare','--directory',str(VIEW),'--config','theory404-search-current-v1.json'])
base=['python3','-B','apoly/policy_bound_search_393.py','run','--directory',str(VIEW),'--']
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 futures=[pool.submit(run,name,base+args) for name,args in probes]
 results=[f.result() for f in futures]
write('command-index-v1.json',{'commands':[{'id':r['id'],'path':'commands/'+r['id']+'.json','returncode':r['returncode']} for r in results],'all_commands_completed':True,'automatic_promotions':0})
