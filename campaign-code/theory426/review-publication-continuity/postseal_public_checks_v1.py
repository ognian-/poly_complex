"""New actual public frontend checks after immutable publication installation."""
import concurrent.futures,hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[3];D=pathlib.Path(__file__).resolve().parent;O=D/'public-stage-v1';O.mkdir(exist_ok=True)
def pin(path):
 path=pathlib.Path(path);path=path if path.is_absolute()else R/path;b=path.read_bytes();return dict(path=str(path.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(path):return json.loads((R/path).read_text())
CFG='theory426-search-current-v1.json';MAN='theory426-search-manual-v1.md';cfg=read(CFG);before_alias=pin('search-current.json')
ids=['t426-geometry-as3','t425-geometry-15','t426-root-prym-periods','t426-integral-cable','t426-analytic-pd','t426-geometry-conic']
def call(rid):
 command=[sys.executable,'-B','apoly/reviewed_frontier_qualified_426.py','--config',CFG,'query',rid,'--limit','1'];r=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=120)
 (O/(rid+'.json')).write_text(r.stdout);(O/(rid+'.stderr')).write_text(r.stderr);assert r.returncode==0,(rid,r.returncode,r.stderr)
 j=json.loads(r.stdout);return rid,j,dict(command=command,exit_code=r.returncode,output=pin(O/(rid+'.json')),stderr=pin(O/(rid+'.stderr')))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:responses=list(ex.map(call,ids))
print('TOPLEVEL',[(rid,list(j))for rid,j,c in responses])
records=read('atlas-deltas/theory426/reviewed-records-v1.json');selected=read('campaign-code/theory426/root/selected-records-input-v2.json');assert records['records']==selected['records']
assert records['mathematical_results']==31 and records['pending_questions']==1 and len(records['records'])==32
q=read(cfg['reviewed_frontier']['current_receiver_qualifications']['path']);qi={r['record_id']:r for r in q['qualifications']};assert len(qi)==846
assert cfg['reviewed_frontier']['current_receiver_qualifications']==pin('campaign-code/theory426/root/reviewed-record-receiver-qualifications-v4.json')
prev=read('theory425-search-current-v3.json');assert cfg['data']==prev['data'] and cfg['runtime_revision']==prev['runtime_revision'] and cfg['entrypoint']==prev['entrypoint']
rows=[]
for rid,j,receipt in responses:
 def found(x):
  if isinstance(x,dict):
   if x.get('id')==rid and 'statement'in x:return x
   for v in x.values():
    r=found(v)
    if r is not None:return r
  elif isinstance(x,list):
   for v in x:
    r=found(v)
    if r is not None:return r
  return None
 row=found(j);assert row is not None,(rid,j)
 qual=qi[rid];assert row['actual_receiver']==qual['current_actual_receiver'] and row['statement']==qual['current_statement'] and row['guards']==qual['current_guards'],rid
 assert row.get('semantic_executable')is False and row.get('automatic_promotions')==0
 if rid=='t426-analytic-pd':assert 'Distinct choices need not give distinct classical filtered complexes' in row['statement']
 if rid=='t426-integral-cable':assert 'omitted-potential' in row['statement'] and any('dd* only'in g for g in row['guards'])
 if rid=='t426-geometry-conic':assert row['record_kind']=='pending-question' and row['construction_defined']is False
 if rid=='t425-geometry-15':
  assert 'historical_actual_receiver'in row
  assert any('current local companion-Koszul resolution includes' in g for g in row['guards'])
  assert not any('three opens still omit' in g or 'then construct V' in g or 'remain subject to root review' in g for g in row['guards'])
 rows.append(dict(record_id=rid,current_receiver= row['actual_receiver'],current_guard_count=len(row['guards']),original_receiver_not_inferred=True,record_kind=row.get('record_kind'),receipt=receipt))
def jsonlines(p):return [json.loads(s)for s in (R/p).read_text().splitlines()]
gram=jsonlines('atlas-deltas/theory426/grammar.jsonl');assert len(gram)==32
conic=next(r['payload']for r in gram if r['payload']['receiver_record_id']=='t426-geometry-conic');assert conic['output_sort']=='PendingWrittenQuestion390' and conic['semantic_executable']is False and conic['native_binding']is None
routes=jsonlines('atlas-deltas/theory426/atlas/proof_routes.jsonl');assert len(routes)==32
route=next(r['payload']for r in routes if r['payload']['id']=='t426-route-t426-geometry-conic');assert route['construction_defined']is False and route['semantic_executable']is False
nodes=jsonlines('atlas-deltas/theory426/atlas/nodes.jsonl');assert len(nodes)==32
assert next(r['payload']for r in nodes if r['payload']['id']=='t426-geometry-conic')['record_kind']=='pending-question'
pub=read('theory426-scoped-math-publication-v1.json');assert (pub['cumulative_reviewed_records'],pub['cumulative_scoped'],pub['cumulative_pending'])==(4031,3785,246)
assert pub['new_native_rules']==pub['new_native_interfaces']==0 and pub['new_checked_services']==11 and pub['total_checked_services']==325
assert pin('search-current.json')==before_alias
out=dict(schema='Theory426PostsealIndependentPublicReview-v1',status='PASS-WITH-EXPLICIT-GUARDS',current_configuration=pin(CFG),current_manual=pin(MAN),public_record_manifest=pin('atlas-deltas/theory426/reviewed-records-v1.json'),public_publication=pin('theory426-scoped-math-publication-v1.json'),qualifications=pin(cfg['reviewed_frontier']['current_receiver_qualifications']['path']),actual_public_query_calls=rows,scoped_results=31,pending_questions=1,reviewed_total=4031,scoped_total=3785,pending_total=246,conic_pending_grammar_and_no_constructor=True,all_native_data_and_runtime_unchanged=True,alias_before_and_after=before_alias,all11_service_execution_review='Separate root runtime reviewer task; not duplicated or inferred here.',canonical_closure_observed=False,authoritative_mutations=False,effort_increment=dict(unit='estimated active agent-minute equivalents',substantive=4,protected_source_implementation=0),automatic_promotions=0)
(D/'postseal-public-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],actual_calls=len(rows),review=pin(D/'postseal-public-review-v1.json')),indent=2))
