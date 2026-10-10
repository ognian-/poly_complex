"""Bounded static/synthetic review. Never import Source, owners or repo indexes."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from types import SimpleNamespace
import ast
import difflib
import json
import shlex
import sys
import time

sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
checks=[]

def check(value, label, detail=None):
    if not value: raise AssertionError(label)
    checks.append(dict(check=label,status='PASS',detail=detail))

def canon(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()

def digest(v):return sha256(canon(v)).hexdigest()

def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p
    raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def read(p):
    p=Path(p);return json.loads((p if p.is_absolute() else ROOT/p).read_text())

def tree(name):return ast.parse((OWN/name).read_text())

def function(name, function_name, ns, remove_sqlite_import=False):
    node=deepcopy(next(n for n in tree(name).body if isinstance(n,ast.FunctionDef) and n.name==function_name))
    if remove_sqlite_import:
        class NoSQLiteImport(ast.NodeTransformer):
            def visit_Import(self,node):
                if [x.name for x in node.names]==['sqlite3']:return ast.copy_location(ast.Pass(),node)
                raise AssertionError('Unexpected synthetic function import')
        node=NoSQLiteImport().visit(node)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[node],type_ignores=[])),name+':synthetic-function','exec'),ns)
    return ns[function_name]

def require(c,m):
    if not c:raise ValueError(m)

expected=read(OWN/'current-watch-draft-correction-expected-controls-v1.json')
check(expected['frozen_before_corrected_code'] is True,'Expected hostile controls frozen before code correction')
for k in ['prior_runner','prior_preparer','prior_common','prior_Source_draft']:
    check(pin(expected[k]['path'])==expected[k],'Frozen prior exact bytes: '+k)

#Source extension extraction: execute only the literal selector statements with
#synthetic ROOT/read_text. No Source class/constructor/delegation is executed.
descriptor=read(OWN/'root-supplement-descriptor-v5.json')
questions=descriptor['questions']
class RootStub:
    def __init__(self,payload):self.payload=payload
    def __truediv__(self,path):return SimpleNamespace(read_text=lambda:json.dumps(self.payload,ensure_ascii=False))

def selector(name, query, payload=None):
    source=next(n for n in tree(name).body if isinstance(n,ast.ClassDef) and n.name=='Source')
    queryfn=next(n for n in source.body if isinstance(n,ast.FunctionDef) and n.name=='query')
    body=queryfn.body[0].body[2].body
    first=next(i for i,n in enumerate(body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='supplement' for t in n.targets))
    last=next(i for i,n in enumerate(body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Subscript) and isinstance(t.slice,ast.Constant) and t.slice.value=='retained_supplemental_question_context' for t in n.targets))
    selected=deepcopy(body[first:last+1])
    ns=dict(ROOT=RootStub(payload or dict(schema='Theory368RootSourceReopeningSupplement-v2',adjudicated_by='root',automatic_promotions=0,questions=questions)),SUPPLEMENT_PATH='theory368-source-reopening-supplement-v2.json',json=json,deepcopy=deepcopy,question=query,result={'retained_question_context':{'sentinel':'existing63unchanged'}})
    exec(compile(ast.fix_missing_locations(ast.Module(body=selected,type_ignores=[])),name+':exact-selector-only','exec'),ns)
    check(ns['result']['retained_question_context']=={'sentinel':'existing63unchanged'},'Literal selector leaves original63 field unchanged: '+query[:45])
    return ns['result']['retained_supplemental_question_context']['questions']

for q in questions:
    check(selector('runtime-supplement-source-draft-v3.py',q['id'])==[q],'Exact supplemental ID retains exactly one full record: '+q['id'])
    check(selector('runtime-supplement-source-draft-v3.py',q['question'])==[q],'Literal question selector preserved: '+q['id'])
    check(selector('runtime-supplement-source-draft-v2.py',q['question'])==[q],'Prior literal selector comparator: '+q['id'])
    for hostile in [q['id'][:-1],q['id']+'extra',q['id'].upper(),' '+q['id'],q['question']+' ',q['question'].upper()]:
        check(selector('runtime-supplement-source-draft-v3.py',hostile)==[],'Unmatched/partial/whitespace/case address abstains: '+hostile[:55])
parent_questions={b['original_question'] for q in questions for b in q['parent_bindings']}
for body in parent_questions:
    want=[q for q in questions if any(b['original_question']==body for b in q['parent_bindings'])]
    check(selector('runtime-supplement-source-draft-v3.py',body)==want,'Exact bound parent selects complete supported records: '+body[:55])
for field,value in [('schema','wrong'),('adjudicated_by',None),('automatic_promotions',1)]:
    bad=dict(schema='Theory368RootSourceReopeningSupplement-v2',adjudicated_by='root',automatic_promotions=0,questions=deepcopy(questions));bad[field]=value
    try:selector('runtime-supplement-source-draft-v3.py',questions[0]['id'],bad)
    except ValueError:check(True,'Malformed supplement header rejects: '+field)
    else:raise AssertionError('bad header accepted '+field)
for field,value in [('authority_class','proved'),('semantic_executable',True),('full_parent_closed',True),('new_native_ports',1),('automatic_promotions',1)]:
    bad=dict(schema='Theory368RootSourceReopeningSupplement-v2',adjudicated_by='root',automatic_promotions=0,questions=deepcopy(questions));bad['questions'][0][field]=value
    try:selector('runtime-supplement-source-draft-v3.py',questions[0]['id'],bad)
    except ValueError:check(True,'Malformed pending boundary rejects: '+field)
    else:raise AssertionError('bad pending accepted '+field)

old_source=tree('runtime-supplement-source-draft-v2.py');new_source=tree('runtime-supplement-source-draft-v3.py')
oldclass=next(n for n in old_source.body if isinstance(n,ast.ClassDef) and n.name=='Source')
newclass=next(n for n in new_source.body if isinstance(n,ast.ClassDef) and n.name=='Source')
for a,b in zip(oldclass.body,newclass.body):
    if isinstance(a,ast.FunctionDef) and a.name=='query':continue
    check(ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False),'Source activation/invariants preserved: '+getattr(a,'name',str(type(a))))
for a,b in zip(old_source.body,new_source.body):
    if isinstance(a,ast.ClassDef):continue
    check(ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False),'Source globals/activation tuple unchanged: '+str(getattr(a,'name',type(a).__name__)))

#Exact isolated inherited term guard, extracted as AST and stopped before any
#load_export, library or index call.
backlog=ast.parse((ROOT/'apoly/theory356_intake_backlog.py').read_text())
queryfn=next(n for n in backlog.body if isinstance(n,ast.FunctionDef) and n.name=='query')
cut=next(i for i,n in enumerate(queryfn.body) if isinstance(n,ast.Assign) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='load_export')
fn=deepcopy(queryfn);fn.name='term_gate_only';fn.body=fn.body[:cut]+[ast.Return(ast.Name(id='tokens',ctx=ast.Load()))]
ns=dict(shlex=shlex,require=require,DEFAULT=None,KINDS=[] ,LIBRARIES=[])
exec(compile(ast.fix_missing_locations(ast.Module(body=[fn],type_ignores=[])),'theory356:isolated-pure-term-gate','exec'),ns)
term_counts={}
for q in questions:
    term_counts[q['id']]=len(tuple(dict.fromkeys(t.casefold() for t in shlex.split(q['question']) if t)))
    check(len(ns['term_gate_only'](q['id']))==1,'Explicit ID passes inherited lexical-term gate only: '+q['id'])
    if term_counts[q['id']]>32:
        try:ns['term_gate_only'](q['question'])
        except ValueError as e:check(str(e)=='query needs terms or a paper-id filter','Gamma literal rejects in exact inherited term guard',dict(terms=term_counts[q['id']]))
        else:raise AssertionError('Gamma long body accepted')
    else:check(len(ns['term_gate_only'](q['question']))==term_counts[q['id']],'Other supplemental literal within inherited term guard: '+q['id'])
parent_term_counts={body:len(tuple(dict.fromkeys(t.casefold() for t in shlex.split(body) if t))) for body in parent_questions}
parent_over_bound=[dict(original_question=p,term_count=n) for p,n in parent_term_counts.items() if n>32]
check(not parent_over_bound,'All distinct supplemental bound-parent bodies within inherited term guard',dict(distinct_parent_bodies=len(parent_questions),max_terms=max(parent_term_counts.values())))

#Historical prefix function only, with artificial835 newline events. No ledger
#file is changed and no prospective finalizer or commitment module is imported.
ns=dict(require=require,sha256=sha256)
prefix_fn=function('current-watch-draft-common-v3.py','check_historical_prefix',ns)
raw=b'{}\n'*835;prefix=dict(bytes=len(raw),sha256=sha256(raw).hexdigest(),events=835)
check(prefix_fn(raw+b'{"new":"event"}\n',prefix)==raw,'Append-only ledger growth accepts exact historical835 prefix')
try:prefix_fn(b'X'+raw[1:]+b'{}\n',prefix)
except ValueError:check(True,'Historical prefix byte mutation rejects')
else:raise AssertionError('modified835accepted')

#Synthetic runner counters/control flow. run functions use their exact AST,
#with only the internal sqlite3 import replaced by pass. IO/DB/index functions,
#ready result and public query are explicit test doubles; no repository index
#definition, owner or Source is imported or executed.
class Model:
    def __init__(self,mode,n=373):
        self.mode=mode;self.store={};self.docs={};self.expected={};self.live={};self.seals=0;self.attempts=0;self.activated=0;self.closed=False
        def ref(name,value):
            r=dict(path='campaign-code/theory368/postchange/current-watch-draft-SYNTHETIC-'+name+'.json',bytes=len(canon(value)),sha256=digest(value));self.docs[r['path']]=deepcopy(value);self.expected[r['path']]=r;self.live[r['path']]=deepcopy(r);return r
        self.ref=ref
        parent=ref('original-parent',{'question':'frozen original broad parent'})
        scopes=ref('scope-registry',{'scopes':{'opening':parent}})
        context=ref('full-context',{'scopes':{'opening':parent},'original_parent':dict(manifest=parent,json_pointer='/question',canonical_sha256=digest('frozen original broad parent'),full_record_preserved=True),'scope_registry':scopes})
        science=ref('root-science',{'components':[],'guard':'frozen stronger SAMEtheta1'})
        descriptor=ref('descriptor',{'questions':[],'complete_current_parent_context':dict(manifest=context,json_pointer='',canonical_sha256=digest(self.docs[context['path']]),full_record_preserved=True)})
        review=ref('root-review',{'descriptor':descriptor,'root_constraints':'preserved'})
        extra=ref('extra-portfolio',{'descriptor':descriptor,'root_supplement_adjudication':review})
        original=ref('original-portfolio',{'authoritative_scope':parent,'complete_retained_contexts':context})
        self.deck=dict(requests=[dict(request_id='original.'+str(i),kind='original',identity=str(i),query='exact synthetic query '+str(i),full_context=dict(manifest=context,json_pointer='',canonical_sha256=digest(self.docs[context['path']]),full_record_preserved=True),target_parent_ids=['parent']) for i in range(n)],original_portfolio=original,additional_metadata_portfolio=extra,additional_request_count=n-337,supplement_direction_ids=['a','b','c','d'],supplement_bound_parent_query_count=32,logical_metadata_query_bindings={},additional_metadata_query_bindings={})
        deckpin=ref('inventory',self.deck)
        self.cfg=dict(backend='theory368_live_search_current',data=dict(grammar='grammar',coordinates='coordinates'))
        cfg=ref('configuration',self.cfg);pub=ref('publication',{'supplement':descriptor});install=ref('install',{'status':'PASS'});closed=ref('closed-owner',{'status':'PASS'});old=ref('closed-old293',{'status':'PASS'});code=ref('runner',{'code':'synthetic exactAST'});canonpin=ref('canonical',{'data':'unchanged'});specpin=ref('definitions',{'definitions':[]});familypin=ref('family-map',dict(adjudicated_by='root',automatic_promotions=0,families=[]))
        self.inputs=dict(root_scientific_adjudication=science,additional_metadata_portfolio=extra)
        inputpin=ref('actual-inputs',self.inputs)
        self.warm={k:dict(path='/synthetic/'+k,bytes=0,sha256='synthetic') for k in ('database','entry_owner','cache_owner','lease')};self.warm['root_digest']='cache-digest'
        self.plan=dict(canonical_data_pins=[canonpin],code_pins=[code],actual_inputs=inputpin,inventory=deckpin,public_definition_spec=specpin,family_map=familypin,configuration=cfg,publication=pub,installed_search=install,closed_current_operator=closed,old_complete_Source293=old,root_scientific_adjudication=science,expected_complete_metadata_index_digest='index-digest')
        planpin=ref('plan',self.plan);self.ready=dict(plan=planpin,runner=code,pins=[scopes])
        self.readyref=ref('ready',self.ready);self.ready_path=self.readyref['path'];self.mutate_ref={'parent':parent,'context':context,'science':science,'descriptor':descriptor,'review':review,'original-portfolio':original,'scope-registry':scopes}
    def pin(self,p):
        return deepcopy(self.live[str(p)])
    def verify(self,r):
        require(self.pin(r['path'])=={k:r[k] for k in ('path','bytes','sha256')},'Changed synthetic exactpin '+r['path']);return r
    def read(self,p):
        if str(p) not in self.docs:return {}
        return deepcopy(self.docs[str(p)])
    def pinned(self,r):self.verify(r);return self.read(r['path'])
    def validate(self,p):
        require(not self.store,'Output route already occupied; preserve permanent failed batch')
        return deepcopy(self.ready),deepcopy(self.plan),deepcopy(self.inputs),deepcopy(self.cfg),deepcopy(self.warm),{},deepcopy(self.deck)
    def output(self,p,v):
        if self.mode=='raw_write_fails' and p.startswith('queries/'):raise OSError('synthetic raw write failure')
        require(p not in self.store,'Synthetic permanent checkpoint occupied')
        self.store[p]=deepcopy(v);return dict(path='synthetic-output/'+p,bytes=len(canon(v)),sha256=digest(v))
    def verify_external(self,r):
        if self.mode=='early_failure':raise ValueError('synthetic cache witness changed before activation')
    def seal(self,index):
        self.seals+=1
        if self.mode=='end_seal_failure' and self.seals==2:raise ValueError('synthetic end seal failure')
        return 'index-digest'
    def query(self,index,lookup,query,cap):
        self.attempts+=1
        if self.mode=='query_failure':raise ValueError('synthetic metadata query failure')
        if self.mode.startswith('mutate-') and self.attempts==1:
            r=self.mutate_ref[self.mode.removeprefix('mutate-')];self.live[r['path']]['sha256']='changed-after-start'
        return dict(eligible_pool_count=0,independent_display_families=0,raw_cap4=[],family_cap4=[],top1_preserved=True)
    def activate(self,spec):
        self.activated+=1
        return dict(grammar_chain=lambda *a:([],{}),coordinate_chain=lambda *a:([],{}),DeterministicTextIndex=lambda *a:SimpleNamespace(rows={}),metadata_rows=lambda *a:[],annotate=lambda *a:None,seal=self.seal,metadata_query=self.query)
    def namespace(self):
        connection=SimpleNamespace(execute=lambda command: [('root_digest','cache-digest')] if command.startswith('SELECT') else [],close=lambda:None)
        C=dict(output_write=self.output,now=lambda:'synthetic-utc',verify_external=self.verify_external,activate_public_metadata=self.activate,digest=digest)
        return dict(validate_ready=self.validate,C=C,ROOT=ROOT,OWN=OWN,OUTPUT=OWN/'current-watch-output-v1',pin=self.pin,read=self.read,pinned=self.pinned,verify=self.verify,require=require,deepcopy=deepcopy,Path=Path,SimpleNamespace=SimpleNamespace,time=time,os=SimpleNamespace(O_RDONLY=0,O_NOFOLLOW=0,open=lambda *a:111,close=lambda *a:None),fcntl=SimpleNamespace(LOCK_SH=1,LOCK_NB=2,flock=lambda *a:None),sqlite3=SimpleNamespace(connect=lambda *a,**k:connection))

def run_case(version,mode,n=373):
    model=Model(mode,n);ns=model.namespace()
    if version==4:function('current-watch-draft-run-v4.py','context_pin_snapshot',ns)
    runfn=function('current-watch-draft-run-v'+str(version)+'.py','run',ns,remove_sqlite_import=True)
    code=runfn(model.ready_path)
    receipt=model.store['receipt.json' if code==0 else 'failure.json']
    return model,receipt,runfn

before=run_case(3,'early_failure')[1]
check(before['status']=='FAIL' and before['complete_index_hashes_run']==2 and before['top1_preservation_checked'] is True,'Pre-fix early-failure overstated two hashes/top1 reproduced synthetically')
before=run_case(3,'raw_write_fails')[1]
check(before['standalone_public_metadata_query_calls']==0,'Pre-fix returned-query undercount reproduced synthetically')
records=[]
for mode in ['early_failure','query_failure','raw_write_fails','end_seal_failure','success']+['mutate-'+k for k in ['parent','context','science','descriptor','review','original-portfolio','scope-registry']]:
    m,r,fn=run_case(4,mode)
    want_hash=0 if mode=='early_failure' else 1 if mode in ['query_failure','raw_write_fails','end_seal_failure'] else 2
    want_attempt=0 if mode=='early_failure' else 1 if mode in ['query_failure','raw_write_fails'] else 373
    want_returns=0 if mode in ['early_failure','query_failure'] else 1 if mode=='raw_write_fails' else 373
    want_captured=0 if mode in ['early_failure','query_failure','raw_write_fails'] else 373
    check(r['complete_index_hashes_run']==want_hash and r['standalone_public_metadata_query_calls']==want_attempt and r['standalone_public_metadata_query_returns']==want_returns and r['completed_requests']==want_captured,'Corrected actual-work counters: '+mode)
    if mode=='success':
        check(r['status']=='PASS' and r['all_referenced_context_pins_reverified'] and r['top1_preservation_checked'] and r['exact_display_family_groups_preserved'],'Successful full synthetic dynamic batch retains complete metadata checks')
    else:
        check(r['status']=='FAIL' and not r['top1_preservation_checked'] and not r['exact_display_family_groups_preserved'] and r['failed_batch_checkpoint_permanent'],'Failure flags and permanent batch checkpoint: '+mode)
        count=m.activated
        try:fn(m.ready_path)
        except ValueError:check(m.activated==count,'Retry rejects occupied failed batch before activation: '+mode)
        else:raise AssertionError('failedbatch retried '+mode)
    check(all(k in {'freeze.json','receipt.json','failure.json'} or k.startswith('queries/') for k in m.store),'Synthetic output stayed within batch routes: '+mode)
    records.append(dict(case=mode,status=r['status'],hash_checks=r['complete_index_hashes_run'],query_attempts=r['standalone_public_metadata_query_calls'],query_returns=r['standalone_public_metadata_query_returns'],captured=r['completed_requests'],pin_count=r['referenced_context_pin_count'],ending_pin_checks=r['referenced_context_pin_checks_at_end'],all_end_pins=r['all_referenced_context_pins_reverified'],failure=r['failure']))

#Preparer wiring is the only preparer delta; pure public definitions and literal
#query arithmetic are byte-identical. Frozen common-v3 is reused unchanged.
prep_old=(OWN/'current-watch-draft-prepare-v4.py').read_text();prep_new=(OWN/'current-watch-draft-prepare-v5.py').read_text()
check(prep_new==prep_old.replace('current-watch-draft-run-v3.py','current-watch-draft-run-v4.py'),'Prepare-v5 changes only exact runner references')
check((OWN/'current-watch-draft-common-v3.py').read_bytes()==(ROOT/expected['prior_common']['path']).read_bytes(),'Common-v3 unchanged')
for name in ['inventory','draft_additional_portfolio','prepare_routes']:
    a=next(n for n in tree('current-watch-draft-prepare-v4.py').body if isinstance(n,ast.FunctionDef) and n.name==name)
    b=next(n for n in tree('current-watch-draft-prepare-v5.py').body if isinstance(n,ast.FunctionDef) and n.name==name)
    check(ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False),'Literal metadata recipe/route AST unchanged: '+name)
for f in ['current-watch-draft-run-v4.py','current-watch-draft-prepare-v5.py','runtime-supplement-source-draft-v3.py']:
    compile((OWN/f).read_text(),str(OWN/f),'exec')
    check(True,'New draft parses without executing module: '+f)
for f in ['current-watch-draft-run-v4.py','current-watch-draft-prepare-v5.py']:
    imports=[n.module for n in ast.walk(tree(f)) if isinstance(n,ast.ImportFrom)]+[x.name for n in ast.walk(tree(f)) if isinstance(n,ast.Import) for x in n.names]
    check(not any('apoly' in x or 'theory' in x or 'live_search' in x for x in imports),'No Source/index/owner module import in selected watcher: '+f,imports)
check(not [m for m in sys.modules if m.startswith('apoly') or 'live_search' in m or m.rsplit('.',1)[-1] in {'theory323_source','theory258_search','theory253_global_index','persistent_federated_atlas'}],'Static/synthetic review imported zero Source/index/global modules')

files=['current-watch-draft-correction-expected-controls-v1.json','current-watch-draft-supplement-static-dispatch-trace-v1.json','current-watch-draft-run-v4.py','current-watch-draft-prepare-v5.py','current-watch-draft-common-v3.py','runtime-supplement-source-draft-v3.py','root-supplement-descriptor-v5.json','root-supplement-mathematical-review-v1.json']
receipt=dict(schema='Theory368WatcherAndSupplementRuntimeStaticSyntheticReview-v1',advisory_only=True,reviewer='/root/t368_root_receiver_coverage',actual_Source_queries=0,actual_metadata_queries=0,actual_owner_instances=0,actual_index_instances=0,Source_or_index_modules_imported=0,automatic_promotions=0,status='PASS',root_adoption_required=True,source_v3_scope='Exact question-ID selector; full bodies and previous parent-body selector unchanged; inherited32bound unchanged. Synthetic selector and exact term-gate tests do not establish actual Source success.',watcher_scope='Actual performed seal/query/pin counters; complete embedded repo context pins rechecked at end; permanent failed batch. Standalone metadata-only; no arbitrary Python heap/external-service integrity claim.',supplement_question_count=len(questions),supplement_parent_bindings=sum(len(q['parent_bindings']) for q in questions),planned_metadata_queries=293+44+len(questions)+sum(len(q['parent_bindings']) for q in questions),term_counts=term_counts,parent_original_questions_above_32=parent_over_bound,synthetic_runner_cases=records,checks=checks,check_count=len(checks),referenced_files=[pin(OWN/f) for f in files],recommended_files=dict(common='current-watch-draft-common-v3.py',preparer='current-watch-draft-prepare-v5.py',runner='current-watch-draft-run-v4.py',Source='runtime-supplement-source-draft-v3.py'),remaining_requirements=['Root adopts exact code review and pins before new current owner capture','Actual old293 complete and all owners closed','Actual root supplement publication/adjudication + full installed checks and closed current operator receipts','Root seals prepared ready then actual standalone373 metadata batch','Separate actual selected fullSource watch; Gamma uses exact supplemental ID, complete body remains expectedcontext','No current ready/publication/install/Source receipt is manufactured by this engineering review'])
for name,value in [('current-watch-draft-correction-engineering-receipt-v1.json',receipt)]:
    with (OWN/name).open('xb') as f:f.write(json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False).encode()+b'\n')
for old,new,tag in [('current-watch-draft-run-v3.py','current-watch-draft-run-v4.py','runner'),('current-watch-draft-prepare-v4.py','current-watch-draft-prepare-v5.py','preparer'),('runtime-supplement-source-draft-v2.py','runtime-supplement-source-draft-v3.py','Source')]:
    text=''.join(difflib.unified_diff((OWN/old).read_text().splitlines(True),(OWN/new).read_text().splitlines(True),fromfile=old,tofile=new))
    with (OWN/('current-watch-draft-correction-'+tag+'-v1.diff')).open('x') as f:f.write(text)
print(json.dumps(dict(status='PASS',checks=len(checks),actual_Source_queries=0,actual_metadata_queries=0,receipt=pin(OWN/'current-watch-draft-correction-engineering-receipt-v1.json')),sort_keys=True))
