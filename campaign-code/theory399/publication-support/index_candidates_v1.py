"""Index exact sealed primary proposals without changing their mathematical text."""
from runtime_support_v1 import *
SOURCES={
 'geometry':('campaign-code/theory399/geometry/per-test-results-v1.json','campaign-code/theory399/geometry/seal-v1.json'),
 'analytic':('campaign-code/theory399/analytic/per-test-results-v1.json','campaign-code/theory399/analytic/seal-v1.json'),
 'integral-history':('campaign-code/theory399/integral-history/proposed-records-v1.json','campaign-code/theory399/integral-history/seal-v1.json')}
def main():
 output=[];seals=[];seen=set()
 for lane,(path,sealpath)in SOURCES.items():
  ref=pin(path);doc=json.loads(core.read_pin(ref));seal=pin(sealpath);seals.append(seal)
  for i,row in enumerate(doc['records']):
   need(type(row['ordinal'])is int and row['ordinal']not in seen,'Duplicated original test ordinal');seen.add(row['ordinal']);need(row['automatic_promotions']==0,'Primary proposal promotion boundary')
   output.append(dict(ordinal=row['ordinal'],candidate_id=row['id'],lane=lane,exact_proposal=dict(ref,json_pointer='/records/'+str(i)),sealed_lane=seal,authority_fields={k:row[k]for k in ('authority','authority_class','status','root_adopted','root_adjudication_required','root_adoption_required','native_composable','native_composition','formally_verified')if k in row},actual_receiver_field='actual_receiver'if'actual_receiver'in row else'actual_changed_receiver',all_statement_receiver_guard_and_residual_fields_preserved_by_exact_reference=True,root_admission_pending=True))
 cap=json.loads((R/'campaign-code/theory399/prep/predecessor-capture-v1.json').read_bytes());count=cap['counts']['mandatory_tests'];need(seen<=set(range(1,count+1)),'Unexpected inherited test ordinal')
 save('primary-candidate-index-v1.json',dict(schema='Theory399PrimaryCandidateIndex-v1',status='ADVISORY-PARTIAL-INDEX',records=sorted(output,key=lambda r:r['ordinal']),primary_record_count=len(output),all_inherited_test_count=count,missing_root_test_ordinals=sorted(set(range(1,count+1))-seen),source_seals=seals,implementation=pin(__file__),root_selected_records_written=False,mathematical_text_generated=False,automatic_promotions=0,guard='This is provenance indexing only; it cannot authorize mathematics, normalize a receiver by inference, determine work/family counts, or fill missing root results.'))
 print('Indexed',len(output),'sealed proposals;',count-len(output),'root tests await explicit integration')
if __name__=='__main__':main()
