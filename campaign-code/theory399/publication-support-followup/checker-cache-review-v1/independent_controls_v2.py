"""Independent bounded controls for the exact cache wrapper, not a campaign pass."""
from pathlib import Path
from hashlib import sha256
import contextlib,copy,importlib.util,io,json,os,subprocess,sys,tempfile
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
W=R/'campaign-code/theory399/continuity-review-followup/checker-cache-v1/checker_cache_v1.py'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
initial=pin(W);assert initial['sha256']=='6ac007dd9c89f7077e156bb4f5919dca1c63c16ebf21fa87012575f871cd7d15'
spec=importlib.util.spec_from_file_location('independent_cache_candidate',W);w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
outcomes=[]
plain=w.load_original(R);cached,_=w.build_checker(R)
semantic_names=['read_events','project','validate_scope','validate_historical_frontier','closure_check','main']
assert all(getattr(plain,n).__code__==getattr(cached,n).__code__ for n in semantic_names)
original_help,_=w.run_pinned(R,['--help'],cached=False);cached_help,help_seal=w.run_pinned(R,['--help'],cached=True)
assert original_help==cached_help and help_seal['status']=='SEALED'
def rejected(label,call):
 try:call()
 except (ValueError,FileNotFoundError,subprocess.CalledProcessError)as error:
  outcomes.append(dict(case=label,status='REJECTED-AS-REQUIRED',reason=str(error)));return
 raise AssertionError(label+' accepted')
def write(root,name,x):
 p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,sort_keys=True)+'\n');return ref(root,name)
def ref(root,name,**extra):
 b=(root/name).read_bytes();return dict(path=name,bytes=len(b),sha256=sha256(b).hexdigest(),**extra)
def fixture(root):
 (root/'evidence.txt').write_text('alpha')
 e=ref(root,'evidence.txt')
 register=dict(schema='ResearchCommitmentEvent-v1',sequence=1,event='register',commitment_id='fixture-question',question='Does the explicit fixture pass?',next_action='Run exact fixture',completion_test='Explicit root answer',lines=['fixture-line'],origin=[e],status='pending',dependencies=[],watch_lines=['fixture-line'],watch_inputs=['fixture-producer'],automatic_promotions=0)
 attempt=dict(schema='ResearchCommitmentEvent-v1',sequence=2,event='attempt',commitment_id='fixture-question',scope_id='fixture-scope',question_addressed=register['question'],outcome='partial',result='Fixture result only',evidence=[e],next_action='Keep fixture parent open',atlas_disposition=dict(status='unchanged',reason='Fixture only'),revisit_triggers=['fixture-producer'],changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0)
 lines=[(json.dumps(x,sort_keys=True)+'\n').encode()for x in [register,attempt]]
 eventpath=root/'discovery-frontier/commitments-v1.jsonl';eventpath.parent.mkdir();eventpath.write_bytes(b''.join(lines))
 def scope(count,raw):return dict(schema='ResearchCommitmentScope-v1',scope_id='fixture-scope'if count==1 else'fixture-successor',opening_event_count=count,carried_commitment_ids=['fixture-question'],must_attempt_commitment_ids=['fixture-question'],execution_batches=[dict(commitment_ids=['fixture-question'])],primary_deliverable='searchable typed atlas',opening_prefix=dict(bytes=len(raw),sha256=sha256(raw).hexdigest()),automatic_promotions=0)
 successor=write(root,'successor.json',scope(2,b''.join(lines)));opening=scope(1,lines[0]);opening['closure_evidence']={k:[e]for k in ['prospective_search','source_mechanisms','atlas_publication']};opening['closure_evidence']['successor_scope']=[successor]
 executed=write(root,'executed.json',opening)
 historical=write(root,'historical.json',dict(event_prefix=ref(root,'discovery-frontier/commitments-v1.jsonl'),frozen_baseline_pins=[],baseline_commit='fixture-unused'))
 frontier=write(root,'discovery-frontier/manifest-v2.json',dict(parent_manifest=historical,pins=[]))
 write(root,'research-frontier-current.json',dict(frontier_manifest=frontier,scope=executed,commitment_scope=successor))
 return e
with tempfile.TemporaryDirectory(prefix='t399-independent-cache-')as td:
 base=Path(td)
 f=base/'fixture';f.mkdir();e=fixture(f)
 for command,scope in [('list','successor.json'),('validate','successor.json'),('closure','executed.json')]:
  original,_=w.run_pinned(f,[command,'--scope',scope],cached=False)
  current,snapshot=w.run_pinned(f,[command,'--scope',scope],cached=True)
  assert current==original and snapshot['status']=='SEALED'
  result=json.loads(current)
  if command=='closure':assert result['status']=='PASS'and result['attempted']==1 and result['pending']==['fixture-question']
  if command=='validate':assert result['status']=='PASS'and result['pending']==1 and result['all_pending_in_scope']is True
  outcomes.append(dict(case='Original-main-'+command,status='IDENTICAL',stdout_sha256=sha256(current.encode()).hexdigest(),digest_hits=snapshot['local_digest_hits'],unique_files=snapshot['unique_files'],logical_result=result))
 # Original ordinary ref semantics ignore declared bytes and json_pointer.
 unusual=dict(e,bytes=99999,json_pointer='/not-present',unused='literal-field')
 old=w.load_original(f);new,cache=w.build_checker(f);old.check_ref(f,unusual);new.check_ref(f,unusual);new.check_ref(f,unusual);assert cache.local_digest_hits>=1;cache.seal()
 outcomes.append(dict(case='Original-ordinary-ref-optional-fields',status='IDENTICAL'))
 # A same-size edit with restored mtime cannot hit the old cached digest.
 new,cache=w.build_checker(f);new.check_ref(f,e);before=(f/'evidence.txt').stat();(f/'evidence.txt').write_text('bravo');os.utime(f/'evidence.txt',ns=(before.st_atime_ns,before.st_mtime_ns))
 rejected('Same-size-restored-mtime-hit',lambda:new.check_ref(f,e));rejected('Same-size-restored-mtime-seal',cache.seal)
 (f/'evidence.txt').write_text('alpha')
 # Resolved path identity must remain bound even when the target bytes agree.
 (f/'alternate.txt').write_text('alpha');(f/'alias.txt').symlink_to('evidence.txt');alias=ref(f,'alias.txt');new,cache=w.build_checker(f);new.check_ref(f,alias);(f/'alias.txt').unlink();(f/'alias.txt').symlink_to('alternate.txt');rejected('Symlink-retarget-equal-bytes-seal',cache.seal)
 # External aliases require the exact full original ref, including json_pointer.
 extref=dict(path='../external-not-read.json',bytes=5,sha256=sha256(b'alpha').hexdigest(),json_pointer='/first')
 registry=dict(schema='ResearchEvidenceAddressQualifications-v1',adjudicated_by='root',automatic_promotions=0,entries=[dict(original_evidence_ref=extref,repository_witness=e)])
 write(f,'discovery-frontier/evidence-address-qualifications-v1.json',registry)
 old=w.load_original(f);new,cache=w.build_checker(f);old.check_ref(f,extref);new.check_ref(f,extref)
 changed=dict(extref,json_pointer='/different')
 rejected('Original-full-external-ref-mismatch',lambda:old.check_ref(f,changed));rejected('Cached-full-external-ref-mismatch',lambda:new.check_ref(f,changed))
 q=f/'discovery-frontier/evidence-address-qualifications-v1.json';text=q.read_text();q.write_text(text.replace('/first','/other'));rejected('Qualification-registry-changed-after-hit',lambda:new.check_ref(f,extref));rejected('Qualification-registry-final-seal',cache.seal)
 # No success output escapes if a semantic input changes after original main.
 visible=io.StringIO()
 def late():
  p=f/'successor.json';raw=p.read_bytes();p.write_bytes(raw.replace(b'fixture-successor',b'fixture-elsewhere'))
 with contextlib.redirect_stdout(visible):rejected('Late-semantic-scope-before-output',lambda:w.run_pinned(f,['list','--scope','successor.json'],before_seal=late))
 assert visible.getvalue()=='';outcomes.append(dict(case='Successful-stdout-withheld-until-seal',status='PASS',released_bytes=0))
 # Git specs are real uncached git-show calls, then rechecked at the final seal.
 g=base/'git-fixture';g.mkdir();subprocess.run(['git','init','-q'],cwd=g,check=True)
 env=dict(os.environ,GIT_AUTHOR_NAME='Fixture',GIT_AUTHOR_EMAIL='fixture@example.invalid',GIT_COMMITTER_NAME='Fixture',GIT_COMMITTER_EMAIL='fixture@example.invalid')
 (g/'evidence.txt').write_text('alpha');subprocess.run(['git','add','evidence.txt'],cwd=g,check=True);subprocess.run(['git','commit','-qm','fixture initial'],cwd=g,env=env,check=True)
 gitref=dict(path='evidence.txt',commit='HEAD',sha256=sha256(b'alpha').hexdigest())
 new,cache=w.build_checker(g);new.check_ref(g,gitref);new.check_ref(g,gitref);assert cache.git_calls==2 and cache.local_digest_hits==0
 (g/'evidence.txt').write_text('bravo');subprocess.run(['git','add','evidence.txt'],cwd=g,check=True);subprocess.run(['git','commit','-qm','fixture changed'],cwd=g,env=env,check=True)
 rejected('Mutable-commit-ref-final-seal',cache.seal)
assert pin(W)==initial,'Wrapper changed during independent controls'
report=dict(schema='Theory399IndependentCommitmentCacheControls-v2',status='PASS',automatic_promotions=0,implementation=pin(Path(__file__)),wrapper=initial,original=pin(R/'apoly/research_commitments.py'),cases=outcomes,semantic_functions_bytecode_equal=semantic_names,help_stdout_equal=True,receipt_revision_retested_because_actual_wrapper_changed=True,fixture_only=True,actual_campaign_checker_ran=False,authoritative_writes_performed=False,temporary_fixture_git_commits_only=True)
p=D/'controls-v2.json';assert not p.exists();p.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(pin(p)));print('Independent original/cache differential and hostile controls PASS')
