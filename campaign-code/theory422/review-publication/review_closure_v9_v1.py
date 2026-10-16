"""Independent append-only audit of the narrow closure-report metadata repair."""
from pathlib import Path
from hashlib import sha256
import argparse,ast,copy,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
OLD='campaign-code/theory422/publication-engineering/finish_campaign_v8.py';PROPOSED='campaign-code/theory422/publication-staging/closure-report-v1/finish_campaign_v9.py';CURRENT='campaign-code/theory422/publication-engineering/finish_campaign_v9.py'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def need(ok,m):
 if not ok:raise ValueError(m)
def put(name,value):
 p=D/name;b=(json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();need(len(b)<100_000_000,'Size cap');need(not p.exists()or p.read_bytes()==b,'Immutable review')
 if not p.exists():p.write_bytes(b)
 return pin(p)
def dump(n):return ast.dump(n,include_attributes=False)
def function(tree,name):return next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name==name)
def assigned_call_keys(fun,name):
 node=next(n for n in ast.walk(fun)if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id==name for t in n.targets));return {k.arg for k in node.value.keywords}
def returned_dict_keys(fun):
 node=next(n for n in ast.walk(fun)if isinstance(n,ast.Return)and isinstance(n.value,ast.Call)and isinstance(n.value.func,ast.Name)and n.value.func.id=='dict');return {k.arg for k in node.value.keywords}
def main(installed):
 path=CURRENT if installed else PROPOSED
 old=ast.parse((R/OLD).read_text());new=ast.parse((R/path).read_text());need(dump(function(new,'public_review_counts'))==dump(function(old,'public_review_counts')),'Public counter changed')
 class ReverseOnlyApprovedRepair(ast.NodeTransformer):
  def visit_Module(self,node):
   node.body=[n for n in node.body if not(isinstance(n,ast.FunctionDef)and n.name=='trajectory_report_fields')];return self.generic_visit(node)
  def visit_Constant(self,node):
   if node.value=='final-artifact-size-check-v2.json':node.value='final-artifact-size-check-v1.json'
   return node
  def visit_Call(self,node):
   if isinstance(node.func,ast.Name)and node.func.id=='trajectory_report_fields':
    need(len(node.args)==1 and isinstance(node.args[0],ast.Name)and node.args[0].id=='tc'and not node.keywords,'Unexpected trajectory projection use');return node.args[0]
   return self.generic_visit(node)
 normalized=ReverseOnlyApprovedRepair().visit(copy.deepcopy(new));need(dump(normalized)==dump(old),'Unexpected change outside exact report projection and size receipt version')
 nodes=[copy.deepcopy(function(new,n))for n in ['need','zero','pin','public_review_counts','checked_pin_tree','trajectory_report_fields']];ns=dict(R=R,PLANNED={},sha256=sha256);exec(compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),path,'exec'),ns)
 priorpath='campaign-code/theory422/review-publication/closure-schema-review-v1.json';prior=read(priorpath);ns['checked_pin_tree'](prior);tc=prior['trajectory_schema_check'];need(tc['status']=='PASS'and tc['automatic_promotions']==0,'Actual prior validated trajectory result')
 validation=function(new,'validate');outkeys=assigned_call_keys(validation,'out');pathkeys=assigned_call_keys(validation,'paths');partition_tree=ast.parse((R/'campaign-code/theory422/publication-engineering/whole_binding_closure_v1.py').read_text());partitionkeys=returned_dict_keys(function(partition_tree,'exact_partition'));countkeys=returned_dict_keys(function(new,'count_routing'))
 publicpath='campaign-code/theory422/review-publication-final/review-v1.json';public=read(publicpath);pub=read('theory422-scoped-math-publication-v1.json');registry=read('atlas-deltas/theory422/checked-source-services-v1.json')['services'];newids={s['id']for s in registry[298:]};pc=ns['public_review_counts'](public,newids,pub);ns['checked_pin_tree'](public)
 need(outkeys&tc.keys()=={'status','automatic_promotions'},'Actual collision differs');projection=ns['trajectory_report_fields'](tc);need(projection['trajectory_check_result']is tc and all(projection[k]==v for k,v in tc.items()if k not in {'status','automatic_promotions'}),'Trajectory result lost or changed');need(not({'status','automatic_promotions'}&projection.keys()),'Unqualified trajectory metadata')
 loop=next(n for n in validation.body if isinstance(n,ast.For)and isinstance(n.target,ast.Name)and n.target.id=='part');loopcode=compile(ast.fix_missing_locations(ast.Module(body=[copy.deepcopy(loop)],type_ignores=[])),path,'exec')
 def merge(result):
  env=dict(ns,out={k:'preserved-base-'+k for k in outkeys},partition={k:'partition-'+k for k in partitionkeys},counts={k:'count-'+k for k in countkeys},pc=pc,tc=result,paths={k:OLD for k in pathkeys});env['out'].update(status='PASS-WITH-EXPLICIT-GUARDS',automatic_promotions=0);exec(loopcode,env);return env['out']
 report=merge(tc);need(report['status']=='PASS-WITH-EXPLICIT-GUARDS'and report['automatic_promotions']==0 and report['trajectory_check_result']==tc,'Campaign/trajectory authority metadata changed')
 hostiles=[]
 for name,mut in [('failed-trajectory',lambda z:z.update(status='FAIL')),('boolean-promotion',lambda z:z.update(automatic_promotions=False)),('nonzero-promotion',lambda z:z.update(automatic_promotions=1)),('missing-promotion',lambda z:z.pop('automatic_promotions')),('reserved-nested-field',lambda z:z.update(trajectory_check_result={})),('unrelated-count-collision',lambda z:z.update(parents=63)),('unrelated-baseline-collision',lambda z:z.update(baseline_commit='fake')),('unrelated-path-collision',lambda z:z.update(publication='fake'))]:
  bad=copy.deepcopy(tc);mut(bad)
  try:merge(bad)
  except ValueError as e:hostiles.append(dict(name=name,rejected=True,reason=str(e)))
  else:raise ValueError('Hostile accepted '+name)
 preserved=[n.name for n in new.body if isinstance(n,ast.FunctionDef)and n.name not in ['validate','trajectory_report_fields']];need(all(dump(function(new,n))==dump(function(old,n))for n in preserved),'Substantive validator changed')
 evidence=dict(schema='Theory422IndependentClosureReportRepairReview-v1',status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,previous_full_schema_review=pin(priorpath),previous_helper=pin(OLD),reviewed_helper=pin(path),installed_helper_review=installed,exact_allowed_changes=['Add trajectory_report_fields retaining exact tc under trajectory_check_result and flattening only nonmetadata fields.','Pass the checked projection to the unchanged strict global report collision guard.','Append final-artifact-size-check-v2.json; keep v1 unchanged.'],entire_AST_equal_after_reversing_exact_allowed_changes=True,unchanged_functions=preserved,actual_collision_fields=['automatic_promotions','status'],campaign_status_preserved='PASS-WITH-EXPLICIT-GUARDS',nested_trajectory_status_preserved='PASS',exact_original_trajectory_check_preserved=True,actual_public_review=pin(publicpath),actual_public_review_counts=pc,actual_public_pin_tree_passed=True,strict_collision_guard_unchanged=True,hostile_rejections=hostiles,hostile_count=len(hostiles),implementation=pin(Path(__file__)),scope='Only changed closure report serialization and append-only receipt naming. Mathematical validators, public execution, original trajectory episodes, atlas/manual/config and authority remain unchanged. No public command was rerun.',substantive_research_effort=0,protected_paper_to_execution_effort=0)
 if installed:
  need((R/CURRENT).read_bytes()==(R/PROPOSED).read_bytes(),'Installed helper differs from reviewed proposal');evidence['proposal']=pin(PROPOSED);evidence['schema']='Theory422IndependentClosureSchemaReview-v2';evidence['current_closure_implementation']=pin(CURRENT);name='closure-schema-review-v2.json'
 else:name='closure-helper-v9-proposal-review-v1.json'
 ref=put(name,evidence);print(json.dumps(dict(status='PASS-ADVISORY',review=ref,unchanged_functions=len(preserved),hostiles=len(hostiles)),sort_keys=True))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--installed',action='store_true');a=p.parse_args();main(a.installed)
