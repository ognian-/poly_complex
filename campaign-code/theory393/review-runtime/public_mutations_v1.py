from common_v1 import *
import sys,copy
sys.path.insert(0,str(R/'apoly'))
import checked_source_service_qualified as q
import checked_source_service as core
cfg=read(str((D/'search-current-frozen-v1.json').relative_to(R)));reg=read(cfg['checked_source_services']['manifest']['path']);rows=reg['services'];checks=[]
for name,field,alter in [('implementation-sha','implementation',lambda p:p.update(sha256='0'*64)),('dependency-bytes','dependencies',lambda p:p.__setitem__('bytes',p['bytes']+1))]:
 doc=copy.deepcopy(reg);row=next(r for r in doc['services']if r['id']=='t387-integral-chain-metric');target=row[field]if field=='implementation'else row[field][0];alter(target);manifest=freeze('hostile-'+name+'-registry-v1.json',doc);bad=copy.deepcopy(cfg);bad['checked_source_services']['manifest']=manifest;config=freeze('hostile-'+name+'-config-v1.json',bad)
 try:q.load(R/config['path']);raise AssertionError('public changed metadata admitted')
 except ValueError as e:
  assert 'exceeds its admitted boundary'in str(e);checks.append(dict(case=name,configuration=config,status='rejected',reason=str(e),checker_calls=0))
reg2=read('campaign-code/theory393/root/proposed-service-registry-v2.json')
for row in reg2['services'][186:]:
 payload=read(row['positive_example']['path']);payload['padding']='x'*row['max_input_bytes']
 try:core.execute(row,payload);raise AssertionError('oversized input accepted')
 except ValueError as e:checks.append(dict(case=row['id']+'-oversize',status='rejected',reason=str(e),checker_calls=0))
freeze('public-mutation-review-v1.json',dict(schema='Theory393PublicMutationBoundaryReview-v1',status='PASS',checks=checks,qualification='Public qualified.load verifies root decision hashes, then all implementation/dependency pins. Low-level core.execute presumes a verified service row and is not by itself an admission/pin validator.',early_harness_observation='An initial candidate core-only digest-mutation probe returned checked because core.execute does not inspect metadata digests. This was a mistaken harness boundary assumption; the actual qualified loader rejects both mutations before subprocess execution. No changed authoritative file or successful public bypass occurred.',automatic_promotions=0))
print('PASS',len(checks))
