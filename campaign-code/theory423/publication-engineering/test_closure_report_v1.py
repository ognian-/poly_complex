"""Bounded checks for the exact closure report repair; no closure execution."""
from pathlib import Path
from hashlib import sha256
import ast,copy,difflib,importlib.util,json,re
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
E='campaign-code/theory423/publication-engineering/'
OLD=E+'finish_campaign_v9.py'
NEW='campaign-code/theory423/publication-staging/closure-report-v1/finish_campaign_v9.py'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def tree(p):return ast.parse((R/p).read_text())
def functions(t):return {x.name:x for x in t.body if isinstance(x,ast.FunctionDef)}
def dump(x):return ast.dump(x,include_attributes=False)
old,new=tree(OLD),tree(NEW);of,nf=functions(old),functions(new)
assert set(nf)==set(of)|{'trajectory_report_fields'}
unchanged=[]
for name in of:
 if name!='validate':assert dump(of[name])==dump(nf[name]);unchanged.append(name)
# Reverse precisely the two allowed validate edits and require identical AST.
v=copy.deepcopy(nf['validate'])
for node in ast.walk(v):
 if isinstance(node,ast.Constant) and node.value=='final-artifact-size-check-v2.json':node.value='final-artifact-size-check-v1.json'
 if isinstance(node,ast.For) and isinstance(node.iter,ast.Tuple) and any(isinstance(x,ast.Call)and isinstance(x.func,ast.Name)and x.func.id=='trajectory_report_fields'for x in node.iter.elts):
  node.iter.elts=[ast.Name(id='tc',ctx=ast.Load())if isinstance(x,ast.Call)and isinstance(x.func,ast.Name)and x.func.id=='trajectory_report_fields'else x for x in node.iter.elts]
assert dump(v)==dump(of['validate'])
assert [dump(x)for x in old.body if not isinstance(x,ast.FunctionDef)]==[dump(x)for x in new.body if not isinstance(x,ast.FunctionDef)]
spec=importlib.util.spec_from_file_location('closure422_report_proposal',R/NEW);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
old_size_path='campaign-code/theory423/root/final-artifact-size-check-v1.json';old_size_pin=pin(old_size_path)
adoption=m.read(m.ADOPTION);evaluation_ref=adoption['roles']['evaluation'];assert m.pin(evaluation_ref['path'])==evaluation_ref
tc=m.trajectory_check(m.read(evaluation_ref['path']));projected=m.trajectory_report_fields(tc)
assert projected['trajectory_check_result']==tc and projected['trajectory_check_result']is tc
assert {k:v for k,v in projected.items()if k!='trajectory_check_result'}=={k:v for k,v in tc.items()if k not in {'status','automatic_promotions'}}
def dict_keys(fn,var=None):
 if var is None:
  calls=[x.value for x in ast.walk(fn) if isinstance(x,ast.Return)and isinstance(x.value,ast.Call)and isinstance(x.value.func,ast.Name)and x.value.func.id=='dict']
 else:
  calls=[x.value for x in ast.walk(fn) if isinstance(x,ast.Assign)and any(isinstance(t,ast.Name)and t.id==var for t in x.targets)]
 assert len(calls)==1 and isinstance(calls[0],ast.Call)
 return [x.arg for x in calls[0].keywords]
partition_keys=dict_keys(functions(tree(E+'whole_binding_closure_v1.py'))['exact_partition'])
count_keys=dict_keys(nf['count_routing']);public_keys=dict_keys(nf['public_review_counts'])
out_keys=dict_keys(nf['validate'],'out');path_keys=dict_keys(nf['validate'],'paths')
def merger(fn):
 loops=[x for x in fn.body if isinstance(x,ast.For)and isinstance(x.iter,ast.Tuple)]
 assert len(loops)==1
 body=[copy.deepcopy(loops[0]),ast.Return(value=ast.Name(id='out',ctx=ast.Load()))]
 f=ast.FunctionDef(name='merge',args=ast.arguments(posonlyargs=[],args=[ast.arg(arg=k)for k in ['out','partition','counts','pc','tc','paths']],vararg=None,kwonlyargs=[],kw_defaults=[],kwarg=None,defaults=[]),body=body,decorator_list=[])
 ns=dict(need=m.need,pin=lambda p:dict(path=p,bytes=0,sha256='0'*64),trajectory_report_fields=m.trajectory_report_fields)
 exec(compile(ast.fix_missing_locations(ast.Module(body=[f],type_ignores=[])),str(R/NEW),'exec'),ns);return ns['merge']
old_merge,new_merge=merger(of['validate']),merger(nf['validate'])
out=dict.fromkeys(out_keys,0);out.update(status='PASS-WITH-EXPLICIT-GUARDS',automatic_promotions=0,goal_complete=False)
partition=dict.fromkeys(partition_keys,0);counts=dict.fromkeys(count_keys,0);pc=dict.fromkeys(public_keys,0);paths={k:'exact/'+k for k in path_keys}
collisions=[];seen=set(out)
for label,part in [('partition',partition),('counts',counts),('public',pc),('trajectory',tc),('paths',paths)]:
 if seen&part.keys():collisions.append(dict(part=label,keys=sorted(seen&part.keys())))
 seen|=part.keys()
assert collisions==[dict(part='trajectory',keys=['automatic_promotions','status'])]
checks=[]
def reject(label,fn):
 try:fn()
 except (ValueError,AssertionError):checks.append(label)
 else:raise AssertionError('Hostile accepted: '+label)
reject('exact-original-duplicate-failure',lambda:old_merge(copy.deepcopy(out),partition,counts,pc,tc,paths))
result=new_merge(copy.deepcopy(out),partition,counts,pc,tc,paths)
assert result['status']=='PASS-WITH-EXPLICIT-GUARDS' and result['automatic_promotions']==0 and result['goal_complete']is False
assert result['trajectory_check_result']==tc and all(result[k]==v for k,v in tc.items()if k not in {'status','automatic_promotions'})
for bad,label in [(dict(tc,status='FAIL'),'failed-trajectory'),(dict(tc,automatic_promotions=True),'boolean-promotion'),(dict(tc,automatic_promotions=0.0),'floating-promotion'),(dict(tc,automatic_promotions=1),'nonzero-promotion'),(dict(tc,trajectory_check_result={}), 'reserved-result-key')]:
 reject(label,lambda bad=bad:m.trajectory_report_fields(bad))
reject('missing-trajectory-status',lambda:m.trajectory_report_fields({k:v for k,v in tc.items()if k!='status'}))
for position,label,extra in [(1,'partition-shadow',{'status':'PASS'}),(2,'count-shadow',{'parents':0}),(3,'public-shadow',{'new_native_rules':0}),(4,'unrelated-trajectory-shadow',{'goal_complete':False}),(5,'path-shadow',{'canonical_records':'bad'})]:
 args=[copy.deepcopy(out),copy.deepcopy(partition),copy.deepcopy(counts),copy.deepcopy(pc),copy.deepcopy(tc),copy.deepcopy(paths)];args[position].update(extra)
 reject(label,lambda args=args:new_merge(*args))
flags=['clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor']
state=dict(campaign=423,successor_campaign=424,automatic_promotions=0,head='a'*40,upstream_head='a'*40,remote_head='a'*40,**{k:True for k in flags})
final=m.final_state_assertions(state);assert final['goal_complete']is False and final['eligible_for_tool_goal_completion']is False and final['enclosing_goal_completion_requires_aggregate_review']is True
for key in flags+['head','upstream_head','remote_head','automatic_promotions','successor_campaign']:
 bad=dict(state);bad[key]=False if key in flags else('b'*40 if key in {'head','upstream_head','remote_head'}else(1 if key=='automatic_promotions'else 423))
 reject('final-state-'+key,lambda bad=bad:m.final_state_assertions(bad))
assert pin(old_size_path)==old_size_pin
assert not m.APPLY and not m.PLANNED
report=dict(schema='Theory423ClosureReportRepairValidation-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,source=pin(OLD),staged=pin(NEW),actual_trajectory_evaluation=evaluation_ref,actual_trajectory_result=tc,exact_original_collisions=collisions,full_result_preserved=True,all_nonmetadata_fields_preserved=True,unchanged_functions=unchanged,all_existing_gate_function_asts_unchanged=True,validate_ast_only_size_namespace_and_report_projection_changed=True,unrelated_collision_guard_unchanged=True,hostile_rejections=checks,old_size_receipt_unchanged=old_size_pin,new_size_receipt='campaign-code/theory423/root/final-artifact-size-check-v2.json',full_validate_execution_pending_root=True,authoritative_paths_written=[],mathematical_execution_credit=0,source_execution_credit=0)
p=R/E/'closure-report-repair-validation-v1.json';raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw)
print(json.dumps(dict(validation=pin(str(p.relative_to(R))),hostile_rejections=len(checks),unchanged_functions=len(unchanged)),indent=2))
