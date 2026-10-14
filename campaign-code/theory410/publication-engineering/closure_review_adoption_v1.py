"""Read-only, explicitly root-adopted closure review supplement for frozen decisions."""
from pathlib import Path
from review_count_view_v2 import review_count_view

D='campaign-code/theory410/'
ADOPTION=D+'root/closure-review-adoption-v1.json'
IMPLEMENTATION=D+'publication-engineering/closure_review_adoption_v1.py'
CLOSURE_IMPLEMENTATION=D+'publication-engineering/finish_campaign_v5.py'

def need(ok,message):
 if not ok:raise ValueError(message)

def checked(ref,pin,label):
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact '+label+' pin required')
 need(type(ref['path'])is str and type(ref['bytes'])is int and ref['bytes']>=0 and type(ref['sha256'])is str,'Invalid '+label+' pin types')
 need(pin(ref['path'])==ref,'Changed '+label+' pin')

def resolve_closure_review(contract,original_ref,selected_ref,opening_ref,read,pin):
 """Never infer or silently replace a review; a fixed root admission binds both."""
 a=read(ADOPTION)
 need(a.get('schema')=='Theory410ClosureReviewAdoption-v1' and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root closure-review adoption required')
 need(type(a.get('automatic_promotions'))is int and a['automatic_promotions']==0,'Closure review promotion boundary')
 need(a.get('mathematical_authority_changed')is False and a.get('arithmetic_or_execution_changed')is False,'Closure bridge cannot change mathematics or execution')
 expected=dict(root_publication_decisions=contract['root_publication_decisions'],original_review=original_ref,selected_records=selected_ref,opening_operative_view=opening_ref,implementation=pin(IMPLEMENTATION),closure_implementation=pin(CLOSURE_IMPLEMENTATION))
 for key,ref in expected.items():
  checked(ref,pin,key);need(a.get(key)==ref,'Closure adoption differs: '+key)
 decision=read(expected['root_publication_decisions']['path'])
 need(decision.get('root_adjudicated')is True and decision.get('adjudicated_by')=='root' and decision.get('automatic_promotions')==0,'Original root decision authority differs')
 need(decision['local_binding_independent_review']==original_ref,'Original decision did not select this review')
 need(decision['new_whole_binding_closures']==decision['new_exact_local_discharges']==0 and decision.get('binding_completion_admission')is None,'Supplement cannot admit a new binding closure')
 original=read(original_ref['path'])
 need(original.get('schema')=='Theory410IndependentSelectedRecordsReview-v1' and original.get('status')=='PASS' and original.get('automatic_promotions')==0 and original['selection']==selected_ref,'Original record-selection audit differs')
 replacement=a['replacement_review'];checked(replacement,pin,'replacement review')
 need(replacement['path']==D+'review-publication/local-binding-review-v1.json','Only the exact fresh independent binding-review role is supported')
 review=read(replacement['path'])
 need(review.get('selected_record_review')==original_ref,'Binding review does not consume original selection audit')
 viewed,_=review_count_view(review,replacement,opening_ref,selected_ref,read,pin)
 need(viewed['new_whole_binding_closures']==0 and viewed['pending_bindings']>0 and viewed['old_completed_inputs']==viewed['total_completed_inputs'],'Closure supplement changed exact partition')
 schema_ref=a['schema_review'];checked(schema_ref,pin,'schema review')
 need(schema_ref['path']==D+'review-publication/closure-schema-review-v1.json','Exact closure-schema review role required')
 schema=read(schema_ref['path']);need(schema.get('status')=='PASS-ADVISORY' and schema.get('automatic_promotions')==0 and schema['review']==replacement and schema['exact_partition_unchanged']is True,'Closure schema review differs')
 return replacement['path']
