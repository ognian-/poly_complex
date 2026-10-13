#!/usr/bin/env python3
"""Independent bounded integrity/authority controls. Writes only this review directory."""
from pathlib import Path
import ast,copy,gzip,hashlib,importlib.util,json,re,subprocess,tempfile
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
ENGINE=ROOT/'campaign-code/theory398/publication-engineering'

def load(name,file):
 s=importlib.util.spec_from_file_location(name,file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load('independent_serializer',ENGINE/'assemble_authorized_inputs_v1.py')
g=load('independent_goal',ENGINE/'finish_four_campaign_goal_v2.py')
checks=[]
def check(name,fn,reject=False):
 try: value=fn()
 except (ValueError,KeyError,FileNotFoundError,AssertionError)as e:
  assert reject,(name,str(e));checks.append(dict(name=name,status='PASS',hostile_rejected=True,reason=str(e)));return
 assert not reject,name+' hostile was accepted'
 checks.append(dict(name=name,status='PASS',hostile_rejected=False))
 return value

def need(b,s='Independent assertion failed'):
 if not b:raise AssertionError(s)
def digest(b):return hashlib.sha256(b).hexdigest()
def read(p):
 b=(ROOT/p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=digest(b))
cache={};pinrefs=0;jsondocs={};pointers=0

def unique_pin(r):
 global pinrefs
 pinrefs+=1
 path=r['path'];need(type(path)is str and type(r['bytes'])is int and r['bytes']>=0 and re.fullmatch('[0-9a-f]{64}',r['sha256'])is not None,'Malformed pin')
 if path not in cache:
  p=(ROOT/path) if not path.startswith('../poly-assist/sources/') else ROOT.parent/'poly-assist'/path[len('../poly-assist/'):];need(not p.is_symlink() and p.resolve()==p,'Nonliteral evidence path '+path);b=p.read_bytes();cache[path]=(len(b),digest(b))
 need(cache[path]==(r['bytes'],r['sha256']),'Changed pin '+path)

def scan(v):
 global pointers
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys():unique_pin(v)
  if 'manifest'in v and 'json_pointer'in v:
   r=v['manifest'];unique_pin(r);p=r['path']
   if p not in jsondocs:jsondocs[p]=read(p)
   x=jsondocs[p];ptr=v['json_pointer'];need(ptr==''or ptr.startswith('/'),'Bad JSON pointer')
   for token in ptr.split('/')[1:]:
    token=token.replace('~1','/').replace('~0','~');x=x[int(token)]if isinstance(x,list)else x[token]
   pointers+=1
  for y in v.values():scan(y)
 elif isinstance(v,list):
  for y in v:scan(y)

seal=read('campaign-code/theory398/publication-engineering/seal-v1.json')
check('all-frozen-engineering-seal-pins',lambda:scan(seal))
check('actual-capture-direct-and-role-pins',lambda:m.Plan().capture)
selpath='campaign-code/theory398/root/selected-records-input-v2.json'
sel=read(selpath)
check('all-selected-direct-pins-and-JSON-pointers',lambda:scan(sel))
check('75-scoped-current-selection-authority',lambda:need(len(sel['records'])==75 and {r['ordinal']for r in sel['records']}==set(range(1,76))and len({r['id']for r in sel['records']})==75 and all(r['root_adjudicated']is True and type(r['automatic_promotions'])is int and r['automatic_promotions']==0 and r['full_parent_closed']is False and r['native_ports']==0 and r['native_composable']is False and r['semantic_executable']is False and r['original_completion_tests_pending']is True for r in sel['records'])))
projection=read('campaign-code/theory395-398/engineering/captures-v1/theory398/operative-receiver-coverage-v1.json')
rows=projection['rows'];opening=read('campaign-code/theory398/execution-scope-v1.json');view=read(opening['operative_binding_view']['path'])
pairs=lambda rs:{(r['commitment_id'],r['facet_id'])for r in rs}
check('actual2288-exact-pair-equality-and555-facets',lambda:need(len(rows)==len(pairs(rows))==2288 and pairs(rows)==set(map(tuple,view['operative_pairs'])) and len({r['facet_id']for r in rows})==555))
check('historical-index-gaps-retained-without-reindex',lambda:need({r['binding_index']for r in rows}==set(range(2290))-{195,1209}and rows[195]['binding_index']==196 and rows[1208]['binding_index']==1210))
raw,codec=m.bounded_json(projection,compact=True)
check('full-actual-projection-lossless-under-decimal100MB',lambda:need(len(raw)<100_000_000 and json.loads(raw)==projection))

def paircheck(rs):
 q=m.pairs(rs,'Independent current coverage');m.need(q==set(map(tuple,view['operative_pairs'])),'Changed exact binding partition')
check('same-count-false-facet-rejected',lambda:paircheck([dict(r,facet_id='false-facet')if i==1208 else r for i,r in enumerate(rows)]),True)
check('same-count-duplicate-pair-rejected',lambda:paircheck([rows[194]if i==195 else r for i,r in enumerate(rows)]),True)
check('current-row-index-used-as-historical-index-rejected-by-exact-literal-invariant',lambda:need(rows[1208]['binding_index']==1208,'Array position is not historical index'),True)

with tempfile.TemporaryDirectory(prefix='t398-independent-engineering-')as td:
 t=Path(td);p=m.Plan(root=t);(t/'inside').write_bytes(b'abc');valid=p.pin('inside')
 check('valid-local-pin',lambda:p.check(valid))
 for name,change in [('boolean-bytes',{'bytes':True}),('changed-sha',{'sha256':'0'*64}),('negative-bytes',{'bytes':-1})]:
  check(name,lambda change=change:p.check(dict(valid,**change)),True)
 for name in ['../outside','/tmp/elsewhere','a/../inside','./inside','a//b']:
  check('serializer-rejects-path-'+name,lambda name=name:p.path(name),True)
 (t/'link').symlink_to(t/'inside');(t/'dir').mkdir();(t/'linked-dir').symlink_to(t/'dir',target_is_directory=True)
 check('reject-symlink-file',lambda:p.path('link'),True)
 check('reject-symlink-ancestor',lambda:p.path('linked-dir/missing'),True)
 check('write-historical-boundary-rejected',lambda:p.write('campaign-code/theory397/root/a.json',{}),True)
 check('write-unowned-current-boundary-rejected',lambda:p.write('campaign-code/theory398/analytic/a.json',{}),True)
 check('apply-without-root-admission-rejected',lambda:p.apply(False),True)
 p.write(m.H+'review-fixture-v1.json',{'x':1});p.apply(True)
 check('immutable-output-byte-equal-idempotence',lambda:p.write(m.H+'review-fixture-v1.json',{'x':1}))
 check('immutable-output-change-rejected',lambda:p.write(m.H+'review-fixture-v1.json',{'x':2}),True)

small={'fixture':'bound'};b,_=m.bounded_json(small,compact=True)
check('strict-cap-equality-rejected',lambda:m.bounded_json(small,compact=True,cap=len(b)),True)
check('strict-cap-one-byte-above-accepted',lambda:m.bounded_json(small,compact=True,cap=len(b)+1))
check('non-roundtrip-key-rejected',lambda:m.bounded_json({1:'stringifies-key'}),True)
check('nonfinite-value-rejected',lambda:m.bounded_json({'x':float('nan')}),True)
for value in [dict(root_adjudicated=True,automatic_promotions=True),dict(root_adjudicated=False,automatic_promotions=0),dict(root_adjudicated=True,automatic_promotions=1)]:
 check('explicit-root-authority-hostile-'+str(value),lambda value=value:m.authority(value,'Independent'),True)

closure=ENGINE/'finish_campaign_v7.py';tree=ast.parse(closure.read_text())
check('actual-imported-closure-helper-byte-identical-to-original',lambda:need((ENGINE/'closure_receipt_views_v1.py').read_bytes()==(ROOT/'campaign-code/theory398/closure-prep/closure_receipt_views_v1.py').read_bytes()))
check('actual-helper-pin-matches-import-directory',lambda:need("closure_receipt_helper='campaign-code/theory398/publication-engineering/closure_receipt_views_v1.py'"in closure.read_text()))
check('aggregate-accepts-one-exact-reviewed-closure',lambda:g.current_verifier_path('campaign-code/theory398/publication-engineering/finish_campaign_v7.py'))
for path in ['campaign-code/theory398/closure-prep/finish_campaign_v7.py','campaign-code/theory398/publication-engineering/finish_campaign_evil.py','campaign-code/theory398/publication-engineering/../publication-engineering/finish_campaign_v7.py']:
 check('aggregate-rejects-executable-alias-'+path,lambda path=path:g.current_verifier_path(path),True)

state=dict(authorized_campaigns=[395,396,397,398],requested_campaign_count=4,goal_status='active',goal_complete=False,active_campaign=398,active_campaign_status='actual-clean-closed',successor_campaign=399,successor_opened=False,successor_complete=True,pending_discussion_supplements=[],next_scope_refresh_required=False,campaigns=[],clean_tree=True,all_artifacts_committed=True,current_398_verifier_passed=True,alias_bytes_match=True,no_399_execution_artifacts=True,remote='origin',remote_branch='refs/heads/audit-4-continuation',automatic_promotions=0,goal_ready_receipt_committed=True,goal_ready_pointer_verified=True,documentary_changes_only=True,preparation_head_is_ancestor=True)
prev=g.BASELINE
for c in range(395,399):
 head=hashlib.sha1(('independent-fixture'+str(c)).encode()).hexdigest();state['campaigns'].append(dict(campaign=c,baseline_commit=prev,documentary_commit=head,executed=True,closed=True,pins_verified=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,documentary_receipt_committed=True,complete_successor_verified=True,paper_execution_fraction='1/4',automatic_promotions=0));prev=head
state.update(head=prev,upstream_head=prev,remote_head=prev)
check('valid-aggregate-state-preserves-active-goal',lambda:need(g.assert_state(state)==dict(goal_scope_achieved=True,goal_complete=False,enclosing_goal_still_active=True,eligible_for_tool_goal_completion=False,tool_goal_mutations=0,automatic_promotions=0)))
check('valid-final-state-authorizes-only-separate-tool-call',lambda:need(g.assert_state(state,final=True)['eligible_for_tool_goal_completion']is True and g.assert_state(state,final=True)['goal_complete']is False))
for key,val in [('goal_complete',True),('goal_status','complete'),('successor_opened',True),('successor_complete',False),('pending_discussion_supplements',['forgotten-lead']),('next_scope_refresh_required',True),('all_artifacts_committed',False),('no_399_execution_artifacts',False),('remote_head','0'*40),('automatic_promotions',False),('requested_campaign_count',3),('documentary_changes_only',False)]:
 def hostile(key=key,val=val):
  s=copy.deepcopy(state);s[key]=val;g.assert_state(s,final=True)
 check('aggregate-rejects-'+key,hostile,True)
for name,change in [('dropped-campaign',lambda s:s['campaigns'].pop(1)),('reordered-campaigns',lambda s:s['campaigns'].reverse()),('broken-baseline-chain',lambda s:s['campaigns'][2].update(baseline_commit='0'*40)),('missing-paper-floor',lambda s:s['campaigns'][1].update(paper_execution_fraction='249/1000'))]:
 def hostile(change=change):
  s=copy.deepcopy(state);change(s);g.assert_state(s)
 check('aggregate-rejects-'+name,hostile,True)
# Current actual goal is intentionally not ready and these calls have no writes.
for script in [closure,ENGINE/'finish_four_campaign_goal_v2.py']:
 proc=subprocess.run(['python3','-B',str(script),'missing'],cwd=ROOT,capture_output=True,text=True)
 need(proc.returncode==0,'Missing guidance failed');out=json.loads(proc.stdout);need(out['missing']and out.get('eligible_for_tool_goal_completion',False)is False,'Actual missing gate incorrectly ready')
 checks.append(dict(name='actual-not-ready-'+script.name,status='PASS',missing_count=len(out['missing']),repository_writes=0))

out=dict(schema='Theory398IndependentPublicationEngineeringControls-v1',status='PASS',automatic_promotions=0,authoritative_writes_performed=False,mathematical_proofs_replayed=False,selected_pin=pin(selpath),unique_direct_pin_paths=len(cache),total_direct_pin_occurrences=pinrefs,JSON_pointers_resolved=pointers,operative_pairs=len(rows),historical_index_gaps=[195,1209],projection_compact_bytes=len(raw),controls=checks)
(OWN/'independent-engineering-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k!='controls'},indent=2));print('control_count',len(checks))
