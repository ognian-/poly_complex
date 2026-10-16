from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,re,shlex,subprocess,os
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory425/review-publication';checks=[]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def check(n,c,d=None):assert c,(n,d);checks.append(dict(name=n,status='PASS',detail=d))
a=read('campaign-code/theory425/root/search-qualification-admission-v2.json')
for key in ['configuration','manual','field_policy','receiver_qualifications','previous_configuration','previous_manual']:check('exact admission role '+key,pin(a[key]['path'])==a[key])
c1=read(a['previous_configuration']['path']);c2=read(a['configuration']['path']);delta={k for k in set(c1)|set(c2)if c1.get(k)!=c2.get(k)}
expected={'manual','documentation_change','documentation_revision','immutable_manual','current_receiver_field_policy','reviewed_frontier','previous_documentation_configuration','immutable_configuration','policy_bound_native_search'};check('only declared configuration delta',delta==expected,sorted(delta))
for k in ['data','runtime_revision','entrypoint','checked_source_services','current_written_atlas','current_written_grammar','current_written_coordinates']:check('unchanged runtime/mathematical config '+k,c1[k]==c2[k])
f1=dict(c1['reviewed_frontier']);f2=dict(c2['reviewed_frontier']);f1.pop('current_receiver_qualifications');f2.pop('current_receiver_qualifications');check('written engine/manifest/required IDs unchanged',f1==f2)
p1=dict(c1['policy_bound_native_search']);p2=dict(c2['policy_bound_native_search']);p1['prepare']=p1['prepare'].replace('theory425-search-current-v1.json','theory425-search-current-v2.json');check('native policy changes config path only',p1==p2)
q1=read(c1['reviewed_frontier']['current_receiver_qualifications']['path']);q2=read(c2['reviewed_frontier']['current_receiver_qualifications']['path']);check('all814 qualification IDs order unchanged',[v['record_id']for v in q1['qualifications']]==[v['record_id']for v in q2['qualifications']]and len(q2['qualifications'])==814)
changed=[]
for x,y in zip(q1['qualifications'],q2['qualifications']):
 if x==y:continue
 changed.append(x['record_id']);ks={k for k in set(x)|set(y)if x.get(k)!=y.get(k)};check('only explicit current statement correction '+x['record_id'],ks=={'current_statement','current_statement_precedence','previous_current_statement'}and y['previous_current_statement']==x['current_statement']and 'The132 supports already have proved existence and uniqueness' in y['current_statement']and 'the132 missing K3 supports'not in y['current_statement'])
check('exact8 statement corrections',changed==a['changed_current_statements']and len(changed)==8)
policy=read(a['field_policy']['path']);check('explicit historical/current receiver boundary',policy['historical_top_level_metadata']==['actual_receiver','original_receiver']and'current_receiver_qualification.current_actual_receiver'in policy['current_receiver_field']and policy['new_pending_question']['id']=='t425-current-view-receiver-projection'and policy['new_pending_question']['parent']=='search-prospective-cross-lineage')
def commands(path):return [shlex.split(x)for b in re.findall(r'```bash\n(.*?)```',(R/path).read_text(),re.S)for x in b.splitlines()if x.strip()]
oldcmd=commands(a['previous_manual']['path']);newcmd=commands(a['manual']['path']);normalized=[[s.replace('theory425-search-current-v1.json','theory425-search-current-v2.json')for s in c]for c in oldcmd];check('all14 literal recipes change only config filename',newcmd==normalized and len(newcmd)==14)
ids=['t418-integral-history-25','t425-root-88']
def run(ident):
 cmd=['python3','-B','apoly/reviewed_frontier_qualified.py','--config',a['configuration']['path'],'query',ident,'--limit','1'];p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=180,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));out=O/(ident+'-v2-query-output.json');err=O/(ident+'-v2-query-stderr.txt');out.write_bytes(p.stdout);err.write_bytes(p.stderr);assert p.returncode==0,(ident,p.stderr.decode());d=json.loads(p.stdout);assert d['matches'][0]['id']==ident and d['matches'][0]['exact_address']is True and d['receiver_scope_binding']is False and d['native_checker_calls']==0;return dict(id=ident,command=cmd,stdout=pin(str(out.relative_to(R))),stderr=pin(str(err.relative_to(R)))),d['matches'][0]['record']
with ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(run,ids))
oldrow=results[0][1];check('actual olderP2 retains historical top metadata explicitly',oldrow['actual_receiver']=='Depth6 finite invariant Q2 building carrier with ordered rank3 lattice coefficients.'and'original unsuspended P2(Q2)'in oldrow['current_receiver_qualification']['current_actual_receiver']and'Inherited separate scoped producer'in oldrow['current_receiver_qualification']['current_actual_receiver'])
newrow=results[1][1];check('actual root88 returns corrected132 statement','The132 supports already have proved existence and uniqueness'in newrow['statement']and'the132 missing K3 supports'in newrow['historical_statement'])
for key in ['configuration','manual','field_policy','receiver_qualifications']:check('unchanged final pin '+key,pin(a[key]['path'])==a[key])
report=dict(schema='Theory425IndependentDocumentationV2Review-v1',status='PASS-WITH-EXPLICIT-GUARDS',current_configuration=a['configuration'],current_manual=a['manual'],root_admission=pin('campaign-code/theory425/root/search-qualification-admission-v2.json'),field_policy=a['field_policy'],checks=checks,queries=[x[0]for x in results],automatic_promotions=0,source_execution_credit=0,native_and_service_implementation_changed=False,unaffected_v1_public_tests_retained=True,remaining_receiver_overlay_question=policy['new_pending_question'],scope='Two actual changed-config queries plus exact mathematical/runtime subconfiguration equality. No duplicate native/service replay; actual top-level historical metadata remains an explicit guarded limitation.')
(O/'documentation-v2-review-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(dict(status=report['status'],checks=len(checks),actual_queries=2)))
