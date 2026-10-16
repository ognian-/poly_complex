from pathlib import Path
from hashlib import sha256
import json,re,shlex,subprocess,os,shutil
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory425/review-publication';VIEW=R.parent/'poly_complex-theory425-search-view';receipts=[]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
cfg=pin('theory425-search-current-v1.json');manual=pin('theory425-search-manual-v1.md');policy=pin('AGENTS.md');ledger=pin('discovery-frontier/commitments-v1.jsonl')
assert(R/'search-current.json').read_bytes()==(R/cfg['path']).read_bytes()and(R/'search-manual.md').read_bytes()==(R/manual['path']).read_bytes();assert not VIEW.exists()
commands=[shlex.split(x)for b in re.findall(r'```bash\n(.*?)```',(R/manual['path']).read_text(),re.S)for x in b.splitlines()if x.strip()];assert len(commands)==14
prepare=next(c for c in commands if any(x.endswith('/prepare_native_view_v1.py')for x in c));native=next(c for c in commands if'apoly/policy_bound_search_417.py'in c);validate=next(c for c in commands if any(x.endswith('/research_commitments_segmented_v1.py')for x in c))
def run(name,cmd,expected=None):
 p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=240,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));out=O/(name+'-stdout-v1.json');err=O/(name+'-stderr-v1.txt');out.write_bytes(p.stdout);err.write_bytes(p.stderr);assert p.returncode==0,(name,p.returncode,p.stderr.decode()[:2000]);d=json.loads(p.stdout)
 if expected:
  assert d['current_native_admission_checked_before_and_after']is True and d['execution_cwd']==str(R)and d['new_component_uses_historical_policy_view']is False
  unwrapped=d['result']if d.get('schema')=='PolicyBoundSearchResult-v2'else d;result=unwrapped['result']['result'];assert result['status']==expected,(name,result['status']);extra=dict(native_status=result['status'],checker_calls=result['checker_calls'])
 else:extra={}
 receipts.append(dict(name=name,status='PASS',command=cmd,returncode=p.returncode,stdout=pin(out),stderr=pin(err),**extra));return d
try:
 pre=run('literal-native-prepare',prepare);assert pre['files']==5 and pre['only_substitution']=='AGENTS.md'and pre['historical_source_execution_supported']is False
 run('literal-native-positive',native,'constructed')
 cases=json.loads((R/'campaign-code/theory417/runtime/native/frozen-cases-v2.json').read_text())['cases']
 for name in ['callback-zero','changed-K3']:
  c=next(v for v in cases if v['name']==name);p=O/(name+'-given-v1.json');p.write_text(json.dumps(c['given'])+'\n');cmd=list(native);cmd[cmd.index('--given')+1]=str(p);cmd[cmd.index('--checker-budget')+1]=str(c['checker_budget']);cmd[cmd.index('--max-steps')+1]=str(c['max_steps']);run('native-'+name,cmd,c['expected_status'])
 d=run('literal-segmented-ledger-validate',validate);assert d['status']=='PASS'and d['all_pending_in_scope']is True and d['campaign_executed']is False and d['pending']==63
finally:
 if VIEW.exists():
  meta=json.loads((VIEW/'.policy-search-view.json').read_bytes());assert meta['repository']==str(R)and Path(meta['directory']).resolve()==VIEW.resolve()and meta['configuration']==cfg['path']and meta['configuration_sha256']==cfg['sha256'];shutil.rmtree(VIEW)
assert not VIEW.exists()and pin('AGENTS.md')==policy and pin(cfg['path'])==cfg and pin(manual['path'])==manual and pin(ledger['path'])==ledger
report=dict(schema='Theory425IndependentNativeAndLedgerReview-v1',status='PASS',current_configuration=cfg,current_manual=manual,receipts=receipts,automatic_promotions=0,source_execution_credit=0,source_native_counts_replayed=False,native_cases=3,documented_native_commands=2,documented_ledger_commands=1,only_current_public_wiring_checked=True,sibling_view_removed=True,AGENTS_unchanged=True,legacy_ledger_unchanged=ledger,scope='Unchanged native component through current425 configuration: one documented positive, zero-checker budget abstention and changed-K3 receiver refusal. No new mathematical proof or whole-goal closure.')
(O/'native-ledger-review-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(dict(status='PASS',native_cases=3,ledger_validate='PASS',sibling_view_removed=True)))
