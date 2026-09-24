"""Freeze the main-reviewed disjoint history packet; no theorem promotion."""
import json,time
from collections import Counter
from theory257_adjudication import selected,install,json_data,file_sha,ROOT
from theory257_role_kernels import RoleKernels,require

def build():
    began=time.time();rows=selected();k=RoleKernels(rows)
    allocation='adjudication/theory257/incidence-tail-allocation-v1.json'
    ids=set(k.sources.data(allocation)['record_ids'])
    chosen=[r for r in rows if r['record_id'] in ids and r['collection']=='proof_routes' and r['stratum']!='canonical-base']
    require(len(chosen)==338,'disjoint route allocation changed')
    code='apoly/theory257_role_kernels.py';k.sources.raw(code)
    records=[k.adjudicate_history(r) for r in chosen]
    unresolved=[(r['record_id'],r.get('reason')) for r in records if not r['record_role_verified']]
    require(not unresolved,str(unresolved))
    require(all(k.sources.verify_unchanged().values()),'history sources changed')
    packet={'schema':'Theory257NoncanonicalRouteHistory-v1','records':records,
        'source_pins':k.sources.pins,'source_code_sha256':file_sha(ROOT/code),
        'allocation_sha256':file_sha(ROOT/allocation),'mathematical_claims_verified':0,
        'automatic_promotions':0,'interpretation_authority':'main-reviewed source-factory roles; archival retrieval, not mathematical theorem verification',
        'lexical_guidance_scope':'permitted retrieval suggestion only, not semantic role inference',
        'execution_seconds':time.time()-began}
    install('adjudication/theory257/noncanonical-route-history-v1.json',json_data(packet))
    print(json.dumps({'reviewed':len(records),'unresolved':unresolved,'mathematical_claims_verified':0,
                     'source_pins':len(k.sources.pins),'execution_seconds':packet['execution_seconds']}))

if __name__=='__main__':build()
