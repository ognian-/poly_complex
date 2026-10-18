"""Transport explicit source associations; never infer implementation credit."""
from common_v1 import *
from campaign_config_v3 import *
from prepare_root_inputs_v3 import authority,ns,norm
import argparse

def prepare(version,selection_path,admission_path=None):
 require_calibrated()
 s=Store();selected=s.read(selection_path);records={r['id']:r for r in selected['records']};old=pin(PREVIOUS_SOURCE_IDENTITIES);aliases=copy.deepcopy(s.checked(old)['aliases']);specs=[]
 for path in SOURCES:
  p=pin(D+path);j=s.checked(p);key='sources'if 'sources'in j else 'rows';role=SOURCE_MANIFEST_ROLES[path]
  for i,r0 in enumerate(j[key]):
   r=norm(r0);sid=r.get('source_id',r.get('id'));need(type(sid)is str and sid,'Explicit source identity required')
   comparison=r.get('receiver_application',r.get('receiver_execution',r.get('mechanism',r.get('new_implementation_and_hypothesis_comparison',r.get('literal_source_hypotheses')))))
   need(type(comparison)is str and comparison,'Exact receiver/source comparison required')
   specs.append(dict(application_id=role+':'+str(i),source_id=sid,record_ids=[],exact_source_application=ref(p,'/'+key+'/'+str(i)),receiver_hypothesis_comparison=comparison,new_execution=None,guards=r.get('guards',r.get('authority')),submitted_execution_description=r.get('source_to_execution',r.get('receiver_execution',r.get('new_source_to_live_implementation',r.get('actual_source_to_execution'))))))
 admitted=admission_path is not None;a=s.read(admission_path)if admitted else None
 if admitted:
  authority(a,f'Theory{CAMPAIGN}SourceNormalizationAdmission-v1')
  need(a['selection']==pin(selection_path)and a['implementation']==pin(OWN+Path(__file__).name)and a['configuration']==pin(OWN+'campaign_config_v3.py'),'Source normalization inputs changed')
  need(selected.get('root_adjudicated')is True,'Admitted selection required')
  need(all(a['aliases'].get(k)==v for k,v in aliases.items()),'Inherited source alias lost');aliases=a['aliases']
  source_qualification=a.get('source_hypothesis_qualification')
  if source_qualification:s.observe(source_qualification)
  ids={r['application_id']for r in specs}
  need(set(a['application_records'])==ids and set(a['application_execution'])==ids,'Every application needs explicit record mapping and execution boolean')
  for r in specs:
   key=r['application_id'];rs=a['application_records'][key];execution=a['application_execution'][key]
   need(type(rs)is list and len(rs)==len(set(rs))and set(rs)<=set(records),'Invalid exact source association')
   need(type(execution)is bool,'Execution credit must be explicit boolean, never truthiness of source prose/list')
   if execution:need(rs,'Implementation credit requires an explicit current receiver record')
   r.update(record_ids=rs,new_execution=execution,root_source_hypothesis_decision=pin(admission_path),source_hypothesis_qualification=source_qualification)
 prefix=OWN+f'source-inputs-v{version}/'
 identity=write_owned(prefix+'source-identity-adjudication.json',dict(schema=f'Theory{CAMPAIGN}RootSourceIdentityAdjudication-v1',aliases=aliases,previous_identity_admission=old,root_adjudicated=admitted,adjudicated_by='root'if admitted else None,normalization_admission=pin(admission_path)if admitted else None,automatic_promotions=0))
 rows=[]
 for r in specs:
  rs=r['record_ids'];rows.append(dict(r,source_id=aliases.get(r['source_id'],r['source_id']),submitted_source_id=r['source_id'],consumer_test_ordinals=sorted({n for ident in rs for n in ns(records[ident])}),canonical_receiver_families=sorted({records[i]['canonical_family_id']for i in rs})if admitted else[],per_consumer_execution_credit=0,new_paper_body_credit_from_this_transport=0,reading_admin_peer_credit=0,automatic_promotions=0))
 applications=write_owned(prefix+'source-application-updates.json',dict(schema=f'Theory{CAMPAIGN}RootExplicitSourceApplicationUpdates-v1',rows=rows,identity_admission=identity,root_adjudicated=admitted,adjudicated_by='root'if admitted else None,mathematical_authority='Explicit association and execution classification only. Root mathematical/service admissions remain separate.',counting_boundary='One source can have several applications; repeated consumers, reading, administration and peer propagation earn zero independent implementation credit.',automatic_promotions=0))
 template=write_owned(prefix+'source-normalization-admission-template.json',dict(schema=f'Theory{CAMPAIGN}SourceNormalizationAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+Path(__file__).name),configuration=pin(OWN+'campaign_config_v3.py'),selection=pin(selection_path),aliases=aliases,source_hypothesis_qualification=None,application_records={r['application_id']:[]for r in specs},application_execution={r['application_id']:None for r in specs},every_mapping_and_execution_boolean_requires_explicit_root_admission=True))
 report=write_owned(prefix+'source-normalization-report.json',dict(schema=f'Theory{CAMPAIGN}SourceNormalizationReport-v1',status='ROOT-ADMITTED-NORMALIZATION'if admitted else'DRAFT-ROOT-ADMISSION-REQUIRED',identity_admission=identity,applications=applications,admission_template=template,implementation=pin(OWN+Path(__file__).name),selected_records=pin(selection_path),application_rows=len(rows),canonical_source_identities=len({r['source_id']for r in rows}),rows_with_explicit_consumers=sum(bool(r['consumer_test_ordinals'])for r in rows),evidence_only_rows=sum(not r['consumer_test_ordinals']for r in rows),execution_rows=sum(r['new_execution']is True for r in rows),inputs=list(s.pins.values()),automatic_promotions=0))
 s.finish();return report
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--selection',required=True);p.add_argument('--admission');a=p.parse_args();print(json.dumps(prepare(a.version,a.selection,a.admission),indent=2))
