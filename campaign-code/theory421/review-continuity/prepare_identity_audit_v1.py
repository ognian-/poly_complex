"""Check source identity from exact source records, not receiver title proximity."""
from common_v1 import *
I,IN,S,B,T,ctx,V,ctxby,op=opening()
old=read(IN['source_followups']); historical='campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json'
a=read(historical)['source_actions'][41]['literal_action']['full_root_retained_source_action']['action']
assert a['source_anchors'][0]['path']=='../poly-assist/sources/arxiv/2609.17506v1/source/Singular-hitting-measure.tex'
canonical_id='openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026'
assert all(r['id']!=canonical_id for r in old['additional_source_followups'])
prev='campaign-code/theory420/review-continuity/current-source-update-universe-v2.json'
anomaly=read(prev)['rows'][23]
assert anomaly['source_id']==4 and anomaly['consumer_test_ordinals']==[87]
assert anomaly.get('exact_source_body') is None
save('literal-source-identity-check-v1',dict(schema='Theory421LiteralSourceIdentityAudit-v1',status='PASS-ADVISORY',literal_source_count=46,supplemental_prefix_count=129,current_sources=IN['source_followups'],gale_canonical=canonical_id,gale_is_new_active_followup=True,gale_is_not_new_corpus_paper_claim=True,gale_body=read(D+'root/source-read-v1.json')['sources'][0],misleading_literal_receiver=ref(IN['source_followups'],'/source_actions/41'),literal41_actual_source=ref(historical,'/source_actions/41/literal_action/full_root_retained_source_action/action/source_anchors/0'),literal41_merge_rejected='Gale is its receiver. The source body is Singular-hitting-measure 2609.17506v1, not the OpenAI Gale paper.',inherited_runtime_source4_anomaly=ref(prev,'/rows/23'),anomaly_resolution='Preserve the source4/87 historical relation and qualification. The prior service metadata pointer has no source body; no independent source execution or new paper credit follows. Fresh runtime must supply a current exact source application or explicitly retain this anomaly.',old_records_unchanged=True,new_paper_discovery_credit=0,new_independent_execution_credit=0,automatic_promotions=0))
print('PASS-ADVISORY')
