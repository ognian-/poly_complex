"""Compatibility check of proposed434 retrieval against pinned433 records only.
Not a final434 runtime admission; it supplies no new mathematical examples.
"""
from common_v1 import *
import importlib.util,time
P=OWN+'frontend-staging/apoly/reviewed_frontier_qualified_434.py'
def run():
 start=time.monotonic();s=Store();cfg=s.read('theory433-search-current-v1.json');cfg=copy.deepcopy(cfg);cfg['reviewed_frontier']['entrypoint']='apoly/reviewed_frontier_qualified_434.py'
 spec=importlib.util.spec_from_file_location('proposed_frontend434',ROOT/P);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 owner=module.QualifiedReviewedFrontier(cfg);checks=[]
 try:
  info=owner.info();need(info['records']==4286,'Actual433 record total differs')
  for ident in ['t433-root-C49-rational-projectors-CM15-boundary','t433-geometry-theta','t433-integral-work2']:
   result=owner.get(ident);need(result['found'] and result['record']['id']==ident,'Lost historical record');checks.append(dict(test='literal:'+ident,status='PASS'))
  result=owner.get('unregistered434-fixture');need(result['found'] is False,'Unknown exact ID was inferred');checks.append(dict(test='bounded-absence',status='PASS'))
  result=owner.query('curve period orientation',2);need(result['library_records']==4286 and len(result['matches'])<=2,'Non-ID query changed library');checks.append(dict(test='non-id-query',status='PASS'))
  for label,query,limit in [('empty','',1),('boolean-limit','curve',True),('zero-limit','curve',0),('oversize','x'*4097,1)]:
   try:owner.query(query,limit)
   except ValueError:checks.append(dict(test=label,status='PASS',result='refused'))
   else:raise AssertionError('Invalid query accepted')
  owner.verify()
 finally:owner.close()
 try:owner.get('t433-integral-work2')
 except ValueError:checks.append(dict(test='closed-owner',status='PASS',result='refused'))
 else:raise AssertionError('Closed owner accepted')
 s.finish()
 return dict(schema='Theory434ProposedFrontendBaselineCompatibility-v1',status='PASS',checks=checks,baseline=pin('theory433-search-current-v1.json'),implementation=pin(P),records=4286,elapsed_seconds=round(time.monotonic()-start,3),authority='Read-only434 proposal on pinned433 corpus; final434 installed validation remains required',automatic_promotions=0)
if __name__=='__main__':print(json.dumps(write_owned(OWN+'frontend-baseline-compatibility-v1.json',run()),indent=2))
