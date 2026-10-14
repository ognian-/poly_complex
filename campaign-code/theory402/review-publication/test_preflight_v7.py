"""Current exact blind-role, namespace and version routing tests; no publication."""
from pathlib import Path
from collections import Counter
import ast,copy,json,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory402/';P=R/D/'publication-prep';sys.path.insert(0,str(P))
import preflight_v7 as f

def need(ok,msg):
 if not ok:raise AssertionError(msg)
rows=[]
def reject(name,fn):
 try:fn()
 except (ValueError,AssertionError,KeyError,FileNotFoundError)as e:rows.append(dict(name=name,status='rejected',reason=str(e)));return
 raise AssertionError('Accepted hostile '+name)
path=f.blind_packet_path();need(path==D+'blind/advisory-v1.json','Did not select actual root blind packet')
refs=f.check_declared_packet_refs(path);need(len(refs)==19,'Actual blind inventory count differs')
decl=f.read(f.BLIND_NAMESPACE)
for key,value in [('namespace_inferred_at_runtime',True),('automatic_promotions',False),('schema','Unknown'),('namespace','unknown'),('reference_base',D+'blind'),('pin_occurrence_count',18)]:
 reject('namespace-'+key,lambda key=key,value=value:f.check_declared_packet_refs(path,declaration={**decl,key:value}))
for key in ['packet','root_blind_adjudication']:
 bad=copy.deepcopy(decl);bad[key]['sha256']='0'*64;reject('namespace-stale-'+key,lambda bad=bad:f.check_declared_packet_refs(path,declaration=bad))
bad=copy.deepcopy(decl);bad['pin_occurrences'][0]['reference']['bytes']+=1;reject('changed-literal-inventory',lambda:f.check_declared_packet_refs(path,declaration=bad))
reject('fake-copied-packet-name',lambda:f.check_declared_packet_refs(D+'blind/advisory-packet-v1.json'))
required=f.required_paths();need(D+'review-runtime/trajectory/evaluation-v2.json'in required and D+'review-runtime/trajectory/evaluation-v1.json'not in required,'Preflight did not select exact adopted trajectory')
need(D+'blind/advisory-packet-v1.json'not in required and path in required and f.BLIND_NAMESPACE in required,'Preflight blind paths guessed')
need(f.ADOPTION in required,'Missing explicit adoption requirement')
oldread=f.read;rootpath=D+'root/blind-adjudication-v1.json';root=f.read(rootpath)
for name,change in [('advisory-unadjudicated',lambda d:d.update(root_adjudicated=False)),('advisory-wrong-owner',lambda d:d.update(adjudicated_by='reviewer')),('advisory-wrong-role',lambda d:d['advisory'].update(path=D+'blind/advisory-packet-v1.json')),('advisory-stale-pin',lambda d:d['advisory'].update(sha256='0'*64))]:
 bad=copy.deepcopy(root);change(bad);f.read=lambda p:bad if p==rootpath else oldread(p)
 try:reject(name,f.blind_packet_path)
 finally:f.read=oldread

def guards(p):
 return Counter(ast.unparse(n)for n in ast.walk(ast.parse(p.read_text()))if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id=='require')
a,b=guards(P/'preflight_v6.py'),guards(P/'preflight_v7.py');removed=list((a-b).elements());need(len(removed)==1 and 'Namespace declaration is scoped to the actual blind packet'in removed[0],'Unexpected inherited guard replacement')
imports=[]
for before,after in [('publish_scoped_math_v12.py','publish_scoped_math_v13.py'),('assemble_records_v14.py','assemble_records_v15.py'),('finalize_continuity_v9.py','finalize_continuity_v10.py')]:
 need((P/after).read_text()==(P/before).read_text().replace('from preflight_v6 import','from preflight_v7 import'),'Nonimport change: '+after);imports.append(dict(before=f.pin(D+'publication-prep/'+before),after=f.pin(D+'publication-prep/'+after),only_change='Exact preflightv7 import'))
old=(P/'run_publication_v19.py').read_text();expected=old.replace('from preflight_v6 import','from preflight_v7 import').replace("'publish_scoped_math_v12.py'","'publish_scoped_math_v13.py'").replace("'assemble_records_v14.py'","'assemble_records_v15.py'").replace("'finalize_continuity_v9.py'","'finalize_continuity_v10.py'");need((P/'run_publication_v20.py').read_text()==expected,'Unexpected runner change')
result=dict(schema='Theory402PreflightV7Review-v1',status='PASS-ADVISORY',automatic_promotions=0,authoritative_writes=0,public_invocations=0,exact_blind_adjudication=f.pin(rootpath),actual_blind_packet=f.pin(path),namespace=f.pin(f.BLIND_NAMESPACE),blind_literal_reference_count=19,required_paths=required,original_require_guards=sum(a.values()),unchanged_require_guards=sum((a&b).values()),replaced_guard=removed,added_guards=list((b-a).elements()),import_only_changes=imports,hostile_count=len(rows),hostile_rejections=rows,implementation=f.pin(str(Path(__file__).resolve().relative_to(R))))
(R/D/'review-publication/preflight-validation-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps({k:result[k]for k in ['status','hostile_count','blind_literal_reference_count','original_require_guards','unchanged_require_guards']},indent=2))
