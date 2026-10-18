"""Independent bounded review of root's candidate literal-ID retrieval implementation."""
from pathlib import Path
from hashlib import sha256
import ast,copy,importlib.util,json,tempfile
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
C='campaign-code/theory433/runtime/'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(v,m):
 if not v:raise AssertionError(m)
def dump(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def tree(p):return ast.parse((R/p).read_text())
old=tree('apoly/reviewed_frontier_qualified_428.py');new=tree(C+'reviewed_frontier_qualified_433.py')
a=next(x for x in old.body if isinstance(x,ast.ClassDef));b=next(x for x in new.body if isinstance(x,ast.ClassDef));am={x.name:x for x in a.body if isinstance(x,ast.FunctionDef)};bm={x.name:x for x in b.body if isinstance(x,ast.FunctionDef)}
need(set(bm)==set(am)|{'get'},'Only get method added')
for name in am:
 expected=ast.dump(am[name],include_attributes=False)
 actual=ast.dump(bm[name],include_attributes=False)
 if name=='__init__':actual=actual.replace('apoly/reviewed_frontier_qualified_433.py','apoly/reviewed_frontier_qualified_428.py')
 need(expected==actual,'Existing class method changed: '+name)
for name in ['canonical','checked_read']:
 aa=next(x for x in old.body if isinstance(x,ast.FunctionDef)and x.name==name);bb=next(x for x in new.body if isinstance(x,ast.FunctionDef)and x.name==name)
 need(ast.dump(aa,include_attributes=False)==ast.dump(bb,include_attributes=False),'Existing module function changed')
combined=(R/(C+'current_atlas_search_qualified_433.py')).read_text().replace('Version433','Version428').replace('the433 written','the428 written').replace('from reviewed_frontier_qualified_433 import','from reviewed_frontier_qualified_428 import')
need(combined==(R/'apoly/current_atlas_search_qualified_428.py').read_text(),'Combined wrapper changes only declared version/import')
spec=importlib.util.spec_from_file_location('independent433',R/(C+'reviewed_frontier_qualified_433.py'));M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
checks=[]
def check(name,v):need(v,name);checks.append(dict(name=name,status='PASS'))
def reject(name,call,poison=None):
 try:call()
 except ValueError as e:
  if poison is not None:need(poison.poisoned,'Persistent rejection required')
  checks.append(dict(name=name,status='PASS',reason=str(e)))
 else:raise AssertionError(name+' was accepted')
def fixture(root):
 def put(name,o):
  p=root/name;p.write_bytes(dump(o));raw=p.read_bytes();return dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest())
 evidence=put('proof.json',dict(fixture=True))
 rows=[dict(id=i,parents=['parent-address'],statement='old statement',guards=['old guard'],actual_receiver='historical receiver',record_kind='scoped-result',evidence=[evidence],automatic_promotions=0,semantic_executable=False,full_parent_closed=False,native_ports=0)for i in ['literal-A','x'*4096]]
 records=put('records.json',dict(schema='ReviewedFrontierRecords-v1',records=rows))
 admission=put('admission.json',dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',decisions=[dict(id=x['id'],record_sha256=sha256(M.canonical(x)).hexdigest())for x in rows]))
 manifest=put('manifest.json',dict(schema='ReviewedFrontierManifest-v1',automatic_promotions=0,libraries=[dict(records=records,admission=admission)]))
 q=put('qualifications.json',dict(schema='ReviewedRecordReceiverQualifications-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,qualifications=[dict(record_id='literal-A',historical_record_sha256=sha256(M.canonical(rows[0])).hexdigest(),current_statement='current statement',current_guards=['current guard'],current_actual_receiver='current receiver',native_execution=False,automatic_promotions=0,evidence=[evidence])]))
 return dict(reviewed_frontier=dict(automatic_promotions=0,native_execution=False,entrypoint='apoly/reviewed_frontier_qualified_433.py',manifest=manifest,current_receiver_qualifications=q,required_qualification_record_ids=['literal-A'])),rows
with tempfile.TemporaryDirectory(prefix='isolated-fixture-',dir=D)as tmp:
 root=Path(tmp);cfg,rows=fixture(root);owner=M.QualifiedReviewedFrontier(cfg,root=root)
 result=owner.get('literal-A');check('same-current-view-as-existing-query',result['record']==owner.query('literal-A',1)['matches'][0]['record'])
 check('historical-current-receivers-kept-distinct',result['record']['actual_receiver']=='current receiver'and result['record']['historical_actual_receiver']=='historical receiver')
 for value in ['parent-address','literal-a',' literal-A','literal-A ','unseen-record']:
  out=owner.get(value);check('literal-absence-'+repr(value),out['found']is False and out['record']is None and out['automatic_promotions']==0 and out['native_checker_calls']==0)
 check('maximum-literal-ID-accepted',owner.get('x'*4096)['record']==rows[1])
 result['record']['statement']='caller edits returned copy';check('result-mutation-does-not-change-owner',owner.get('literal-A')['record']['statement']=='current statement')
 for value in [None,False,3,[],{},'\t\n','x'*4097]:reject('invalid-ID-'+type(value).__name__+str(len(str(value))),lambda value=value:owner.get(value))
 owner.close();reject('closed-owner-get',lambda:owner.get('literal-A'))
 cfg,_=fixture(root);original=M.QualifiedReviewedFrontier.current_view
 def mutate_after_projection(self,row):
  out=original(self,row);p=self.root/'proof.json';p.write_bytes(p.read_bytes()+b' ');return out
 M.QualifiedReviewedFrontier.current_view=mutate_after_projection
 try:
  owner=M.QualifiedReviewedFrontier(cfg,root=root);reject('persistent-change-during-get-postcheck',lambda:owner.get('literal-A'),owner)
  (root/'proof.json').write_bytes(dump(dict(fixture=True)));reject('restoration-does-not-unpoison',lambda:owner.get('literal-A'),owner)
 finally:M.QualifiedReviewedFrontier.current_view=original
# Review frozen author evidence by exact pins and scope, without rerunning its full audits.
latency=json.loads((R/(C+'latency-comparison-v1.json')).read_bytes())
for p in latency['pins']:need(pin(p['path'])==p,'Author comparison pin stale')
need(latency['status']=='PASS-EQUAL-RECORDS-AND-UNCHANGED-NONID-QUERY'and len(latency['identical_record_view_digests'])==2 and latency['full_dependency_checks_unchanged'],'Comparison receipt scope')
hostile=json.loads((R/(C+'hostile-controls-v1.json')).read_bytes());need(hostile['status']=='PASS'and hostile['count']==len(hostile['controls'])==32,'Author hostile receipt scope')
frozen=json.loads((R/(C+'frozen427-compatibility-v1.json')).read_bytes());need(frozen['status']=='PASS'and len(frozen['rows'])==4,'Frozen compatibility scope')
for row in frozen['rows']:need(pin(row['frozen_query_response']['path'])==row['frozen_query_response']and row['complete_record_equal'],'Frozen427 response pin/equality')
result=dict(schema='Theory433IndependentRuntimeReview-v1',status='PASS-ADMISSION-READY',advisory=True,implementation=pin(__file__),candidate_reviewed=pin(C+'reviewed_frontier_qualified_433.py'),candidate_combined=pin(C+'current_atlas_search_qualified_433.py'),old_reviewed=pin('apoly/reviewed_frontier_qualified_428.py'),old_combined=pin('apoly/current_atlas_search_qualified_428.py'),existing_query_and_verification_AST_unchanged=True,combined_change_only_version_and_import=True,independent_controls=checks,independent_control_count=len(checks),author_receipts=[pin(C+x)for x in ['latency-comparison-v1.json','hostile-controls-v1.json','frozen427-compatibility-v1.json']],no_full_author_audit_replay=True,limits=['Literal get is not parent/token search; an absent literal ID is bounded to this written library.','Full dependency verification remains; no atomic snapshot or restored A-B-A guarantee is added.','Reported timing comparison remains limited to its frozen4249-record library and tested requests.','Fixture authority labels are isolated software test data and promote no mathematics.'],canonical_install_performed=False,automatic_promotions=0)
p=D/'runtime-review-v1.json';need(not p.exists(),'Immutable receipt already exists');p.write_text(json.dumps(result,sort_keys=True,ensure_ascii=False,indent=2)+'\n');print(json.dumps(pin(p)))
