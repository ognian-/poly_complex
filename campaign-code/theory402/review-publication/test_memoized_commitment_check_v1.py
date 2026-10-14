"""Small original-main comparison fixtures; never walk the production ledger."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
import importlib.util,io,json,sys,tempfile
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('memoized_wrapper',O/'memoized_commitment_check_v1.py');w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
def need(ok,msg):
 if not ok:raise AssertionError(msg)
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(Path(p).relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(root,path,obj,raw=False):
 p=root/path;p.parent.mkdir(parents=True,exist_ok=True);b=obj if raw else(json.dumps(obj,sort_keys=True)+'\n').encode();p.write_bytes(b);return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def fixture(root):
 ev=write(root,'evidence.bin',b'small exact evidence\n',True)
 refs=[dict(ev,json_pointer='/ignored/'+str(i),bytes=999+i)for i in range(30)]
 register=dict(schema='ResearchCommitmentEvent-v1',sequence=1,event='register',automatic_promotions=0,commitment_id='q',question='Exact full original question',next_action='Continue original receiver',completion_test='Full original test',lines=['lane'],origin=refs,status='pending',dependencies=[],watch_lines=['lane'],watch_inputs=['producer'])
 attempt=dict(schema='ResearchCommitmentEvent-v1',sequence=2,event='attempt',automatic_promotions=0,commitment_id='q',outcome='partial',scope_id='executed',question_addressed=register['question'],result='Useful bounded result',evidence=refs,next_action='Preserve broader question',atlas_disposition={'status':'candidate'},revisit_triggers={'line':'lane'},changes=dict(lines=[],inputs=[],commitment_ids=[]))
 first=(json.dumps(register,sort_keys=True)+'\n').encode();raw=first+(json.dumps(attempt,sort_keys=True)+'\n').encode();write(root,w.load_checker().EVENTS,raw,True)
 def scope(count,prefix,sid):return dict(schema='ResearchCommitmentScope-v1',automatic_promotions=0,scope_id=sid,opening_event_count=count,opening_prefix=dict(bytes=len(prefix),sha256=sha256(prefix).hexdigest()),carried_commitment_ids=['q'],must_attempt_commitment_ids=['q'],execution_batches=[dict(commitment_ids=['q'])],primary_deliverable='searchable typed atlas')
 successor=write(root,'successor.json',scope(2,raw,'successor'))
 executed=scope(1,first,'executed');executed['closure_evidence']=dict(prospective_search=refs,source_mechanisms=refs,atlas_publication=refs,successor_scope=[successor]);write(root,'executed.json',executed)
 frozen=write(root,'frozen-prefix.jsonl',first,True);parent=write(root,'discovery-frontier/manifest-v1.json',dict(event_prefix=frozen,frozen_baseline_pins=[],baseline_commit='unused'))
 frontier=write(root,'discovery-frontier/manifest-v2.json',dict(parent_manifest=parent,pins=refs));doc=write(root,'scope.md',b'fixture scope\n',True);write(root,'research-frontier-current.json',dict(frontier_manifest=frontier,scope=doc,commitment_scope=successor))
 return register,attempt

def run(root,args,use_cache):
 module=w.load_checker();module.ROOT=root;cache=w.VerifiedRefCache(module)if use_cache else None
 if cache:module.check_ref=cache
 stdout=io.StringIO();stderr=io.StringIO();argv=sys.argv;sys.argv=[str(R/w.CHECKER),*args]
 result={}
 try:
  with redirect_stdout(stdout),redirect_stderr(stderr):
   try:module.main();result['exit']='success'
   except Exception as exc:result.update(exit='failure',exception_type=type(exc).__name__,exception_message=str(exc))
 finally:sys.argv=argv
 result.update(stdout=stdout.getvalue(),stderr=stderr.getvalue())
 if cache:result['cache']=cache.summary()
 return result
rows=[]
with tempfile.TemporaryDirectory(prefix='theory402-checker-fixture-')as folder:
 root=Path(folder);register,attempt=fixture(root)
 for args in [['list'],['validate'],['closure','--scope','executed.json']]:
  original=run(root,args,False);cached=run(root,args,True);without={k:v for k,v in cached.items()if k!='cache'};need(original==without,'Original output/outcome differs: '+str(args));need(original['exit']=='success','Valid fixture failed');need(cached['cache']['predicate_hits']>0,'Ignored-metadata variations did not share exact original predicate');rows.append(dict(command=args,original=original,cached=cached,exact_stdout_equal=True))
 # A meaningful scope/continuity failure remains an unchanged original failure.
 bad=json.loads((root/'executed.json').read_text());bad['must_attempt_commitment_ids']=[];write(root,'bad-scope.json',bad)
 for args in [['closure','--scope','bad-scope.json']]:
  original=run(root,args,False);cached=run(root,args,True);need(original=={k:v for k,v in cached.items()if k!='cache'},'Hostile scope failure differs');need(original['exit']=='failure','Hostile scope accepted');rows.append(dict(command=args,original=original,cached=cached,exact_failure_equal=True))
 # Local content corruption must reach the original hash rejection.
 (root/'evidence.bin').write_bytes(b'changed exact evidence\n')
 original=run(root,['validate'],False);cached=run(root,['validate'],True);need(original=={k:v for k,v in cached.items()if k!='cache'},'Hostile changed evidence failure differs');need(original['exit']=='failure','Changed evidence accepted');rows.append(dict(command=['validate-corrupted-evidence'],original=original,cached=cached,exact_failure_equal=True))
 # Metadata that the official checker ignores remains ignored, including a
 # JSON-legal surrogate escape; diagnostics must not change successful status.
 ev=write(root,'ordinary.bin',b'ok',True);module=w.load_checker();cache=w.VerifiedRefCache(module);module.check_ref=cache
 changed=dict(ev,bytes=-123,json_pointer='\ud800')
 original=w.load_checker();need(original.check_ref(root,changed)is None,'Original ignored metadata semantics changed');need(cache(root,changed)is None,'Cache changed ignored metadata semantics');need(cache(root,dict(changed,bytes=0))is None,'Cache byte metadata differs');json.dumps(cache.summary(),ensure_ascii=True)
 ignored=dict(original_result=None,cached_result=None,full_identities=cache.summary()['unique_all_canonical_refs'],predicate_hits=cache.summary()['predicate_hits'],surrogate_metadata_preserved=True,ignored_fields_validated=False)
result=dict(schema='Theory402OfficialCheckerMemoizationFixtureReview-v1',status='PASS-ADVISORY',automatic_promotions=0,production_ledger_replayed=False,authoritative_writes=0,checker=dict(path=w.CHECKER,bytes=w.CHECKER_BYTES,sha256=w.CHECKER_SHA256),wrapper=pin(O/'memoized_commitment_check_v1.py'),implementation=pin(__file__),fixtures=rows,ignored_metadata_semantics=ignored,exact_valid_json_output_comparisons=3,exact_hostile_failure_comparisons=2)
(O/'memoized-checker-fixture-review-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps({k:result[k]for k in ['status','exact_valid_json_output_comparisons','exact_hostile_failure_comparisons']},indent=2))
