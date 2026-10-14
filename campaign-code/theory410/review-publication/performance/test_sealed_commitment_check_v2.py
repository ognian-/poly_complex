"""Complete official main differential tests; no repository ledger replay."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
import copy,io,json,os,sys,tempfile,unittest,subprocess
import sealed_commitment_check_v2 as S

BASE,_=S.load_cache()
def encoded(x):return(json.dumps(x,sort_keys=True)+'\n').encode()

class SealedCheckerTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(prefix='synthetic-checker-',dir=Path(__file__).parent)
  self.root=Path(self.tmp.name);self.write('evidence.bin',b'original evidence\n')
  ref=self.pin('evidence.bin');refs=[dict(ref,json_pointer='/items/'+str(i),bytes=-99)for i in range(12)]
  def register(cid,n):return dict(sequence=n,schema='ResearchCommitmentEvent-v1',automatic_promotions=0,event='register',commitment_id=cid,question='Question '+cid,next_action='Continue',completion_test='Full predicate '+cid,lines=['line'],origin=refs,status='pending',dependencies=[],watch_lines=['line'],watch_inputs=['producer'])
  def attempt(cid,n,outcome):return dict(sequence=n,schema='ResearchCommitmentEvent-v1',automatic_promotions=0,event='attempt',commitment_id=cid,scope_id='campaign',question_addressed='Question '+cid,result='Scoped result',evidence=refs,next_action='Next predicate',atlas_disposition=dict(status='unchanged',reason='No broad closure'),revisit_triggers=['producer'],outcome=outcome,changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',completion_test_addressed='Full predicate '+cid,residual_commitment_ids=[])
  self.events=[register('open',1),register('closed',2),attempt('closed',3,'closed'),attempt('open',4,'partial')]
  self.raw=b''.join(encoded(e)for e in self.events);self.write('discovery-frontier/commitments-v1.jsonl',self.raw)
  def scope(n):
   prefix=b''.join(encoded(e)for e in self.events[:n])
   return dict(schema='ResearchCommitmentScope-v1',automatic_promotions=0,opening_event_count=n,carried_commitment_ids=['open'],must_attempt_commitment_ids=['open'],execution_batches=[dict(commitment_ids=['open'])],primary_deliverable='searchable typed atlas',scope_id='campaign',opening_prefix=dict(bytes=len(prefix),sha256=sha256(prefix).hexdigest()))
  self.write('successor.json',encoded(scope(4)));closed=scope(3);closed['closure_evidence']={k:[ref]for k in ['prospective_search','source_mechanisms','atlas_publication']};closed['closure_evidence']['successor_scope']=[self.pin('successor.json')];self.write('executed.json',encoded(closed))
  parent=dict(event_prefix=ref,frozen_baseline_pins=[]);self.write('parent.json',encoded(parent));self.write('discovery-frontier/manifest-v2.json',encoded(dict(parent_manifest=self.pin('parent.json'),pins=[ref])))
  self.pointer=dict(frontier_manifest=self.pin('discovery-frontier/manifest-v2.json'),scope=self.pin('successor.json'),commitment_scope=self.pin('successor.json'));self.write('research-frontier-current.json',encoded(self.pointer));self.write('search-current.json',b'{}\n');self.write('search-manual.md',b'Fixture manual\n')
 def tearDown(self):self.tmp.cleanup()
 def write(self,p,data):
  path=self.root/p;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
 def pin(self,p):
  raw=(self.root/p).read_bytes();return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
 def module(self):
  m=BASE.load_checker();m.ROOT=self.root;return m
 def run_original(self,args):
  m=self.module();old=sys.argv;sys.argv=['original',*args];out=io.StringIO()
  try:
   with redirect_stdout(out):m.main()
   return(0,out.getvalue(),None)
  except Exception as e:return(1,out.getvalue(),(type(e).__name__,str(e)))
  finally:sys.argv=old
 def run_cached(self,args,hook=None):
  try:
   output,report=S.run_sealed(self.module(),BASE,args,after_checker=hook);return(0,output,None),report
  except Exception as e:return(1,'',(type(e).__name__,str(e))),None
 def equal(self,args,success):
  original=self.run_original(args);cached,report=self.run_cached(args)
  self.assertEqual(original,cached);self.assertEqual(original[0],0 if success else 1);return report
 def test_complete_validate_open_and_closed_exact_stdout(self):
  report=self.equal(['validate','--scope','successor.json'],True)
  self.assertGreater(report['cache_hits'],20);self.assertTrue(report['final_unique_evidence_sweep']['uncached_final_sweep'])
 def test_complete_closure_open_and_closed_exact_stdout(self):
  report=self.equal(['closure','--scope','executed.json'],True)
  self.assertGreater(report['cache_hits'],60)
 def test_complete_validate_missing_scope_coverage_rejects_identically(self):
  scope=json.loads((self.root/'successor.json').read_bytes());scope['carried_commitment_ids']=[];self.write('successor.json',encoded(scope));self.pointer['scope']=self.pointer['commitment_scope']=self.pin('successor.json');self.write('research-frontier-current.json',encoded(self.pointer));self.equal(['validate','--scope','successor.json'],False)
 def test_complete_closure_wrong_original_predicate_rejects_identically(self):
  self.events[2]['completion_test_addressed']='Smaller predicate';self.write('discovery-frontier/commitments-v1.jsonl',b''.join(encoded(e)for e in self.events));self.equal(['closure','--scope','executed.json'],False)
 def test_complete_validate_changed_evidence_rejects_identically(self):
  self.write('evidence.bin',b'changed evidence\n');self.equal(['validate','--scope','successor.json'],False)
 def test_complete_closure_wrong_pin_rejects_identically(self):
  self.events[3]['evidence'][0]['sha256']='0'*64;self.write('discovery-frontier/commitments-v1.jsonl',b''.join(encoded(e)for e in self.events));self.equal(['closure','--scope','executed.json'],False)
 def test_missing_file_rejects_identically(self):
  (self.root/'evidence.bin').unlink();self.equal(['validate','--scope','successor.json'],False)
 def test_external_reference_without_qualification_rejects_identically(self):
  self.events[0]['origin'][0]['path']='../external.bin';self.write('discovery-frontier/commitments-v1.jsonl',b''.join(encoded(e)for e in self.events));self.equal(['validate','--scope','successor.json'],False)
 def test_post_checker_evidence_mutation_withholds_pass(self):
  result,_=self.run_cached(['validate','--scope','successor.json'],lambda:self.write('evidence.bin',b'late changed data\n'));self.assertEqual(result[0],1);self.assertEqual(result[1],'')
 def test_post_checker_alias_mutation_withholds_pass(self):
  result,_=self.run_cached(['validate','--scope','successor.json'],lambda:self.write('search-manual.md',b'Changed alias\n'));self.assertEqual(result[0],1);self.assertEqual(result[1],'')
 def test_post_checker_ledger_mutation_withholds_pass(self):
  result,_=self.run_cached(['validate','--scope','successor.json'],lambda:self.write('discovery-frontier/commitments-v1.jsonl',self.raw+b'\n'));self.assertEqual(result[0],1);self.assertEqual(result[1],'')
 def test_same_size_mutation_restored_mtime_still_rejects(self):
  cache=S.cache_type(BASE)(self.module());ref=self.pin('evidence.bin');cache(self.root,ref);p=self.root/'evidence.bin';st=p.stat();p.write_bytes(b'x'*st.st_size);os.utime(p,ns=(st.st_atime_ns,st.st_mtime_ns))
  with self.assertRaises(ValueError):cache(self.root,ref)
 def test_inode_replacement_same_bytes_rejects_frozen_metadata_condition(self):
  cache=S.cache_type(BASE)(self.module());ref=self.pin('evidence.bin');cache(self.root,ref);p=self.root/'evidence.bin';q=self.root/'replacement';q.write_bytes(p.read_bytes());q.replace(p)
  with self.assertRaises(ValueError):cache(self.root,ref)
 def test_final_full_hash_detects_content_even_if_stat_probe_is_forged(self):
  cache=S.cache_type(BASE)(self.module());ref=self.pin('evidence.bin');cache(self.root,ref);cached=cache.snapshot(self.root,ref);cache.snapshot=lambda root,r:cached;self.write('evidence.bin',b'changed under forged metadata\n')
  cache(self.root,ref) # Deliberate demonstration of metadata-cache limitation.
  with self.assertRaises(ValueError):cache.final_sweep()

 def install_mixed_git_reference(self,commit_first=False):
  current=(self.root/'evidence.bin').read_bytes();historical=b'Different historical commit blob\n'
  self.write('evidence.bin',historical)
  def git(*args):return subprocess.check_output(['git',*args],cwd=self.root,stderr=subprocess.DEVNULL,text=True).strip()
  git('init','-q');git('add','evidence.bin');git('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-q','-m','Historical fixture')
  commit=git('rev-parse','HEAD');self.write('evidence.bin',current)
  ref=dict(path='evidence.bin',bytes=len(historical),sha256=sha256(historical).hexdigest(),commit=commit)
  if commit_first:self.events[0]['origin'].insert(0,ref)
  else:self.events[0]['origin'].append(ref)
  self.refresh_scope_pins();return ref
 def refresh_scope_pins(self):
  self.raw=b''.join(encoded(e)for e in self.events);self.write('discovery-frontier/commitments-v1.jsonl',self.raw)
  for path in ['successor.json','executed.json']:
   scope=json.loads((self.root/path).read_bytes());prefix=b''.join(encoded(e)for e in self.events[:scope['opening_event_count']]);scope['opening_prefix']=dict(bytes=len(prefix),sha256=sha256(prefix).hexdigest())
   if path=='executed.json':scope['closure_evidence']['successor_scope']=[self.pin('successor.json')]
   self.write(path,encoded(scope))
  self.pointer['scope']=self.pointer['commitment_scope']=self.pin('successor.json');self.write('research-frontier-current.json',encoded(self.pointer))
 def test_complete_validate_mixed_ordinary_then_distinct_commit_blob(self):
  self.install_mixed_git_reference();self.equal(['validate','--scope','successor.json'],True)
 def test_complete_validate_mixed_commit_then_distinct_live_file(self):
  self.install_mixed_git_reference(True);self.equal(['validate','--scope','successor.json'],True)
 def test_complete_closure_mixed_ordinary_then_distinct_commit_blob(self):
  self.install_mixed_git_reference();self.equal(['closure','--scope','executed.json'],True)
 def test_complete_closure_mixed_commit_then_distinct_live_file(self):
  self.install_mixed_git_reference(True);self.equal(['closure','--scope','executed.json'],True)
 def test_v1_false_conflict_is_reproduced_without_live_mutation(self):
  import sealed_commitment_check_v1 as old
  self.install_mixed_git_reference(True);args=['validate','--scope','successor.json'];self.assertEqual(self.run_original(args)[0],0)
  with self.assertRaisesRegex(ValueError,'Frozen evidence metadata changed'):
   old.run_sealed(self.module(),BASE,args)
  self.equal(args,True)
 def test_wrong_commit_blob_digest_rejects_identically(self):
  ref=self.install_mixed_git_reference();ref['sha256']='0'*64;self.refresh_scope_pins();self.equal(['validate','--scope','successor.json'],False)
 def test_missing_commit_object_rejects_identically(self):
  ref=self.install_mixed_git_reference();ref['commit']='0'*40;self.refresh_scope_pins();self.equal(['closure','--scope','executed.json'],False)
 def test_mixed_commit_reference_does_not_hide_late_live_mutation(self):
  self.install_mixed_git_reference(True);result,_=self.run_cached(['validate','--scope','successor.json'],lambda:self.write('evidence.bin',b'late changed live data\n'));self.assertEqual(result[0],1);self.assertEqual(result[1],'')
 def test_false_commit_key_keeps_original_live_file_semantics(self):
  ref=self.pin('evidence.bin');ref['commit']=None;self.events[0]['origin'].append(ref);self.refresh_scope_pins();self.equal(['validate','--scope','successor.json'],True)

if __name__=='__main__':unittest.main()
