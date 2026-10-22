"""Retry only the failed native query and the not-yet-run reviewed query."""
import json
import configured_commands_v1 as c

prefix=['python3','campaign-code/theory440/runtime/split_route_v1.py','run','--config',c.CONFIG,'--directory','/home/ogi-agent/github/poly_complex-theory439-independent-v2','--']
checks=[]
for label,args in [('combined-info',None),('combined-query',['query','Theory442','--limit','4']),('combined-reviewed-query',['query','Theory442','--reviewed-only','--limit','12'])]:
 v=json.loads((c.OUT/(label+'.stdout.json')).read_text()) if args is None else c.command(label,[*prefix,*args])
 assert v['configuration']==v['reviewed_configuration']==c.pin(c.CONFIG)
 assert v['inherited_configuration']==c.pin('theory439-search-current-v2.json') and v['native_contracts_unchanged'] and not v['new_filesystem_view_created']
 assert v['root_admission_pending'] is False and v['automatic_promotions']==0
 f=v['result']['reviewed_frontier']
 if label=='combined-info':assert f['records']==4389 and not f['native_execution']
 else:c.querycheck(f,12 if label=='combined-reviewed-query' else 4)
 if label=='combined-reviewed-query':assert v['inherited_execution'] is None
 else:assert v['inherited_execution']['current_native_admission_checked_before_and_after'] and v['inherited_execution']['automatic_promotions']==0
 checks.append({'label':label,'reviewed_configuration':v['reviewed_configuration'],'inherited_configuration':v['inherited_configuration'],'inherited_execution':v['inherited_execution'] is not None,'semantic_checked':True})
c.save('combined-semantic-checks.json',{'status':'PASS','checks':checks,'automatic_promotions':0})
