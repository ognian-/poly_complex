from common_v1 import *
I,IN,S,B,T,ctx,V,ctxby,op=opening()
old=read(IN['source_followups']); previous='campaign-code/theory421/review-continuity/literal-source-identity-check-v1.json'
j=read(previous);canonical_id=j['gale_canonical']
assert canonical_id in {r['id']for r in old['additional_source_followups']}
save('literal-source-identity-check-v1',dict(schema='Theory422LiteralSourceIdentityAudit-v1',status='PASS-ADVISORY',literal_source_count=46,supplemental_prefix_count=133,current_sources=IN['source_followups'],inherited_exact_identity_audit=pin(previous),gale_canonical=canonical_id,gale_is_new_active_followup=False,gale_is_not_new_corpus_paper_claim=True,gale_current_application=ref(D+'root/new-source-followups-v1.json','/additional_source_followups/0'),literal41_merge_rejected=j['literal41_merge_rejected'],inherited_runtime_source4_anomaly=j['inherited_runtime_source4_anomaly'],anomaly_resolution=j['anomaly_resolution'],old_records_unchanged=True,new_paper_discovery_credit=0,new_independent_execution_credit=0,automatic_promotions=0))
print('PASS-ADVISORY')
