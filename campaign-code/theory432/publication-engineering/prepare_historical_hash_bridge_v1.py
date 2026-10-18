"""Root-authorized current metadata over unchanged installed historical records."""
from common_v1 import *

def prepare():
 s=Store();decision_pin=pin(D+'root/theta-DGR-receiver-correction-v1.json');decision=s.checked(decision_pin)
 need(decision.get('schema')=='Theory432RootReceiverSeparationCorrection-v1'and decision.get('root_adjudicated')is True and decision.get('adjudicated_by')=='root'and decision.get('automatic_promotions')==0,'Explicit root receiver-separation decision required')
 old_configuration=pin('theory432-search-current-v1.json');cfg=s.checked(old_configuration)
 oldpin=cfg['reviewed_frontier']['current_receiver_qualifications'];old=s.checked(oldpin)
 reportpin=pin(OWN+'root-inputs-v3/normalization-report.json');report=s.checked(reportpin)
 need(report['status']=='ROOT-ADMITTED-NORMALIZATION','Current root normalization admission required')
 newpin=report['outputs']['reviewed-record-receiver-qualifications'];new=copy.deepcopy(s.checked(newpin))
 oldrows=old['qualifications'];rows=new['qualifications'];need(len(oldrows)==len(rows)==1064,'1064 qualification rows required')
 need([r['record_id']for r in oldrows]==[r['record_id']for r in rows],'Historical qualification identity/order changed')
 installed=pin('atlas-deltas/theory432/reviewed-records-v1.json');published={r['id']:r for r in s.checked(installed)['records']}
 current=s.checked(report['outputs']['selected-records-input']);current_index={r['id']:i for i,r in enumerate(current['records'])}
 changed_receivers=[];rebound=[]
 for i,(before,row)in enumerate(zip(oldrows,rows)):
  ident=row['record_id']
  if row.get('current_actual_receiver')!=before.get('current_actual_receiver'):changed_receivers.append(ident)
  if row['historical_record_sha256']!=before['historical_record_sha256']:rebound.append(ident)
  for key in ['historical_record_sha256','historical_record_manifest']:
   if key in before:row[key]=copy.deepcopy(before[key])
   else:row.pop(key,None)
  row['previous_published_qualification']=ref(oldpin,'/qualifications/'+str(i))
  row['corrected_current_qualification']=ref(newpin,'/qualifications/'+str(i))
  row['current_metadata_correction_admission']=decision_pin
  if ident in current_index:row['corrected_current_selected_record']=ref(report['outputs']['selected-records-input'],'/records/'+str(current_index[ident]))
  if decision_pin not in row['evidence']:row['evidence'].append(decision_pin)
  if ident in published:need(sha256(canonical(published[ident]).rstrip(b'\n')).hexdigest()==row['historical_record_sha256'],'Historical hash does not bind installed record: '+ident)
 need(set(rebound)<=set(published),'Unexpected historical record rebind')
 need(len(changed_receivers)==155,'Expected theta receiver propagation to155 qualification rows')
 needle='retained degree16 coefficient field and DGR boundary line bundle O(D).'
 need(all(needle not in r.get('current_actual_receiver','')for r in rows),'Obsolete theta/DGR current receiver remains')
 new.update(previous_published_qualifications=oldpin,current_normalization_qualifications=newpin,current_metadata_correction_admission=decision_pin,historical_record_binding_policy='Installed mathematical record bytes and hashes remain historical authority; corrected current receiver projections are separately root-admitted. No atlas, grammar or service replacement.')
 result=write_owned(OWN+'metadata-correction-v1/current-receiver-qualifications.json',new)
 s.finish()
 return write_owned(OWN+'metadata-correction-v1/qualification-bridge-report.json',dict(schema='Theory432HistoricalHashQualificationBridge-v1',status='PASS',root_admission=decision_pin,previous_configuration=old_configuration,previous_qualifications=oldpin,corrected_normalization=reportpin,current_qualifications=result,qualification_rows=1064,changed_receiver_rows=len(changed_receivers),changed_receiver_record_ids=changed_receivers,rebound_historical_hash_rows=len(rebound),rebound_record_ids=rebound,historical_hashes_preserved=True,installed_atlas=installed,atlas_grammar_services_unchanged=True,automatic_promotions=0,implementation=pin(OWN+Path(__file__).name)))

if __name__=='__main__':print(json.dumps(prepare(),indent=2))
