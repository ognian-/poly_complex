from common_v1 import *
packet=P+'advisory-packet-v2.json';v=P+'independent-full-validation-v2.json';refs=P+'reference-validation-v2.json'
assert read(packet)['status']==read(v)['status']==read(refs)['status']=='PASS-ADVISORY'
files=[pin(str(p))for p in sorted(O.iterdir())if p.is_file() and p.name not in ['seal-v1.json']]
assert all(p['bytes']<100000000 for p in files)
p=save('seal-v1',dict(schema='Theory420ContinuityAdvisorySeal-v1',operative_packet=pin(packet),value_conservation=pin(v),all_reference_validation=pin(refs),files=files,file_count=len(files),maximum_file_bytes=max(p['bytes']for p in files),root_selected=read(packet)['root_selected'],root_adjudicated=False,root_adoption_required=True,independent_continuity_review_separate=True,effort_candidate_not_final=True,global_files_written=False,mathematical_or_source_execution_credit=0,automatic_promotions=0))
print(p)
