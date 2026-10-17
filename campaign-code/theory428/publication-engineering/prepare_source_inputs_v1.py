"""Pin source application associations; root admits aliases and exact mapping.

One source identity may have several applications. Consumer propagation receives
zero implementation credit, and source-reading booleans are not authority.
"""
from common_v1 import *
from campaign_config_v1 import *
from prepare_root_inputs_v1 import authority,ns
import argparse

def prepare(version,selection_path,admission_path=None):
 s=Store();selected=s.read(selection_path);records={r['id']:r for r in selected['records']};old=pin(PREVIOUS_SOURCE_IDENTITIES);aliases=copy.deepcopy(s.checked(old)['aliases'])
 # These two proposed merges use the same pinned Milne source bodies already
 # watched in427. Root must review the entire alias object before admission.
 aliases.update({'Milne-JV-2021':'milne-JV-Jacobian-divisorial-correspondence','Milne-CFT-v403-Tate':'milne-cft-v403-II3'})
 application_specs=[]
 for path in SOURCES:
  p=pin(D+path);j=s.checked(p);key='sources'if 'sources'in j else 'rows'
  for i,r in enumerate(j[key]):
   sid=r.get('source_id',r.get('id'));role=path.split('/')[0]
   if role=='analytic':ids=['t428-analytic-'+k for k in r['changed_receivers']];comparison=r['mechanism'];execution=r['actual_source_to_execution']
   elif role=='integral-history':ids=['t428-integral-'+r['family_id']];comparison=r['new_implementation_and_hypothesis_comparison'];execution=True
   elif role=='geometry':ids=['t428-geometry-'+r['actual_receiver_family']];comparison=r['literal_source_hypotheses'];execution=r['new_source_to_live_implementation']
   else:
    ids={'Milne-JV-2021':['t428-root-c49-polarized-algebraic-envelope'],'Milne-CFT-v403-Tate':['t428-root-octic-integral-projective-norm-lattice'],'Milnor-Morse-1963-Theorem7.2':['t428-root-octic-integral-projective-norm-lattice']}[sid]
    comparison=r['receiver_application'];execution=r['source_to_execution']
   need(set(ids)<=set(records),'Source maps to absent record')
   application_specs.append(dict(application_id=role+':'+str(i),source_id=sid,record_ids=ids,exact_source_application=ref(p,'/'+key+'/'+str(i)),receiver_hypothesis_comparison=comparison,new_execution=execution,guards=r.get('guards',r.get('authority'))))
 admitted=admission_path is not None;a=s.read(admission_path)if admitted else None
 if admitted:
  authority(a,f'Theory{CAMPAIGN}SourceNormalizationAdmission-v1');need(a['selection']==pin(selection_path)and a['implementation']==pin(OWN+'prepare_source_inputs_v1.py')and a['configuration']==pin(OWN+'campaign_config_v1.py'),'Source normalization exact inputs differ')
  need(selected.get('root_adjudicated')is True,'Admitted source application requires admitted selection')
  inherited=s.checked(old)['aliases'];need(all(a['aliases'].get(k)==v for k,v in inherited.items()),'Inherited source aliases changed');aliases=a['aliases']
  need(set(a['application_records'])=={r['application_id']for r in application_specs},'Every source application must be explicitly associated')
  for r in application_specs:
   ids=a['application_records'][r['application_id']];need(type(ids)is list and len(ids)==len(set(ids))and set(ids)<=set(records),'Invalid source record association');r['record_ids']=ids
 prefix=OWN+f'source-inputs-v{version}/'
 identity=write_owned(prefix+'source-identity-adjudication.json',dict(schema=f'Theory{CAMPAIGN}RootSourceIdentityAdjudication-v1',aliases=aliases,previous_identity_admission=old,root_adjudicated=admitted,adjudicated_by='root'if admitted else None,normalization_admission=pin(admission_path)if admitted else None,automatic_promotions=0))
 rows=[]
 for r in application_specs:
  ids=r['record_ids'];rows.append(dict(r,source_id=aliases.get(r['source_id'],r['source_id']),submitted_source_id=r['source_id'],consumer_test_ordinals=sorted({n for ident in ids for n in ns(records[ident])}),canonical_receiver_families=sorted({records[i]['canonical_family_id']for i in ids})if admitted else [],per_consumer_execution_credit=0,new_paper_body_credit_from_this_transport=0,reading_admin_peer_credit=0,automatic_promotions=0))
 applications=write_owned(prefix+'source-application-updates.json',dict(schema=f'Theory{CAMPAIGN}RootExplicitSourceApplicationUpdates-v1',rows=rows,identity_admission=identity,root_adjudicated=admitted,adjudicated_by='root'if admitted else None,mathematical_authority='Source/receiver association only; root mathematical and service execution admissions remain separate.',counting_boundary='One paper identity may supply multiple applications. Repeated consumers and peer C49 propagation earn zero independent execution credit. Read-only mirror untouched.',automatic_promotions=0))
 template=write_owned(prefix+'source-normalization-admission-template.json',dict(schema=f'Theory{CAMPAIGN}SourceNormalizationAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+'prepare_source_inputs_v1.py'),configuration=pin(OWN+'campaign_config_v1.py'),selection=pin(selection_path),aliases=aliases,application_records={r['application_id']:r['record_ids']for r in application_specs},proposed_aliases_require_review=True))
 report=write_owned(prefix+'source-normalization-report.json',dict(schema=f'Theory{CAMPAIGN}SourceNormalizationReport-v1',status='ROOT-ADMITTED-NORMALIZATION'if admitted else'DRAFT-ROOT-ADMISSION-REQUIRED',identity_admission=identity,applications=applications,admission_template=template,implementation=pin(OWN+'prepare_source_inputs_v1.py'),selected_records=pin(selection_path),application_rows=len(rows),canonical_source_identities=len({r['source_id']for r in rows}),rows_with_explicit_consumers=sum(bool(r['consumer_test_ordinals'])for r in rows),evidence_only_rows=sum(not r['consumer_test_ordinals']for r in rows),inputs=list(s.pins.values()),automatic_promotions=0))
 s.finish();return report

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--selection',required=True);p.add_argument('--admission');a=p.parse_args();print(json.dumps(prepare(a.version,a.selection,a.admission),indent=2))
