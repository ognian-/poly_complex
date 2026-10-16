"""Exact source identity/application normalization, with separate root admission."""
from common_v1 import *
import argparse

def prepare(version,selection_path,admission_path=None):
 s=Store();selected=s.read(selection_path);records={r['id']:r for r in selected['records']};prefix=OWN+f'source-inputs-v{version}/'
 old=pin('campaign-code/theory426/root/source-identity-adjudication-v1.json');aliases=copy.deepcopy(s.checked(old)['aliases'])
 aliases.update({'2609.23527v1-arity8':'2609.23527v1','2609.23527v1-cyclic-adapter':'2609.23527v1','2609.34819':'t415-root-Cech-Cartier-2609.34819','2609.32065':'zarhin-2609.32065-Smith-difference'})
 admitted=admission_path is not None
 if admitted:
  a=s.read(admission_path);need(a.get('schema')=='Theory427SourceNormalizationAdmission-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root'and a.get('automatic_promotions')==0,'Explicit root source normalization admission required')
  need(a['aliases']==aliases and a['implementation']==pin(OWN+'prepare_source_inputs_v1.py'),'Source identity/implementation admission differs')
  need(a['selection']==pin(selection_path),'Source consumer selection differs')
 identity=write_owned(prefix+'source-identity-adjudication.json',dict(schema='Theory427RootSourceIdentityAdjudication-v1',aliases=aliases,previous_identity_admission=old,root_adjudicated=admitted,adjudicated_by='root'if admitted else None,decision='Retain prior canonical source watch IDs. Repeated arity/cyclic applications are one23527 paper identity. The Cartier body is the already watched415 source. Source identities/applications are not newly read paper counts; mathematical and execution authority remains separate.',normalization_admission=pin(admission_path)if admitted else None,automatic_promotions=0))
 rows=[]
 def consume(ids):return sorted({n for ident in ids for n in records[ident]['consumed_test_ordinals']})
 def add(source_id,ordinals,p,i,key,comparison,new_execution,guard=None,family_ids=None):
  rows.append(dict(source_id=aliases.get(source_id,source_id),submitted_source_id=source_id,consumer_test_ordinals=ordinals,exact_source_application=ref(p,'/'+key+'/'+str(i)),receiver_hypothesis_comparison=comparison,new_execution=new_execution,guards=guard,canonical_receiver_families=family_ids or[],per_consumer_execution_credit=0,new_paper_body_credit_from_this_transport=0,reading_admin_peer_credit=0,automatic_promotions=0))
 p=pin(D+'analytic/source-read-receipts-v1.json')
 for i,r in enumerate(s.checked(p)['rows']):
  ids=[s.resolve(q)['id']for q in r['new_receiver_records']]
  add(r['id'],consume(ids),p,i,'rows',r['mechanism'],bool(r['actual_source_to_execution']),r['guards'],ids)
 p=pin(D+'integral-history/source-to-execution-v1.json')
 for i,r in enumerate(s.checked(p)['rows']):
  ident='t427-integral-'+r['family_id'];add(r['source_id'],consume([ident]),p,i,'rows',r['new_implementation_and_hypothesis_comparison'],True,r.get('authority'),[ident])
 p=pin(D+'geometry/source-execution-manifest-v1.json')
 for i,r in enumerate(s.checked(p)['rows']):
  ident='t427-geometry-'+r['actual_receiver_family'];add(r['id'],consume([ident]),p,i,'rows',r['literal_source_hypotheses'],r['new_source_to_live_implementation'],r.get('CM15_note'),[ident])
 p=pin(D+'root/source-use-v1.json')
 rootfamilies={'frauendiener-klein-1510.09063':['t427-root-expanded-prym-observer'],'movasati-sertoz-1908.03221v2':['t427-root-projected-octic-equations'],'milne-cft-v403-II3':['t427-root-integral-signed-target-norm'],'2610.01731':['t427-root-expanded-prym-observer','t427-root-conditional-typed-composition']}
 for i,r in enumerate(s.checked(p)['sources']):
  ids=rootfamilies[r['id']];add(r['id'],sorted(set(r.get('tests',[]))|set(consume(ids))),p,i,'sources',r['hypothesis_boundary'],r['implemented'],None,ids)
 cm=records['t427-geometry-cm19'];cm_path=D+'root/cm19-correspondence-source-application-v2.json'
 if any(p['path']==cm_path for p in cm.get('same_family_addenda',[])):
  p=pin(cm_path);application=s.checked(p)
  for i,r in enumerate(application['sources']):
   add(r['id'],consume(['t427-geometry-cm19']),p,i,'sources',r['role'],application['evidence'],'Actual quotient/differential basis and opposite involution sign are checked. Known RM family; no imaginary CM, original marked map or squarefree auxiliary-model theorem transfer.',['t427-geometry-cm19'])
 applications=write_owned(prefix+'source-application-updates.json',dict(schema='Theory427RootExplicitSourceApplicationUpdates-v1',rows=rows,identity_admission=identity,root_adjudicated=admitted,adjudicated_by='root'if admitted else None,mathematical_authority='Exact source/receiver association only; receiver-local mathematical admissions and service executions remain separate.',counting_boundary='Seven integral implementation families include two sources for one Postnikov family. Repeated geometry23527 applications retain one paper identity. Geometry Prym/root observer and propagated consumers are not independent implementation families. Source inspection without a receiver construction has zero implementation credit.',automatic_promotions=0))
 report=write_owned(prefix+'source-normalization-report.json',dict(schema='Theory427SourceNormalizationReport-v1',status='ROOT-ADMITTED-NORMALIZATION'if admitted else'DRAFT-ROOT-ADMISSION-REQUIRED',identity_admission=identity,applications=applications,implementation=pin(OWN+'prepare_source_inputs_v1.py'),selected_records=pin(selection_path),application_rows=len(rows),canonical_source_identities=len({r['source_id']for r in rows}),rows_with_explicit_consumers=sum(bool(r['consumer_test_ordinals'])for r in rows),evidence_only_rows=sum(not r['consumer_test_ordinals']for r in rows),inputs=list(s.pins.values()),automatic_promotions=0))
 s.finish();return report
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--selection',required=True);p.add_argument('--admission');a=p.parse_args();print(json.dumps(prepare(a.version,a.selection,a.admission),indent=2))
