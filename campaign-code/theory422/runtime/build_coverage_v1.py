"""Exact obligation joins; propagated family arguments carry zero extra experiment credit."""
from common422_v1 import *
import gzip
cache={}
def load(p):
 if p not in cache:cache[p]=read(p)
 return cache[p]
def deref(r):
 checked(r['manifest']);x=load(r['manifest']['path'])
 for k in r['json_pointer'].strip('/').split('/'):x=x[int(k)]if type(x)is list else x[k]
 return x
def provenance(v):
 rows=[]
 def walk(x):
  if type(x)is dict:
   if 'manifest'in x and 'json_pointer'in x:
    body=deref(x);rows.append(dict(ref=x,body_sha256=sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()));return
   for y in x.values():walk(y)
  elif type(x)is list:
   for y in x:walk(y)
 walk(v);return rows
def main():
 opening=read('campaign-code/theory422/root/opening/root-runtime-portfolio-v1.json');test=deref(opening['tests'][0]);pins=[]
 for role,p in opening['complete_inputs'].items():checked(p);pins.append(dict(role=role,**p))
 put('opening-input-validation-v1.json',dict(schema='Theory422RuntimeOpeningValidation-v1',status='PASS',all_complete_inputs=pins,complete_test_ref=opening['tests'][0],literal_count=20,automatic_promotions=0))
 from current_mechanisms_v1 import MECHANISMS
 M=MECHANISMS
 for m in M.values():m['evidence']=[pin(D/p)for p in m['evidence']]
 put('mechanism-comparisons-v1.json',dict(schema='Theory422RuntimeMechanismComparisons-v1',mechanisms=M,automatic_promotions=0))
 def refs(names):return [ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+x)for x in names]
 facetmap={
 't370-exact-source-action-integral-hostiles':['runtime','octic','witt','entropy'],
 't370-signed-M7-fixed-AST-cost-prototype':['trajectory','recorder'],
 't371-budgeted-signed-M7-typed-AST-environment':['trajectory','recorder'],
 't372-frontier-native-Work2-fullcertificate-budget-environment':['trajectory','octic'],
 '370-frontier-general-ATS-typed-action-environment':['trajectory'],
 't362-prospective-query-operand-intent-feedback':['trajectory','runtime'],
 't367-history-family-visibility-to-useful-action':['trajectory','recorder'],
 't367-residual-history-and-contract-display-binding':['trajectory','octic'],
 't367-verifier-work-reuse-and-resource-bounded-search':['runtime']}
 bf=opening['complete_inputs']['complete_binding_handoff']['path'];bs=load(bf)['rows'];lit=[];parents={}
 for i in opening['literal_binding_obligations']['mandatory_literal_binding_indices']:
  x=bs[i];names=facetmap[x['facet_id']];parents.setdefault(x['commitment_id'],dict(original_parent_question=x['original_parent_question'],original_parent_completion_test=x['original_parent_completion_test'],bindings=[]))['bindings'].append(i)
  lit.append(dict(current_array_index=i,binding_index=x['binding_index'],commitment_id=x['commitment_id'],facet_id=x['facet_id'],full_original_binding=ref(bf,'/rows/'+str(i)),original_question=x['original_question'],original_completion_test=x['original_completion_test'],registered_required_producer=x['registered_required_producer'],current_completed_scoped_inputs_retained=x['current_completed_scoped_inputs'],actual_prior_consumer_arguments_read=provenance(x['all_current_receiver_views']),current_receiver_comparisons=refs(names),receiver_local_statement=' '.join(M[n]['result']for n in names),remaining_operand=' '.join(M[n]['missing']for n in names),facet_closed=False,full_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
 put('runtime-literal-coverage-v1.json',dict(schema='Theory422RuntimeLiteralCoverage-v1',rows=lit,mandatory_indices=opening['literal_binding_obligations']['mandatory_literal_binding_indices'],automatic_promotions=0));put('parent-interface-inputs-v1.json',dict(parents=parents,automatic_promotions=0))
 vf=opening['complete_inputs']['complete_literal_variants']['path'];variants=[]
 for i,r in enumerate(load(vf)['rows']):
  if r['facet_id']in facetmap:variants.append(dict(full_inherited_variant=ref(vf,'/rows/'+str(i)),facet_id=r['facet_id'],literal_question=r['literal_question'],literal_completion_test=r['literal_completion_test'],current_passes=refs(facetmap[r['facet_id']]),complete_literal_question_answered=False,automatic_promotions=0))
 put('literal-variant-passes-v1.json',dict(rows=variants,automatic_promotions=0))
 discmap={'t404-snapshot-versus-mutation-history-verification':['runtime'],'t405-explicit-residual-contract-version-lifecycle':['runtime','trajectory'],'t409-uniform-recorder-dispatcher':['recorder'],'t410-catalog-Chow-equality-witness-output':['octic'],'t410-uniform-recorder-cost-and-native-lowering':['recorder','trajectory'],'t412-monotone-recorder-frontier-linear-cost-native-lowering':['recorder'],'t413-blind-digital-atomicity-continuous-law-guard':['recorder'],'t413-historical-literal-theorem-completion-reconciliation':['runtime','trajectory','octic'],'t416-principal132-effective-domain':['octic'],'t417-full174-to-original312-Chow-witnesses':['octic'],'t418-analytic-certificate-branch-contract-versioning':['laplace'],'hodge-transfer-products-resolved-finite-maps':['octic'],'t419-selected-byte-execution-versus-global-snapshot':['runtime'],'t420-typed-fair-source-handoff-and-byte-cache-scope':['runtime','trajectory','recorder']}
 discmap['t421-fractional-quadrature-refusal-and-typed-authority-boundaries']=['laplace','recorder','runtime','trajectory']
 ds=[]
 for x in opening['complete_current_discovery_consumers']:
  value=deref(x['complete_current_question']);names=discmap[x['discovery_id']];ds.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=87,exact_consumer_question=x['complete_current_question'],actual_inherited_arguments_read=provenance(value),current_receiver_comparisons=refs(names),receiver_local_statement=' '.join(M[n]['result']for n in names),remaining_operand=' '.join(M[n]['missing']for n in names),original_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
 put('discovery-consumer-passes-v1.json',dict(rows=ds,automatic_promotions=0))
 source_map={'MS1908.03221v2':['octic'],'CPS2104.05576v1':['octic'],'DFV2112.14818v2':['octic'],'dlmf-gamma-beta-2026-10-15':['laplace','recorder'],'OAI376':['recorder'],'hesselholt-big-de-rham-witt-notes':['witt'],'2609.22952v1-positive-Gamma-Tonelli':['laplace','recorder'],'1805.02050v1-normal-Araki-entropy':['entropy'],4:['runtime'],'kedlaya-2001-monsky-washnitzer':['witt']};sources=[];sf=opening['complete_inputs']['source_consumer_probes']['path']
 for i,x in enumerate(load(sf)['rows']):
  if x['consumer_test_ordinal']!=87:continue
  names=source_map[x['source_id']];sources.append(dict(source_id=x['source_id'],source_kind=x['source_kind'],consumer_test_ordinal=87,full_original_source_consumer=ref(sf,'/rows/'+str(i)),actual_inherited_scoped_arguments_read=provenance(x.get('all_primary_source_consumer_views',x.get('current_source_mechanism_updates',[]))),current_receiver_comparisons=refs(names),receiver_local_statement=' '.join(M[n]['result']for n in names),remaining_marked_source_receiver_input=' '.join(M[n]['missing']for n in names),original_source_predicate_closed=False,source_specific_original_question_preserved=True,independent_execution_credit=0,automatic_promotions=0))
 put('source-consumer-passes-v1.json',dict(rows=sources,automatic_promotions=0))
 df=opening['complete_inputs']['mandatory_discussion_consumer_results']['path'];discussion=[]
 for i,x in enumerate(load(df)['rows']):
  if x['consumer_test_ordinal']!=87:continue
  discussion.append(dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=87,full_original_question=x['full_original_question'],full_original_success_predicate=x['full_original_success_predicate'],prior_consumer=ref(df,'/rows/'+str(i)),current_comparisons=refs(['runtime','trajectory','octic']),current_outcome=M['octic']['result'],remaining=M['octic']['missing'],persistent_question_closed=False,automatic_promotions=0))
 put('discussion-consumer-passes-v1.json',dict(rows=discussion,automatic_promotions=0))
 peer=[]
 for p in ['campaign-code/theory422/analytic/proposed-records-v1.json','campaign-code/theory422/integral-history/proposed-records-v1.json','campaign-code/theory422/geometry/proposed-records-v1.json','campaign-code/theory422/root/proposed-records-v1.json']:
  for i,r in enumerate(load(p)['records']):peer.append(dict(ordinal=r['ordinal'],record=ref(p,'/records/'+str(i)),actual_receiver=r['actual_receiver'],statement_read=r['statement'],remaining_read=r['remaining_operand'],authority='advisory pending root; current independent review qualifications apply',new_runtime_authority=False,automatic_promotions=0))
 put('current-producer-comparisons-v1.json',dict(rows=peer,read_root_records_version=1,automatic_promotions=0))
 qf=opening['complete_inputs']['mandatory_current_receiver_qualifications']['path'];qs=load(qf)['qualifications'];qr=[]
 for i,q in enumerate(qs):qr.append(dict(qualification=ref(qf,'/qualifications/'+str(i)),body_sha256=sha256(json.dumps(q,sort_keys=True).encode()).hexdigest(),retained_authority='Original421 qualified scope remains binding; new422 outputs retain separate receiver names and do not identify old unprovided interfaces.',automatic_promotions=0))
 put('current-qualification-consumers-v1.json',dict(rows=qr,automatic_promotions=0))
 assert len(lit)==20 and len(variants)==9 and len(ds)==15 and len(sources)==10 and len(discussion)==1 and len(qr)==458
 put('coverage-v1.json',dict(schema='Theory422RuntimeCompleteCoverage-v1',status='PASS-JOINS-ROOT-SUBSTANTIVE-ADJUDICATION-REQUIRED',test_ordinals=[87],literal_bindings=20,literal_variants=9,discovery_consumers=len(ds),source_consumers=10,discussion_consumers=1,current_qualifications=len(qr),peer_records=len(peer),no_parent_or_facet_closed=True,automatic_promotions=0))
 print('PASS complete 20 literal, 9 variants, 15 discovery, 10 source, 1 discussion, 458 qualifications')
if __name__=='__main__':main()
