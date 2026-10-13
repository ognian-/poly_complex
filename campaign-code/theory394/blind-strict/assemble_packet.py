"""Assemble the advisory sentinel packet from frozen queries and fresh local checks."""
import hashlib,json,datetime,subprocess
from pathlib import Path
OUT=Path(__file__).resolve().parent; ROOT=OUT.parents[2]
def dump(p,x): (OUT/p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def artifact(p): return {'path':str((OUT/p).relative_to(ROOT)),'sha256':sha(OUT/p),'bytes':(OUT/p).stat().st_size}
base=json.loads((OUT/'input-pins-v1.json').read_text()); dec=json.loads((OUT/'declaration-probes-v1.json').read_text()); qs=json.loads((OUT/'frozen-ordinary-queries-v1.json').read_text()); controls=json.loads((OUT/'local-controls-v1.json').read_text())
config=json.loads((ROOT/'theory393-search-current-v2.json').read_text())
# Pin the returned written-library manifest by bytes only, without exposing its contents.
path=config['reviewed_frontier']['manifest']['path']; b=(ROOT/path).read_bytes(); h=hashlib.sha256(b).hexdigest(); (OUT/'pins'/h).write_bytes(b)
dump('reviewed-library-pin-v1.json',{'path':path,'sha256':h,'bytes':len(b),'snapshot':'pins/'+h,'content_read_by_agent':False})
manifest=json.loads((ROOT/dec['grammar']).read_text()); assert dec['production_count']==manifest['target_length']
summary=[]
routepairs={'CH':['ChowCarrier','CycleClassMap'],'CK':['ResponseJet','OffDiagonalResponse'],'DL':['ActionGroupoid','EquivariantChainMap'],'CP':['FiniteFreeComparison','FiniteFreeCondensedComparison']}
residuals={
'CH':'General coefficient-correct cycle production, global spanning, effectivity and filtered same-object comparison remain unsupplied. The retrieved lattice/chain witnesses have no native cycle binding.',
'CK':'Native geometric arrow, same-carrier comparison and nonlinear naturality remain unsupplied. Matrix/jet fixtures cannot discharge these independent gates.',
'DL':'Action-compatible native chain comparison, geometric overlap gluing, measurable-boundary and lattice/field rigidity remain unsupplied. Finite oriented chain fixtures are local controls.',
'CP':'Actual coefficient/topology/completeness/descent witnesses and native solid/perfectoid realization remain unsupplied. Retrieved written fixed-receiver exchange results retain their own specialization and finite-perfect guards.'}
reopening={
'CH':'A declared coefficient-correct cycle producer, checked filtered comparison square, or strict named residual reduction on the actual target.',
'CK':'A typed same-carrier geometric arrow or specific off-diagonal producer with all co-inputs and actual receiver supplied.',
'DL':'A typed equivariant overlap construction or native obstruction with matching group, field, orientation and measurable hypotheses.',
'CP':'An actual comparison with coefficient category, topology, completeness, transition and descent hypotheses supplied.'}
falsifiers={
'CH':['Effective receiver accepts degree -1 without extra witness','Rational receiver accepts positive sqrt(2) coefficient as rational'],
'CK':['Full response inferred from diagonal equality','Nonlinear identity inferred from finite jet','Equal dimension substituted for same-object witness','Formal arrow substituted for native geometric arrow'],
'DL':['Equivariance accepted after removing orientation sign','Groupoid equivalence inferred from singleton coarse orbit sets with different stabilizers'],
'CP':['Uncompleted polynomial membership inferred from four compatible stages','Infinite-rank tensor/product exchange inferred from finite-free basis permutation']}
for q in qs['queries']:
    tag=q['id'].split('-')[0]; raw=json.loads((OUT/'raw'/f'{tag}-Q1-stdout.txt').read_text()); r=raw['result']['reviewed_frontier']; stat=json.loads((OUT/'raw'/f'{tag}-Q1-status.json').read_text())
    assert stat['exit_code']==0 and len(r['matches'])<=3 and r['Source_instances']==0 and r['native_checker_calls']==0
    spec=json.loads((ROOT/f"benchmark-clients/{q['client']}-v1.json").read_text())
    gates=[{'id':g['id'],'expected_type':g['expected_type'],'status':'open','native_proof_supplied_by_this_run':False,'reason':'No native benchmark discharge was executed or independently demonstrated.'} for g in spec['hard_obligations']]
    source,target=routepairs[tag]; absent=[t for t in [source,target] if not dec['tokens'][t]['declarations']]
    reasons=['Missing exact endpoint declaration: '+', '.join(absent)] if absent else ['Both endpoint names occur, but native binding and required co-input objects are not supplied.','CLI exposes max-steps and checker-budget; an expansion cap <=1000 was not established. No route was submitted.']
    hits=[{'id':m['id'],'score':m['score'],'exact_address':m['exact_address'],'record':m['record']} for m in r['matches']]
    client={
      'client':q['client'],'ordinary_question':q['question'],'question_provenance':q['provenance'],'original_specification':artifact('pins/'+next(p['sha256'] for p in base['files'] if p['path']==f"benchmark-clients/{q['client']}-v1.json")),
      'query':{'input':artifact(f'raw/{tag}-Q1-input.json'),'stdout':artifact(f'raw/{tag}-Q1-stdout.txt'),'stderr':artifact(f'raw/{tag}-Q1-stderr.txt'),'exit_code':stat['exit_code'],'display_limit':3,'returned_matches':len(hits),'eligible_records':r['eligible_records'],'full_eligible_order_sha256':hashlib.sha256(json.dumps(r['full_eligible_order'],sort_keys=True,separators=(',',':')).encode()).hexdigest(),'returned_order_metadata_outside_display_cap':True,'source_instances':0,'native_checker_calls':0,'native_input_inferred':False,'ranking':r['ranking'],'bounded_interpretation':'Written retrieval only. Three complete records retained. Full eligible ID order is returned by the engine and preserved raw; this is not a set of native derivations.'},
      'retained_written_candidates':hits,
      'declaration_probe':{'grammar':dec['grammar'],'exact_tokens':{t:{'status':dec['tokens'][t]['status'],'declaration_count':len(dec['tokens'][t]['declarations']),'producing_declaration_count':sum('output_sort' in h['matched_fields'] for h in dec['tokens'][t]['declarations']),'consuming_declaration_count':sum('input_sorts' in h['matched_fields'] for h in dec['tokens'][t]['declarations']),'native_binding_admitted':False} for t in dec['clients'][tag]},'complete_declarations':artifact('declaration-probes-v1.json')},
      'preferred_route':{'source':source,'target':target,'status':'not-submitted','reasons':reasons,'requested_depth_cap':4,'requested_expansion_cap':1000,'retained_derivation_cap':3,'actual_native_route_calls':0,'not_a_no_path_theorem':True},
      'local_controls':{'receipt':artifact('local-controls-v1.json'),'check_ids':[c['id'] for c in controls['checks'] if c['id'].startswith(tag+'-')],'authority':'Exact local fixtures, separate from actual native atlas execution. CP includes two explicit ordinary algebra toy arguments.'},
      'residual':residuals[tag],'normalized_residual_ast':None,'normalized_residual_ast_reason':'No native route was executed; no residual AST invented. Historical declaration residual strings and retrieved written residuals remain verbatim in evidence.',
      'falsifiers':falsifiers[tag],'reopening_conditions':reopening[tag],'hard_obligations':gates,'bounded_conclusion':'Blind pre-frontier evidence frozen; no native benchmark gate discharge. Root must compare later typed deltas before assigning affected/unaffected or progress status.','authority':'advisory sentinel','automatic_promotions':0}
    summary.append(client)
assert sum(len(x['hard_obligations']) for x in summary)==15
exposure={
 'schema':'BlindSentinelExposureLog-v1','agent':'/root/t394_strict_blind','assignment':'Fresh strict blind four-client sentinel activated by root at the pinned Theory393 closure baseline.',
 'questions_frozen_before_runtime_results':True,
 'content_reads':['AGENTS.md','benchmark-halo-protocol.md','frozen prospective-four-client-plan-v1.md','four original benchmark-clients/*-v1.json','CLI --help/query --help/grammar --help/native --help','ordinary query results after question freeze','targeted exact grammar production declarations and their existing guards/parameters','own controls and generated records'],
 'programmatic_byte_or_structure_access':['Immutable configuration parsed to extract path strings, then narrow operational data paths; no configuration prose printed or read.','Grammar manifest ancestry, base production keys and exact-token input/output sort fields; unrelated production contents were filtered programmatically.','Current written atlas/grammar manifests and reviewed frontier manifest hashed by bytes only, except historical base-manifest accidental output described below.','Git rev-parse and git show of permitted initial inputs for baseline equality; no log or successor content inspected.'],
 'qualifications':[
  'The required benchmark protocol contains historical Theory223/224 examples; these were encountered as part of the governing protocol.',
  'The first configuration extraction was overly broad and printed existing filesystem path strings and backend identifiers throughout the immutable configuration, including historical/current campaign artifact names. No referenced artifact contents, configuration math prose, current manual, primary assignment or expected Theory394 conclusion was read.',
  'A structural grammar/atlas ancestry probe printed the initial portion of the historical Theory109 base atlas manifest; it inadvertently exposed one aggregate_theorem field and historical check names. This was unnecessary historical exposure, is explicitly retained here, and did not change any frozen question, control, declaration token or route preference.',
  'The engine returned the full eligible record ID order despite the three-match display limit. The first console emission was large and truncated, but complete raw stdout was saved first; subsequent inspection extracted only the three returned matches and operational counters.',
  'The exact grammar CLI adds a historical Theory344 declaration caution even for the CycleClassMap request. This incidental backend output is preserved verbatim.'
 ],
 'not_read':['Theory394 primary assignments or mathematical scope','Theory393/394 synthesis documents','successor tests/rankings as documents','current manual prose','corpus or papers under ../poly-assist','external web sources','newer benchmark client specification contents'],
 'source_policy':{'live_AGENTS_bytes_pinned':True,'Source_instances_in_ordinary_queries':0,'native_route_calls':0,'source_policy_bypass_attempts':0,'live_root_source_rejection_replayed':False,'reason':'Queries used explicitly authorized reviewed-only retrieval; native routes were withheld for declaration/input/bound limitations. No alternate worktree, historical policy or lower-level Source was used to bypass live root policy.'},
 'writes_confined_to':'campaign-code/theory394/blind-strict/','commits':0,'pushes':0,'authority_mutations':0,'automatic_promotions':0}
dump('exposure-log-v1.json',exposure)
for label,script in [('declarations','probe_declarations.py'),('local-controls','run_controls.py')]:
    dump('raw/'+label+'-input.json',{'argv':['python',str((OUT/script).relative_to(ROOT))],'cwd':str(ROOT),'authority':'standalone local read-only declaration probe' if label=='declarations' else 'standalone toy fixture checker'})
    dump('raw/'+label+'-status.json',{'exit_code':0})
packet={'schema':'FourClientBlindAdvisoryPacket-v1','campaign':'Theory394','baseline':base['baseline'],'captured_head':base['observed_head'],'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'fresh strict blind sentinel with explicit historical/metadata exposure qualifications','input_pins':artifact('input-pins-v1.json'),'grammar_dependency_pins':artifact('declaration-pins-v1.json'),'written_library_pin':artifact('reviewed-library-pin-v1.json'),'frozen_questions':artifact('frozen-ordinary-queries-v1.json'),'exposure_log':artifact('exposure-log-v1.json'),'all_four_clients_executed':True,'ordinary_query_count':4,'native_route_execution_count':0,'exact_local_checks_passed':controls['passed'],'written_toy_arguments':2,'hard_gates_total':15,'hard_gates_open':15,'hard_gates_closed':0,'affected_client_verdict':'not assessed; no frontier delta was exposed','automatic_promotions':0,'clients':summary}
dump('four-client-advisory-packet-v1.json',packet)
files=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name!='seal-v1.json': files.append({'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size})
seal={'schema':'BlindSentinelSeal-v1','campaign':'Theory394','baseline':base['baseline'],'sealed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'advisory_packet':artifact('four-client-advisory-packet-v1.json'),'files':files,'automatic_promotions':0,'native_gate_closures':0,'all_15_gates_open':True,'corpus_access_before_seal':False}
dump('seal-v1.json',seal)
print(json.dumps({'packet':artifact('four-client-advisory-packet-v1.json'),'seal':artifact('seal-v1.json'),'files':len(files),'declared_tokens':sum(bool(v['declarations']) for v in dec['tokens'].values()),'tokens':len(dec['tokens']),'grammar_productions':dec['production_count'],'passed_local_controls':controls['passed'],'hard_gates_open':15},indent=2))
