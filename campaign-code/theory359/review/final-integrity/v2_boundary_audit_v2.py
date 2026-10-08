import ast,copy,hashlib,json,pathlib,sys,tempfile
ROOT=pathlib.Path(__file__).resolve().parents[4];OUT=ROOT/'campaign-code/theory359/review/final-integrity'
sys.path.insert(0,str(ROOT/'apoly'))
def load(p):return json.loads((ROOT/p).read_text())
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
fail=[];checks=0
def check(ok,name,detail=None):
 global checks
 checks+=1
 if not ok:fail.append({'check':name,'detail':detail})
frozen=load('campaign-code/theory359/review/final-integrity/v2-frozen-question-v2.json')
for pin in frozen['pins']:check(sha(pin['path'])==pin['sha256'],'prospectively frozen v2 boundary pin',pin['path'])
m=load('adjudication/theory359/manifest-v2.json');old=load('adjudication/theory359/manifest.json');newraw=(ROOT/m['records']['path']).read_bytes();oldraw=(ROOT/old['records']['path']).read_bytes();rows=[json.loads(s)for s in newraw.splitlines()];oldrows=[json.loads(s)for s in oldraw.splitlines()];delta=[json.loads(s)for s in (ROOT/m['records_delta']['path']).read_text().splitlines()]
check(len(rows)==59 and len(delta)==13,'59 active rows and13 overlay rows')
check(newraw.startswith((ROOT/'adjudication/theory358/records.jsonl').read_bytes()),'immutable46row byteprefix')
check(rows[:46]==oldrows[:46],'old46 active payloads identical')
for pin in [m['parent_manifest'],m['records'],m['records_delta']]+m['pins']:
 check(sha(pin['path'])==pin['sha256'],'direct v2 registry pin',pin['path'])
for oldrow,row,d in zip(oldrows[46:],rows[46:],delta):
 check(d['id']==row['id']==oldrow['id'],'overlay exact identity',row['id'])
 expected=copy.deepcopy(oldrow);expected['native_binding']['goal_path']=row['native_binding']['goal_path'];expected['goal_reference_revision']=d['goal_reference_revision']
 check(row==expected,'only goaladdress and revisionprovenance changed',row['id'])
 og=load(oldrow['native_binding']['goal_path']);ng=load(row['native_binding']['goal_path']);expected=copy.deepcopy(og);expected['accepted_statuses']=['constructed','obstructed']
 check(ng==expected,'goal convention only status enumeration revised',row['id'])
 check(ng['alternatives'][0]['rule']==row['native_binding']['interface'] and ng['output_type']==row['native_binding']['output_sort'],'goal exact literal rule/output',row['id'])
 check(sha(d['goal_reference_revision']['previous']['path'])==d['goal_reference_revision']['previous']['sha256'],'previous goal physical preservation',row['id'])
 check(d['goal_reference_revision']['receiver_or_authority_changed']is False,'same mathematical receiver and authority',row['id'])
fix=load('theory359-receiver-scope-clarification.json');nodes={e['payload']['id']:e['payload']for e in [json.loads(s)for s in (ROOT/'atlas-deltas/theory359/atlas/nodes.jsonl').read_text().splitlines()]};check(len(fix['corrections'])==23,'23 scoped metadata clarifications')
for c in fix['corrections']:
 check(c['frozen_value']==nodes[c['node_id']]['receiver_scope']==c['remaining_parent_obligation'],'frozen field explicitly identified as parent debt',c['node_id'])
 check(c['scope_refinement_only']is True and c['adjudicated_by']=='root'and type(c['automatic_promotions'])is int and c['automatic_promotions']==0,'clarification zero promotions scope only',c['node_id'])
 check(bool(c['actual_receiver_scope'])and c['actual_receiver_scope']!=c['remaining_parent_obligation'],'precise accepted scope separate from remaining debt',c['node_id'])
 check(sha(c['proof']['path'])==c['proof']['sha256'],'scope clarification proof pin',c['node_id'])
# Actual imports are read-only. We execute metadata helpers, never instantiate the live backend or invoke native ports.
import theory359_live_search_current_v2 as live
sample={'matches':[{'node':copy.deepcopy(nodes[c['node_id']])}for c in fix['corrections']], 'unaffected':{'id':'independent-other-node','receiver_scope':'unchanged'}}
original=copy.deepcopy(sample);corrected=live.clarify(sample)
for c,row in zip(fix['corrections'],corrected['matches']):
 n=row['node'];check(n['receiver_scope']==c['actual_receiver_scope']and n['frozen_receiver_scope']==c['frozen_value']and n['remaining_parent_obligation']==c['remaining_parent_obligation'],'actual metadata wrapper correction',c['node_id'])
check(corrected['unaffected']==original['unaffected'],'unaffected receiver metadata unchanged')
check(all(r['node']['semantic_executable']is False for r in corrected['matches']),'clarification never enables execution')
verify_calls=[];parent_calls=[]
class MetadataParent:
 def query(self,question,*,limit=4,**intent):parent_calls.append({'question':question,'limit':limit,'intent':intent});return copy.deepcopy(original)
def stub_bindings(question,*,limit=4,**intent):return {'status':'found','refs':[{'goal_path':rows[-1]['native_binding']['goal_path']}],'automatic_promotions':0}
oldbind=live.bindings;live.bindings=stub_bindings
try:
 found=live.Source(MetadataParent(),lambda:verify_calls.append(1)).query('metadata-only scope query',limit=4,input_sort='ActualHermitianGaloisNormInput359')
 check(len(verify_calls)==2,'source wrapper verifies before and after metadata query')
 check(parent_calls[0]['intent']=={'input_sort':'ActualHermitianGaloisNormInput359'},'source wrapper retains explicit typed intent')
 check(found['current_manual_receiver_bindings']['refs'][0]['goal_path']==rows[-1]['native_binding']['goal_path'],'wrapper exposes revised goal reference')
finally:live.bindings=oldbind
# Actual v2 config loader preserves the old parser and repository containment helpers.
import theory359_search_v2 as cli
base={'backend':'theory359_live_search_current_v2','data':live.CURRENT};fixtures=[];config_dir=OUT/'v2-config-fixtures';config_dir.mkdir(exist_ok=True)
cases=[('valid',base,True),('old-backend',dict(base,backend='theory359_live_search_current'),True),('non-dict',[],False),('missing-data',{'backend':base['backend']},False),('absolute-data',{'backend':base['backend'],'data':dict(live.CURRENT,atlas='/etc/passwd')},False),('escaping-data',{'backend':base['backend'],'data':dict(live.CURRENT,atlas='../outside.json')},False),('wrong-data-keys',{'backend':base['backend'],'data':dict(live.CURRENT,extra='search-current.json')},False),('nonstring-data',{'backend':base['backend'],'data':dict(live.CURRENT,atlas=True)},False),('missing-local-data',{'backend':base['backend'],'data':dict(live.CURRENT,atlas='missing/nonexistent.json')},False),('arbitrary-module',dict(base,backend='os'),False),('v3-unapproved-name',dict(base,backend='theory359_live_search_current_v3'),False),('bool-backend',dict(base,backend=True),False)]
for name,config,valid in cases:
 p=config_dir/(name+'.json');p.write_text(json.dumps(config)+'\n')
 try:result=cli.load_config(p);accepted=True;error=None
 except Exception as e:accepted=False;error=str(e)
 check(accepted is valid,'actual config loader '+name,error);fixtures.append({'case':name,'expected_acceptance':valid,'accepted':accepted,'error':error})
for name,raw in [('nonfinite','{"backend":NaN,"data":{}}'),('oversize',' '*4_000_001)]:
 p=config_dir/(name+'.json');p.write_text(raw)
 try:cli.load_config(p);accepted=True;error=None
 except Exception as e:accepted=False;error=str(e)
 check(not accepted,'retained JSON parser guard '+name,error);fixtures.append({'case':name,'accepted':accepted,'error':error})
# Verify the source is a pending draft; root can only change the reviewed assignment on activation.
src=(ROOT/'apoly/theory359_live_search_current_v2.py').read_text();assign=[n for n in ast.parse(src).body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='EXTENSION_SHA'for t in n.targets)]
check(len(assign)==1 and isinstance(assign[0].value,ast.Constant)and assign[0].value.value=='PENDING','v2 backend remains pending during prospective review')
for pin in frozen['pins']:check(sha(pin['path'])==pin['sha256'],'v2 boundary remains unchanged at review end',pin['path'])
r={'schema':'Theory359V2IndependentBoundaryReceipt-v2','question':'campaign-code/theory359/review/final-integrity/v2-frozen-question-v2.json','automatic_promotions':0,'checked_assertions':checks,'mathematical_constructor_calls':0,'nativepositive_replay_calls':0,'historical_replay_calls':0,'metadata_only_dynamic_probes':{'scoped_node_corrections':23,'source_wrapper_calls':1,'config_cases':len(fixtures)},'goal_overlays':13,'registry_rows':59,'inherited_byteprefix':46,'precise_scope_overrides':23,'config_receipts':fixtures,'failures':fail,'status':'PASS'if not fail else'FAIL','reviewed_pending_backend_sha256':sha('apoly/theory359_live_search_current_v2.py'),'requires_root_extension_activation':True,'requires_fresh_postactivation_runtime_and_closure_review':True}
(OUT/'v2-boundary-receipt-v2.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print(json.dumps(r,indent=2))
