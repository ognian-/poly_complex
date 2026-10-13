"""Controlled Theory398 capture with exact Theory397 closure and publication code.

The default plan reads reviewed candidate bytes. Capture and preview additionally
require their exact root-installed destinations. No mathematical admission,
actual closure, commit, push or campaign opening is performed by this adapter.
"""
from pathlib import Path
from hashlib import sha256
import argparse,ast,importlib.util,inspect,json,sys,os,tempfile
sys.path.insert(0,str(Path(__file__).resolve().parent))
from whole_binding_closure_v1 import pairs
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
MANIFEST_PATH=str((HERE/'successor-sources-v2.json').relative_to(ROOT))
manifest=json.loads((ROOT/MANIFEST_PATH).read_bytes())
PREVIOUS_TRANSITION={'path': 'campaign-code/theory397/closure-extension/transition_exact_closure_v2.py', 'bytes': 11469, 'sha256': '1e83a3639b80a2b69b89c195b611ad40fe2b630b3a169caf69b2a03e74392fbb'}

def need(ok,why):
 if not ok:raise ValueError(why)

def pin(path):
 target=ROOT/path;need(not Path(path).is_absolute()and target.resolve()==target and target.resolve().is_relative_to(ROOT)and not target.is_symlink(),'Literal contained dependency required')
 raw=target.read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def expected_destination(row):return dict(row['candidate'],path=row['destination'])

def check_dependencies(installed=False):
 need(pin(PREVIOUS_TRANSITION['path'])==PREVIOUS_TRANSITION,'Changed sealed transition predecessor')
 need(manifest['campaign']==398 and manifest['previous_campaign']==397 and manifest['automatic_promotions']==0,'Transition identity differs')
 for key in ('previous_transition','candidate_plan','exact_closure_helper','receipt_helper','controls'):
  need(pin(manifest[key]['path'])==manifest[key],'Changed transition dependency '+key)
 for row in manifest['code_roles']:
  need(pin(row['candidate']['path'])==row['candidate'],'Changed reviewed code candidate')
  target=ROOT/row['destination']
  if installed or target.exists():need(pin(row['destination'])==expected_destination(row),'Root-installed code differs or is missing')

check_dependencies()
spec=importlib.util.spec_from_file_location('theory398_before_exact_closure',ROOT/manifest['previous_transition']['path']);prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
base=prior.configured_base();original_preview=prior.original_preview
original_dynamic_counts=base.dynamic_counts

def campaign(n):need(type(n)is int and n==398,'Only unopened Theory398 is supported')

def role(name):return next(r for r in manifest['code_roles']if r['role']==name)

def engine(n):
 campaign(n);check_dependencies()
 outputs=prior.prior.engine(n)
 need(len(outputs)==12,'Inherited role inventory changed')
 for row in manifest['code_roles']:
  if row['role']=='serializer':continue
  previous=f'campaign-code/theory{n}/'+row['previous_destination_relative']
  need(previous in outputs,'Inherited role missing: '+previous);outputs.pop(previous)
  destination=f'campaign-code/theory{n}/'+row['successor_destination_relative']
  need(destination not in outputs,'Successor role collision')
  text=prior.translate_397((ROOT/row['candidate']['path']).read_text(),n)
  if row['role']=='closure':
   text=text.replace('campaign-code/theory398/publication-engineering/closure_receipt_views_v1.py','campaign-code/theory398/closure-prep/closure_receipt_views_v1.py')
  ast.parse(text);outputs[destination]=text.encode()
 for key,destination in [('receipt_helper','closure-prep/closure_receipt_views_v1.py'),('exact_closure_helper','closure-extension/whole_binding_closure_v1.py')]:
  path=f'campaign-code/theory{n}/'+destination;need(path not in outputs,'Helper role collision')
  text=prior.translate_397((ROOT/manifest[key]['path']).read_text(),n);ast.parse(text);outputs[path]=text.encode()
 need(len(outputs)==14 and all(len(raw)<1_000_000 for raw in outputs.values()),'Exact engine role/size bound changed')
 need(not any(p.endswith('blind-reference-namespace-v1.json')for p in outputs),'Future blind namespace must be fresh')
 return outputs

def operative_coverage(scope,view,coverage,life):
 """Derive a pending view from every opening investigation plus exact closures."""
 live=pairs(view['operative_pairs'],'Closing pending',False);done=pairs(view['completed_local_pairs'],'Closing completed',False)
 historical=pairs(view['all_historical_pairs'],'Historical',False)
 need(not live&done and live|done==historical,'Closing partition is not exact')
 completed=pairs(life['completed_bindings'],'Closing lifecycle')
 need(completed==done,'Closing lifecycle differs')
 freeze=scope['actual_theory397_successor_freeze'];count=freeze['new_whole_binding_closures']
 need(type(count)is int and 0<=count<=len(life['completed_bindings']),'Invalid newly completed count')
 additions=life['completed_bindings'][-count:]if count else[]
 new=pairs(additions,'Current admitted closures')
 observed=pairs(coverage['rows'],'All closing campaign investigations')
 need(new<=done and observed==live|new and not live&new,'Current investigations do not equal pending plus exact admitted closures')
 need(all(r['facet_closed']is((r['commitment_id'],r['facet_id'])in new)and r['broader_parent_closed']is False for r in coverage['rows']),'Coverage authority differs from exact closure set')
 need((freeze['operative_facets'],freeze['operative_bindings'],freeze['completed_local_bindings'])==(len({f for p,f in live}),len(live),len(done)),'Closing scope counts differ')
 rows=[r for r in coverage['rows']if(r['commitment_id'],r['facet_id'])in live]
 active=sum(len(r['all_context_indices'])for r in rows)
 need(active==freeze['active_context_occurrences'],'Actual pending context references differ')
 need(coverage['historical_contexts']==freeze['full_context_occurrences'] and coverage['active_contexts']+coverage['completed_input_contexts']==coverage['historical_contexts'],'Historical context partition differs')
 need(sum(len(r['all_context_indices'])for r in coverage['rows'])==coverage['active_contexts'],'Opening investigation context count differs')
 result=dict(coverage,rows=rows,schema='Theory397SuccessorOperativeReceiverCoverage-v1',bindings=len(live),facets=len({f for p,f in live}),active_contexts=active,completed_input_contexts=coverage['historical_contexts']-active,opening_binding_investigations=len(observed),projection_omitted_completed_bindings=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],literal_reference=r['literal_reference'])for r in additions],projection_authority='Exact derived pending view only. Every row and literal context reference is unchanged; original all-investigation coverage and exact completion admission remain evidence. No mathematical promotion.')
 return result

def dynamic_counts(scope,view,coverage,portfolio,sources,life,records):
 projected=operative_coverage(scope,view,coverage,life)
 return original_dynamic_counts(scope,view,projected,portfolio,sources,life,records)

def execution_dependencies():
 check_dependencies(installed=True)
 return dict(closure_implementation=expected_destination(role('closure')),closure_receipt_helper=manifest['receipt_helper'],exact_binding_closure_helper=manifest['exact_closure_helper'],publication_implementations=[expected_destination(row)for row in manifest['code_roles']if row['role']not in('closure','serializer')],reviewed_transition_sources=pin(MANIFEST_PATH),transition_implementation=pin(str(Path(__file__).resolve().relative_to(ROOT))))

def declared_verifier(n,validation):
 campaign(n);deps=execution_dependencies()
 for key in ('closure_implementation','closure_receipt_helper','exact_binding_closure_helper'):
  need(validation[key]==deps[key],'Actual predecessor closure dependency differs: '+key)
 return deps['closure_implementation']['path']

def predecessor_verifier(n,pointer):
 receipt=base.read(pointer['actual_clean_closure']);validation=base.read(receipt['validation'])
 return declared_verifier(n,validation)

def replace_once(text,old,new):
 need(text.count(old)==1,'Capture source anchor changed');return text.replace(old,new)

PROJECTION_PATH='captures-v1/theory398/operative-receiver-coverage-v1.json'
PROJECTION_CAP=100_000_000

def store_projection(path,raw):
 """The sole large capture artifact: immutable uncompressed exact pending view."""
 need(path==PROJECTION_PATH,'Large-artifact storage is limited to the exact operative projection')
 need(type(raw)is bytes and len(raw)<PROJECTION_CAP,'Projection must be bytes strictly below decimal100MB')
 root=Path(base.ROOT);out=Path(base.OUT)
 need(out==root/'campaign-code/theory395-398/engineering' and out.resolve()==out,'Exact nonsymlink engineering directory required')
 target=out/path
 need(target.resolve()==target and target.is_relative_to(out) and not target.is_symlink(),'Contained nonsymlink projection required')
 def checked_pin():
  need(target.resolve()==target and not target.is_symlink(),'Projection changed before pin')
  result=base.pin(target)
  need(result==dict(path=str(target.relative_to(root)),bytes=len(raw),sha256=sha256(raw).hexdigest()),'Stored projection bytes changed during final pin')
  need(target.resolve()==target and not target.is_symlink(),'Projection changed after pin')
  return result
 if target.exists():
  need(target.is_file()and target.read_bytes()==raw,'Immutable projection already differs')
  return checked_pin()
 target.parent.mkdir(parents=True,exist_ok=True)
 need(target.parent.resolve()==target.parent and target.resolve()==target and not target.is_symlink(),'Projection path changed during directory creation')
 fd,temp=tempfile.mkstemp(prefix='.'+target.name+'.',dir=target.parent)
 try:
  with os.fdopen(fd,'wb')as stream:stream.write(raw);stream.flush();os.fsync(stream.fileno())
  try:os.link(temp,target)
  except FileExistsError:
   need(not target.is_symlink()and target.resolve()==target and target.is_file()and target.read_bytes()==raw,'Concurrent immutable projection differs')
 finally:os.unlink(temp)
 return checked_pin()

def configured_base():
 check_dependencies(installed=True)
 base.engine=engine;base.campaign=campaign;base.predecessor_verifier=predecessor_verifier;base.dynamic_counts=dynamic_counts
 source=inspect.getsource(prior.prior.original.imported_original_capture())
 source=source.replace('captures-v10/','captures-v1/').replace('staging-v10/','staging-v1/')
 source=replace_once(source,'    outputs=engine(n)','    dependencies=execution_dependencies()\n    outputs=engine(n)')
 source=replace_once(source,"    pointer_ref=store(f'captures-v1/theory{n}/predecessor-pointer-v1.json',encode(pointer))", "    projection=operative_coverage(scope,view,coverage,life)\n    projection['opening_investigation_coverage']=pointer['current_receiver_coverage']\n    projection['exact_completed_lifecycle']=inputs['local_debt_lifecycle']\n    projection_ref=store_projection(f'captures-v1/theory{n}/operative-receiver-coverage-v1.json',(json.dumps(projection,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\\n').encode())\n    pointer_ref=store(f'captures-v1/theory{n}/predecessor-pointer-v1.json',encode(pointer))")
 source=replace_once(source,"    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)","    captured['actual_predecessor_execution_dependencies']=dependencies\n    captured['opening_investigation_coverage']=pointer['current_receiver_coverage']\n    captured['successor_coverage_projection']=projection_ref\n    captured['inputs']['current_coverage']=projection_ref\n    need(execution_dependencies()==dependencies,'Execution dependencies changed during capture')\n    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)")
 source=replace_once(source,'actual_clean_predecessor=final_ref,outputs=staged,','actual_clean_predecessor=final_ref,actual_predecessor_execution_dependencies=dependencies,outputs=staged,')
 base.execution_dependencies=execution_dependencies;base.operative_coverage=operative_coverage;base.store_projection=store_projection
 exec(compile(source,str(Path(__file__).resolve())+':reviewed-capture','exec'),base.__dict__)
 return base

def preview(n,request):
 campaign(n);current=configured_base()
 capture_manifest=current.read(str((current.OUT/f'captures-v1/theory{n}/capture-manifest-v1.json').relative_to(ROOT)))
 deps=execution_dependencies();need(capture_manifest['actual_predecessor_execution_dependencies']==deps,'Capture implementation provenance differs')
 capture=current.read(capture_manifest['outputs'][f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']['preview'])
 need(capture['actual_predecessor_execution_dependencies']==deps,'Predecessor implementation provenance differs')
 return original_preview(n,request)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('stage',choices=['plan','capture','preview'],nargs='?',default='plan');ap.add_argument('--campaign',type=int,required=True);ap.add_argument('--request');a=ap.parse_args();campaign(a.campaign)
 if a.stage=='plan':
  outputs=engine(a.campaign)
  result=dict(schema='Theory398ExactClosureTransitionPlan-v1',status='ENGINE-PLAN-ONLY',campaign=398,engine_roles=14,generated_files=[dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())for p,raw in outputs.items()],actual_campaign_opened=False,repository_writes=0,automatic_promotions=0,actual_predecessor_closure_expected=expected_destination(role('closure')),root_install_required_before_capture=True)
 elif a.stage=='capture':result=configured_base().capture(a.campaign)
 else:need(a.request,'Root opening request required');result=preview(a.campaign,a.request)
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
