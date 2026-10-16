from common_v1 import *
packet=P+'advisory-packet-v1.json';v=P+'independent-full-validation-v1.json';refs=P+'reference-validation-v3.json'
assert read(packet)['status']==read(v)['status']==read(refs)['status']=='PASS-ADVISORY'
files=[pin(str(p))for p in sorted(O.iterdir())if p.is_file() and p.name!='seal-v1.json']
assert all(p['bytes']<100000000 for p in files)
p=save('seal-v1',dict(schema='Theory421ContinuityAdvisorySeal-v1',operative_packet=pin(packet),value_conservation=pin(v),value_conservation_is_self_check=True,all_reference_validation=pin(refs),fresh_independent_successor_review=pin(D+'review-continuity-independent/successor-packet-review-v1.json'),fresh_independent_peer_NS_review=pin(D+'review-continuity-independent/peer-NS-coverage-review-v1.json'),files=files,file_count=len(files),maximum_file_bytes=max(p['bytes']for p in files),root_selected=read(packet)['root_selected'],root_adjudicated=False,root_adoption_required=True,independent_continuity_review_separate=True,final_effort_audit=pin(D+'review-continuity-independent/source-effort-audit-v1.json'),global_files_written=False,continuity_assembly_execution_credit=0,source_execution_credit=0,separate_advisory_mathematical_effort=pin(P+'research-effort-v1.json'),automatic_promotions=0))
print(p)
