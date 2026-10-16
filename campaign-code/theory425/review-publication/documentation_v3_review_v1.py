"""Independent exact publication delta and three literal recipe checks, no admission."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,re,shlex,subprocess,os
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory425/review-publication';checks=[]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def check(n,c,d=None):
 assert c,(n,d)
 checks.append(dict(name=n,status='PASS',detail=d))
a=read('campaign-code/theory425/root/search-source-addendum-admission-v1.json')
for k in ['current_configuration','current_manual','current_qualifications','independent_review','source_addendum']:check('exact root admission '+k,pin(a[k]['path'])==a[k])
c2=read('theory425-search-current-v2.json');c3=read(a['current_configuration']['path'])
expected={'current_source_adapter_addendum','current_source_context_addendum','current_work_evidence_addendum','documentation_change','documentation_revision','immutable_configuration','immutable_manual','manual','policy_bound_native_search','previous_documentation_configuration','reviewed_frontier'}
delta={k for k in set(c2)|set(c3)if c2.get(k)!=c3.get(k)}
check('only declared configuration delta',delta==expected,sorted(delta))
for k in ['data','runtime_revision','entrypoint','checked_source_services','current_written_atlas','current_written_grammar','current_written_coordinates','current_receiver_field_policy']:check('unchanged exact subconfiguration '+k,c2[k]==c3[k])
f2=dict(c2['reviewed_frontier']);f3=dict(c3['reviewed_frontier']);f2.pop('current_receiver_qualifications');f3.pop('current_receiver_qualifications');check('written runtime manifest and required IDs unchanged',f2==f3)
p2=dict(c2['policy_bound_native_search']);p3=dict(c3['policy_bound_native_search']);p2['prepare']=p2['prepare'].replace('theory425-search-current-v2.json','theory425-search-current-v3.json');check('native policy changes config filename only',p2==p3)
q2=read(c2['reviewed_frontier']['current_receiver_qualifications']['path']);q3=read(c3['reviewed_frontier']['current_receiver_qualifications']['path'])
check('all814 qualification IDs preserved',[v['record_id']for v in q2['qualifications']]==[v['record_id']for v in q3['qualifications']]and len(q3['qualifications'])==814)
add=read(a['source_addendum']['path']);rows={x['record_id']:x for x in add['rows']};changed=[]
for x,y in zip(q2['qualifications'],q3['qualifications']):
 if x==y:continue
 ident=x['record_id'];changed.append(ident);r=rows[ident]
 ks={k for k in set(x)|set(y)if x.get(k)!=y.get(k)}
 check('only admitted source extension '+ident,ks=={'previous_current_statement_before_source_addendum','current_guards','current_statement','current_next_exact_test','source_adapter_authority','evidence'})
 check('current statement retains exact prior and appends source '+ident,y['previous_current_statement_before_source_addendum']==x['current_statement']and y['current_statement']==x['current_statement']+' '+r['statement'])
 check('exact prior guards and next test retained '+ident,y['current_guards']==x['current_guards']+r['guards']and y['current_next_exact_test']==x['current_next_exact_test']+' '+r['next_test'])
 check('exact evidence prefix and new authority '+ident,y['evidence']==x['evidence']+r['evidence']+[a['source_addendum']]and y['source_adapter_authority']==r['authority'])
check('exact two changed rows',changed==['t425-integral-history-04','t425-root-89'])
check('no service native raw record promotion',a['new_native_ports']==a['new_records']==a['new_registry_services']==add['new_native_rules']==add['new_registry_services']==a['automatic_promotions']==0 and add['standalone_callable_constructors']==1 and add['original_source_actions_still_pending'])
ir=read(a['independent_review']['path']);check('fresh scoped review remains independent advisory',ir['status']=='PASS-SCOPE-QUALIFIED'and ir['root_adjudication_required']is True)
refs={}
def refs_in(o):
 if isinstance(o,dict):
  if {'path','bytes','sha256'}<=o.keys():refs[o['path']]={k:o[k]for k in ['path','bytes','sha256']}
  for v in o.values():refs_in(v)
 elif isinstance(o,list):
  for v in o:refs_in(v)
refs_in(add);refs_in(ir)
for k in ['current_source_adapter_addendum','current_source_context_addendum','current_work_evidence_addendum']:
 p=c3[k];check('new configuration addendum pin '+k,pin(p['path'])==p);refs_in(read(p['path']))
for path,p in refs.items():check('admitted addendum exact evidence '+path,pin(path)==p)
def commands(path):return [shlex.split(x)for b in re.findall(r'```bash\n(.*?)```',(R/path).read_text(),re.S)for x in b.splitlines()if x.strip()]
old=commands('theory425-search-manual-v2.md');new=commands(a['current_manual']['path']);normalized=[[s.replace('theory425-search-current-v2.json','theory425-search-current-v3.json')for s in c]for c in old]
check('14 unchanged recipes plus three literal additions',len(new)==17 and new[:14]==normalized)
check('two exact written queries and one request-mode standalone',new[-3][5:]==['query','t425-integral-history-04','--limit','1']and new[-2][5:]==['query','t425-root-89','--limit','1']and new[-1]==['python3','-B','campaign-code/theory425/root/integral_cochain_correction_v1.py','campaign-code/theory425/root/integral-cochain-correction-request-v1.json'])
before={p:pin(p)for p in refs}
def run(item):
 i,cmd=item;p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=180,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));out=O/('v3-recipe-'+str(i)+'-stdout.json');err=O/('v3-recipe-'+str(i)+'-stderr.txt');out.write_bytes(p.stdout);err.write_bytes(p.stderr)
 assert p.returncode==0,(cmd,p.stderr.decode())
 return dict(command=cmd,returncode=p.returncode,stdout=pin(str(out.relative_to(R))),stderr=pin(str(err.relative_to(R)))),json.loads(p.stdout)
with ThreadPoolExecutor(max_workers=3)as pool:result=list(pool.map(run,enumerate(new[-3:],15)))
for ident,(receipt,d)in zip(changed,result[:2]):
 m=d['matches'][0];expectedq=next(q for q in q3['qualifications']if q['record_id']==ident)
 check('actual query exact row and nonexecuting boundary '+ident,m['id']==ident and m['exact_address']is True and d['receiver_scope_binding']is False and d['native_checker_calls']==0)
 check('actual query exposes exact admitted current statement and guards '+ident,m['record']['statement']==expectedq['current_statement']and m['record']['current_receiver_qualification']==expectedq)
d=result[2][1]
check('standalone exact checked output',d==read('campaign-code/theory425/root/integral-cochain-correction-public-output-v1.json')and d['status']=='checked-instance'and d['native_composable']is False and d['automatic_promotions']==0)
check('standalone actual finite output dimensions and norm',len(d['integral_filler'])==1206 and len(d['coboundary'])==768 and d['boundary_l1_operator_norm']==72)
check('all source implementation caller and review bytes unchanged',all(pin(p)==v for p,v in before.items()))
for k in ['current_configuration','current_manual','current_qualifications']:check('final admission pin '+k,pin(a[k]['path'])==a[k])
report=dict(schema='Theory425IndependentDocumentationV3Review-v1',status='PASS-WITH-EXPLICIT-GUARDS',current_configuration=a['current_configuration'],current_manual=a['current_manual'],root_admission=pin('campaign-code/theory425/root/search-source-addendum-admission-v1.json'),independent_mathematical_review=a['independent_review'],checks=checks,actual_literal_recipe_calls=[x[0]for x in result],automatic_promotions=0,source_execution_credit=0,unchanged_native_and_registered_services=True,prior_v1_v2_receipts_retained=True,scope='Exact2 current qualifier extensions, unchanged prior metadata policy and132 statement correction, two actual public written queries and one literal standalone request. Mathematical adapter review belongs to separately pinned source reviewer. This publication review does not promote source claims, add a registered service or native port, or reexecute unchanged service/native implementations.')
(O/'documentation-v3-review-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(dict(status=report['status'],checks=len(checks),actual_recipes=3)))
