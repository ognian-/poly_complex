"""Fresh bounded static/synthetic v3 checks; no Source/cache/global calls."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import ast
import contextlib
import difflib
import importlib.util
import io
import json
import sys
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;ROOT=O.parents[2]
def load(name,p):
 spec=importlib.util.spec_from_file_location(name,p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
M=load('narrow_late_helper_v3',O/'publication-late-backlog-extension-v3.py')
old=load('preserved_late_helper_v2',O/'publication-late-backlog-extension-v2.py')
prefix=(O/'publication-late-backlog-engineering-test-v2.py').read_text().split('\nf=fixture();')[0]
ns={'__file__':str(O/'publication-late-backlog-engineering-test-v2.py')}
exec(compile(prefix,'late-static-synthetic-fixture-prefix','exec'),ns)
ns['M']=M
fixture,run,actual_pin=ns['fixture'],ns['run'],ns['actual_pin']
checks=[]
def check(c,m):
 if not c:raise AssertionError(m)
 checks.append(dict(check=m,status='PASS'))
def rebind(f):
 f[0][f[6]['path']]=M.data(f[5]);f[6].update(M.pin(f[6]['path'],f[0][f[6]['path']]))
 f[7]['closed_owners_receipt']=deepcopy(f[6]);f[7]['full_source293']=deepcopy(f[5]['full_source293'])
 f[0][f[8]['path']]=M.data(f[7]);f[8].update(M.pin(f[8]['path'],f[0][f[8]['path']]))
def mutate_full(f,change):
 r=f[5]['full_source293'];d=json.loads(f[0][r['path']]);change(d,f);f[0][r['path']]=M.data(d);r.update(M.pin(r['path'],f[0][r['path']]));rebind(f)
def qualified_fixture():
 f=fixture()
 portfolio=json.loads(ns['read_actual'](M.SOURCE293_INPUT_PINS['portfolio']['path']))
 def qualify(d,f):
  d.update(schema='Theory368CompactProspectivePortfolio-v1:ExecutionReceipt',native_checker_calls=0,uncaptured_branches=0,
   portfolio=deepcopy(M.SOURCE293_INPUT_PINS['portfolio']),freeze=deepcopy(M.SOURCE293_INPUT_PINS['freeze']),
   runtime_configuration=deepcopy(M.SOURCE293_INPUT_PINS['runtime_configuration']),runtime_review=deepcopy(M.SOURCE293_INPUT_PINS['runtime_review']),
   requests=[dict(request_id=r['request_id']) for r in portfolio['requests']])
 mutate_full(f,qualify)
 return f
f=qualified_fixture();before=deepcopy(f[1:9]);newout,newreport,newcurrent,newtarget=run(f)
check(f[1:9]==before,'Pure v3 helper leaves synthetic inputs unchanged')
check(len(newout)==92 and newreport['planned_outputs']==92,'Exact92 synthetic output plan preserved')
ns['M']=old
oldout,oldreport,oldcurrent,oldtarget=run(f)
ns['M']=M
check((newout,newreport,newcurrent,newtarget)==(oldout,oldreport,oldcurrent,oldtarget),'Correct qualified input produces byte-identical v2/v3 output/history/target/report')
check(newtarget['new_counts']==dict(nodes=139,edges=292,higher_cells=0,proof_routes=118,residual_signatures=118) and newreport['contexts']==1035 and newreport['total_question_nodes']==70,'Exact atlas/context counts unchanged; no added science/native counts')
check(newout[M.HISTORY]==f[1][M.FINAL] and newout[M.HISTORY_CONTEXT]==f[1][M.CONTEXT] and newout[M.ORIGINAL_PUBLICATION]==f[1][M.PUBLICATION],'Historical manifest/context/original candidate exact bytes preserved')
pub=json.loads(newout[M.HISTORY_PUBLICATION]);originalpub=json.loads(f[1][M.PUBLICATION])
check({k:v for k,v in pub.items() if k not in {'final_atlas','question_context'}}=={k:v for k,v in originalpub.items() if k not in {'final_atlas','question_context'}},'History rebase changes only two named fields')
check(pub['final_atlas']==M.pin(M.HISTORY,newout[M.HISTORY]) and pub['question_context']==M.pin(M.HISTORY_CONTEXT,newout[M.HISTORY_CONTEXT]),'Rebased history named physicalpins exact path/bytes/SHA')
for q in json.loads(newout[M.BACKLOG])['questions']:
 check(q['authority_class']=='pending-research-question' and q['status']=='pending' and q['semantic_executable'] is False and q['new_native_ports']==0 and q['full_parent_closed'] is False,'Each late question remains pending, nonnative, unclosed: '+q['id'])
#Unchanged continuity implementation and original pin references => the pinned
#actual generic1035/1508 receipt remains valid for that unchanged function.
def functions(p):return {n.name:ast.dump(n,include_attributes=False) for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)}
a=functions(O/'publication-late-backlog-extension-v2.py');b=functions(O/'publication-late-backlog-extension-v3.py')
changed=sorted(k for k in a if a[k]!=b[k])
check(changed==['extend_unpublished_late_plan','validate_execution'],'Only two intended helper functions changed; API and continuity implementation untouched')
check(a['extend_successor_questions']==b['extend_successor_questions'] and a['validate_admission']==b['validate_admission'],'Exact admission and operative append-only functions preserved')
e=json.loads((O/'publication-late-backlog-engineering-receipt-v2.json').read_text());boundary=json.loads((O/'publication-late-backlog-boundary-receipt-v1.json').read_text())
check(e['helper']==actual_pin('campaign-code/theory368/postchange/publication-late-backlog-extension-v2.py') and boundary['helper']==e['helper'],'Preserved engineering/boundary receipts bind exact unchanged v2 baseline')
check(e['contexts']==1035 and e['current_facets']==228 and e['original_historical_variants_preserved']==1508 and e['late_exact_parent_bindings']==16 and e['actual_global_publication'] is False,'Actual in-memory continuity receipt scope and authority accurately preserved')
rejections=[]
def reject(label,change):
 f=qualified_fixture();change(f);rebind(f)
 try:run(f)
 except ValueError as err:rejections.append(dict(case=label,rejection=str(err)));check(True,'Rejected rebound synthetic control: '+label)
 else:raise AssertionError('Forbidden case accepted: '+label)
def change_pub_bytes(f):
 d=json.loads(f[1][M.PUBLICATION]);d['final_atlas']['bytes']+=1;f[1][M.PUBLICATION]=M.data(d)
def change_context_bytes(f):
 d=json.loads(f[1][M.PUBLICATION]);d['question_context']['bytes']+=1;f[1][M.PUBLICATION]=M.data(d)
reject('same-SHA wrong old atlas byte count',change_pub_bytes)
reject('same-SHA wrong old context byte count',change_context_bytes)
reject('old v1 portfolio instead of required frozen v2',lambda f:mutate_full(f,lambda d,f:d.update(portfolio=actual_pin('campaign-code/theory368/scope-design/prospective-portfolio-v1.json'))))
reject('different complete293 IDs',lambda f:mutate_full(f,lambda d,f:d.update(requests=[dict(request_id='OTHER-'+str(i)) for i in range(293)])))
reject('same293 ID set reversed order',lambda f:mutate_full(f,lambda d,f:d['requests'].reverse()))
reject('duplicate293 request ID',lambda f:mutate_full(f,lambda d,f:d['requests'][-1].update(request_id=d['requests'][0]['request_id'])))
for field,value in [('schema','wrong'),('uncaptured_branches',1),('native_checker_calls',1),('native_constructor_calls',1),('pending_request_ids',['pending']),('all_actual_owners_closed',False),('all_frozen_requests_executed_with_complete_branch_capture',False),('request_count',292),('actual_backend','theory367_live_search_current')]:
 reject('full293 changed '+field,lambda f,k=field,v=value:mutate_full(f,lambda d,f:d.update({k:v})))
def different_freeze(f):
 d=json.loads(ns['read_actual'](M.SOURCE293_INPUT_PINS['freeze']['path']));path='SYNTHETIC/another-freeze.json';f[0][path]=M.data(d);ref=M.pin(path,f[0][path]);mutate_full(f,lambda d,f:d.update(freeze=ref))
reject('same freeze payload at another path',different_freeze)
for field in ['runtime_configuration','runtime_review']:
 reject('full293 missing '+field,lambda f,k=field:mutate_full(f,lambda d,f:d.pop(k)))
for key in ['ready','runtime_configuration','runtime_review','freeze']:
 def changed_read(f,k=key):
  path=M.SOURCE293_INPUT_PINS[k]['path'];d=json.loads(ns['read_actual'](path));d['SYNTHETIC-midrun-byte-mutation']=True;f[0][path]=M.data(d)
 reject('exact frozen '+key+' physical bytes change',changed_read)
reject('active root Source owner',lambda f:f[5].update(active_source_owner_count=1))
reject('unaccounted root Source owner',lambda f:f[5].update(closed_source_owner_ids=[]))
reject('missing root execution authorization',lambda f:f[7].update(publication_plan_authorized=False))
#Preserve incoming-reference whitelist, including conventional forms.
for name,obj in [('path-sha',lambda f:dict(evidence=M.pin(M.CONTEXT,f[1][M.CONTEXT]))),('parent-manifest',lambda f:dict(parent_manifest=M.FINAL,parent_manifest_sha256=M.pin(M.FINAL,f[1][M.FINAL])['sha256'])),('file-sha',lambda f:dict(path=M.CONTEXT,file_sha256=M.pin(M.CONTEXT,f[1][M.CONTEXT])['sha256']))]:
 reject('incoming immutable canonical '+name+' outside whitelist',lambda f,build=obj:f[1].update({'SYNTHETIC/unchanged-output-77':M.data(build(f))}))
check(not [m for m in sys.modules if m.startswith('apoly') or 'live_search' in m or m.rsplit('.',1)[-1] in {'theory323_source','theory323_cache','theory258_search','persistent_federated_atlas'}],'Review imported zero Source/cache/index/global modules')
text=''.join(difflib.unified_diff((O/'publication-late-backlog-extension-v2.py').read_text().splitlines(True),(O/'publication-late-backlog-extension-v3.py').read_text().splitlines(True),fromfile='publication-late-backlog-extension-v2.py',tofile='publication-late-backlog-extension-v3.py'))
with (O/'current-watch-draft-late-helper-v3-v2-diff-v1.patch').open('x') as stream:stream.write(text)
result=dict(schema='Theory368LateHelperFocusedStaticSyntheticReview-v1',advisory_only=True,status='PASS',root_adoption_required=True,actual_Source_queries=0,actual_Source_instances=0,actual_global_publication=False,actual_atlas_materialization=False,actual_successor_freeze=False,actual_closed_owner_receipt_supplied=False,automatic_promotions=0,synthetic_root_closure_not_evidence=True,helper=actual_pin('campaign-code/theory368/postchange/publication-late-backlog-extension-v3.py'),previous_helper=actual_pin('campaign-code/theory368/postchange/publication-late-backlog-extension-v2.py'),pre_fix_controls=actual_pin('campaign-code/theory368/postchange/current-watch-draft-late-helper-pre-fix-controls-v1.json'),expected=actual_pin('campaign-code/theory368/postchange/current-watch-draft-late-helper-skeptical-expected-v1.json'),current_review=actual_pin(str(Path(__file__).relative_to(ROOT))),diff=actual_pin('campaign-code/theory368/postchange/current-watch-draft-late-helper-v3-v2-diff-v1.patch'),checks=checks,check_count=len(checks),rejected_cases=rejections,synthetic_output_bytes_identical_for_valid_input=True,synthetic_output_count=92,operative_continuity_function_AST_identical=True,referenced_actual_generic_inventory_receipt=actual_pin('campaign-code/theory368/postchange/publication-late-backlog-engineering-receipt-v2.json'),conserved_inventory=dict(original_parents=63,original_historical_variants=1508,operative_incidences=1035,current_facets=228,late_questions=3,late_parent_bindings=16),inventory_scope='Reused pinned actual generic full_inventory result only for byte-identical unchanged continuity/admission functions; publication/gate controls are synthetic. No actual whole successor is saved.',remaining_debt=['Root review/adoption of helper-v3 and exact Source qualification pins','Actual complete Source293 closed receipt plus complete owner inventory and exact root execution seal','Actual92-output publication/install/full current checks/watches','Authoritative successor append and coverage/closure checker before campaign completion'])
p=O/'current-watch-draft-late-helper-focused-receipt-v1.json'
with p.open('xb') as stream:stream.write(json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False).encode()+b'\n')
print(json.dumps(dict(status='PASS',checks=len(checks),rejections=len(rejections),synthetic_outputs=92,actual_Source_queries=0,receipt=actual_pin(str(p.relative_to(ROOT))))))
