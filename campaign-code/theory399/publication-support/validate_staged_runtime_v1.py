"""Read-only check of staged receipts against installed399 publication consumers."""
from runtime_support_v1 import *
import ast,importlib.util

def main():
 m=read('runtime-install-manifest-v1.json');mapped={v['destination_pin']['path']:v for v in m['outputs'].values()}
 def raw(p):
  if p in mapped:
   r=mapped[p];b=core.read_pin(r['preview']);need(dict(r['preview'],path=p)==r['destination_pin'],'Staged destination byte pin differs');return b
  return (R/p).read_bytes()
 def localpin(p):
  b=raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 def localread(p):return json.loads(raw(p))
 seen=set()
 def refs(v):
  if isinstance(v,dict):
   if {'path','bytes','sha256'}<=v.keys():
    key=tuple(v[k]for k in ('path','bytes','sha256'))
    if key not in seen:
     need(localpin(v['path'])=={k:v[k]for k in ('path','bytes','sha256')},'Changed nested staged evidence: '+v['path']);seen.add(key)
   for x in v.values():refs(x)
  elif isinstance(v,list):
   for x in v:refs(x)
 for row in mapped.values():refs(localread(row['destination_pin']['path']))
 e='campaign-code/theory399/review-runtime/trajectory/evaluation-v1.json';q='campaign-code/theory399/review-runtime/trajectory/publication-qualification-v1.json';ev=localread(e)
 helper=R/'campaign-code/theory399/publication-engineering/closure_receipt_views_v1.py';s=importlib.util.spec_from_file_location('actual399_closure_views',helper);mod=importlib.util.module_from_spec(s);s.loader.exec_module(mod);result=mod.current_trajectory_check(ev)
 source=R/'campaign-code/theory399/publication-prep/assemble_records_v13.py';tree=ast.parse(source.read_text());functions=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in ('qualify_trajectory_display_legacy','qualify_trajectory_display')]
 need(len(functions)==2,'Actual publication qualifier functions changed');namespace=dict(require=need,pin=localpin,read=localread,raw_bytes=raw,check_refs=refs)
 exec(compile(ast.Module(body=functions,type_ignores=[]),str(source)+':pure-qualifier','exec'),namespace)
 displayed,runtime=namespace['qualify_trajectory_display'](ev,localpin(e),localread(q),localpin(q));need(displayed['policy_results']==ev['policy_results'],'Publication changed policy arithmetic')
 review=localread('campaign-code/theory399/review-runtime/review-v1.json');cp=localread(review['reviewed_contracts']['path']);reg=localread(review['proposed_service_registry']['path']);cap=json.loads((R/'campaign-code/theory399/prep/predecessor-capture-v1.json').read_bytes());old=json.loads(core.read_pin(cap['checked_service_prefix']))
 need(reg['services']==old['services']+cp['services'],'Candidate registry exact prefix or current rows differ');need(review['total_services']==len(reg['services'])and review['new_services']==len(cp['services']),'Review service counts differ')
 save('runtime-staging-validation-v1.json',dict(schema='Theory399StagedRuntimeConsumerValidation-v1',status='PASS',automatic_promotions=0,install_manifest=pin(D/'runtime-install-manifest-v1.json'),actual_closure_consumer=pin(helper),actual_publication_consumer=pin(source),closure_view=result,qualified_runtime=runtime,all_staged_nested_pins_verified=True,exact_inherited200_service_rows_preserved=True,authority_writes_performed=False,root_admission_required=True,implementation=pin(__file__)))
 print('PASS actual399 closure and publication consumers, exact staged pins/registry')
if __name__=='__main__':main()
