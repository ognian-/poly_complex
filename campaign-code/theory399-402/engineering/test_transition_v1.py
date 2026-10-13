"""Changed successor/storage boundaries only; no mathematical replay."""
from pathlib import Path
import ast,copy,gzip,hashlib,importlib.util,json,tempfile
P=Path(__file__).resolve();s=importlib.util.spec_from_file_location('t399_transition',P.with_name('transition_v1.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
checks=[]
def good(name,value):
 assert value,name;checks.append(dict(name=name,status='PASS'))
def bad(name,call):
 try:call()
 except (ValueError,KeyError,AssertionError,OSError,TypeError,EOFError):checks.append(dict(name=name,status='REJECTED-AS-EXPECTED'));return
 raise AssertionError(name+' accepted')
for n in m.AUTHORIZED:
 files=m.engine(n);good(f'{n}: current398 engine inventory',len(files)==15)
 for path,raw in files.items():ast.parse(raw)
 close=files[f'campaign-code/theory{n}/publication-engineering/finish_campaign_v7.py'].decode()
 good(f'{n}: exact current closure key',f'actual_Theory{n}_clean_closure=receipt'in close)
 good(f'{n}: old closure key retained',f'actual_Theory{n-1}_clean_closure=receipt'not in close)
 good(f'{n}: current compressed coverage consumed',"complete-receiver-coverage-v1.json.gz"in close)
 pub=files[f'campaign-code/theory{n}/publication-prep/publish_scoped_math_v11.py'].decode()
 good(f'{n}: actual policy wrapper retained','apoly/policy_bound_search_393.py'in pub)
 assembly=files[f'campaign-code/theory{n}/publication-prep/assemble_records_v13.py'].decode()
 good(f'{n}: explicit runtime counts kept','explicit_runtime_counts_and_terminal_display'in assembly and 'qualify_trajectory_display_legacy'in assembly)
 ser=files[f'campaign-code/theory{n}/publication-engineering/assemble_authorized_inputs_v1.py'].decode()
 good(f'{n}: operative identity correction kept',"pairs(cov['rows'],'Complete current coverage')==opening_pairs"in ser)
 good(f'{n}: new capture namespace',f"campaign-code/theory399-402/engineering/captures-v1/theory{n}/capture-manifest-v1.json"in ser)
 good(f'{n}: exact literal closure preserved','validate_admission'in ser and 'validate_lifecycle'in ser)
 # Isolate codec function without invoking any current input assembly.
 tree=ast.parse(ser);fn=next(v for v in tree.body if isinstance(v,ast.FunctionDef)and v.name=='bounded_json')
 ns=dict(CAP=100_000_000,gzip=gzip,sha256=hashlib.sha256,json=json,need=m.need,canonical=lambda v:json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode(),encode=lambda v:(json.dumps(v)+'\n').encode())
 exec(compile(ast.Module(body=[fn],type_ignores=[]),str(P)+':isolated-reviewed-codec','exec'),ns)
 value={'rows':[{'id':11,'literal':'α','keep':[1,7,11]}, {'id':900,'literal':'retained'}], 'repeat':'x'*20000}
 raw,codec=ns['bounded_json'](value,compact=True,compress=True)
 raw2,_=ns['bounded_json'](value,compact=True,compress=True)
 good(f'{n}: deterministic gzip exact decoded values',raw==raw2 and json.loads(gzip.decompress(raw))==value)
 good(f'{n}: both stored and decoded identities',codec['bytes']==len(raw)and codec['decoded_sha256']==hashlib.sha256(gzip.decompress(raw)).hexdigest())
 bad(f'{n}: stored cap strict',lambda:ns['bounded_json'](value,compact=True,compress=True,cap=len(raw)))
for n in (398,403,True,'399'):bad('unauthorized '+repr(n),lambda n=n:m.campaign(n))
bad('unsupported source base',lambda:m.translate('C=394',399,394))
pairs=[['parent','a'],['parent','b'],['parent','c']]
view=dict(operative_pairs=[pairs[0],pairs[2]],completed_local_pairs=[pairs[1]],all_historical_pairs=pairs)
life=dict(completed_bindings=[dict(commitment_id='parent',facet_id='b',literal_reference={'literal':'unchanged'})])
coverage=dict(rows=[dict(commitment_id='parent',facet_id=f,facet_closed=f=='b',broader_parent_closed=False,all_context_indices=[i],binding_index=i,original={'literal':f})for i,f in [(2,'a'),(8,'b'),(901,'c')]],active_contexts=3,completed_input_contexts=0,historical_contexts=3)
scope={'actual_theory398_successor_freeze':dict(new_whole_binding_closures=1,operative_facets=2,operative_bindings=2,completed_local_bindings=1,active_context_occurrences=2,full_context_occurrences=3)}
def projection(cv=coverage,vw=view,sc=scope,lf=life):return m.operative_coverage(399,sc,vw,cv,lf)
out=projection();good('only exact admitted closure removed',out['rows']==[coverage['rows'][0],coverage['rows'][2]])
good('nonconsecutive original indices preserved',[r['binding_index']for r in out['rows']]==[2,901])
good('all original row fields and order preserved',out['rows'][0]is coverage['rows'][0]and out['rows'][1]is coverage['rows'][2])
for name,change in [('drop pending row',lambda x:x['rows'].pop()),('repeat pending row',lambda x:x['rows'].append(x['rows'][0])),('false closure',lambda x:x['rows'][0].update(facet_closed=True)),('changed context count',lambda x:x.update(active_contexts=2)),('parent closure',lambda x:x['rows'][0].update(broader_parent_closed=True))]:
 cv=copy.deepcopy(coverage);change(cv);bad(name,lambda cv=cv:projection(cv=cv))
vw=copy.deepcopy(view);vw['completed_local_pairs'].append(vw['operative_pairs'][0]);bad('overlapping partition',lambda:projection(vw=vw))
sc=copy.deepcopy(scope);sc['actual_theory398_successor_freeze']['new_whole_binding_closures']=0;bad('lost newly closed investigation',lambda:projection(sc=sc))
# Exercise actual immutable storage using only an isolated temporary directory.
original=(m.ROOT,m.OUT,m.base.ROOT,m.base.OUT)
try:
 with tempfile.TemporaryDirectory(prefix='theory399-storage-')as temp:
  m.ROOT=m.base.ROOT=Path(temp);m.OUT=m.base.OUT=Path(temp)/'engineering';m.OUT.mkdir()
  ref=m.store_projection(400,out);again=m.store_projection(400,out)
  good('immutable gzip repeat has identical pin',again==ref)
  good('pinned gzip reader retains complete values',m.read(ref)==out)
  changed=dict(ref,sha256='0'*64);bad('changed stored hash rejected',lambda:m.read(changed))
  altered=copy.deepcopy(out);altered['rows'][0]['original']['literal']='changed'
  bad('immutable destination conflict rejected',lambda:m.store_projection(400,altered))
  other=m.OUT/'captures-v1/theory401';other.mkdir(parents=True)
  (other/'operative-receiver-coverage-v1.json.gz').symlink_to(m.ROOT/ref['path'])
  bad('projection symlink rejected',lambda:m.store_projection(401,out))
  raw=(m.ROOT/ref['path']).read_bytes()
  bad('truncated gzip rejected',lambda:gzip.decompress(raw[:-1]))
  damaged=bytearray(raw);damaged[-5]^=1
  bad('corrupt gzip checksum rejected',lambda:gzip.decompress(damaged))
finally:m.ROOT,m.OUT,m.base.ROOT,m.base.OUT=original
obs=m.read('campaign-code/theory399/root/baseline-observation-v1.json');gf=m.read(obs['predecessor_goal_final_verification']);pointer=m.read('campaign-code/theory399-402/engineering/captures-v1/theory399/predecessor-pointer-v1.json');final=gf['evidence']['current_campaign_verification'];h=m.INITIAL_BASELINE
args=[obs,final,pointer,gf,h,h,h,'',['campaign-code/theory399/root/permitted.json','campaign-code/theory399-402/engineering/permitted.py','theory399-402-goal-v1.json']]
good('actual clean baseline permits named preparation',m.initial_state_gate(*args))
for i,name,value in [(4,'changedHEAD','a'*40),(5,'changedupstream','a'*40),(6,'changedremote','a'*40),(7,'trackedmutation','search-current.json'),(8,'foreignuntracked',['unknown.json'])]:
 a=copy.deepcopy(args);a[i]=value;bad(name,lambda a=a:m.initial_state_gate(*a))
new=m.read('campaign-code/theory399-402/active-goal-receipt-v1.json')['goal'];old=m.read(pointer['campaign_goal'])['goal'];req=dict(requested_campaign_count=4,authorized_campaigns=m.AUTHORIZED)
good('new four-campaign goal accepted',m.goal_gate(399,new,old,req,pointer))
bad('reuse completed goal',lambda:m.goal_gate(399,old,old,req,pointer))
bad('wrong range',lambda:m.goal_gate(399,new,old,dict(req,authorized_campaigns=[399,400,401,402,403]),pointer))
good('same later goal accepted',m.goal_gate(400,new,new,req,pointer))
bad('different later goal',lambda:m.goal_gate(400,new,old,req,pointer))
print(json.dumps(dict(schema='Theory399402EngineeringBoundaryControls-v1',status='PASS',checks=checks,check_count=len(checks),mathematical_replay=0,synthetic_cases_are_not_campaign_results=True,automatic_promotions=0),sort_keys=True,indent=2))
