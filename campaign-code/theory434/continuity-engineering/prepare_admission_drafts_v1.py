"""Populate reviewable current input drafts from root-admitted record operands."""
from common_v1 import *
import argparse

def prepare(version):
 s=Store();actual=s.read(OWN+'actual-templates-v3/preparation-report.json');selectionpin=pin(D+'root/selected-records-v1.json');selection=s.checked(selectionpin);qualificationpin=pin(D+'root/receiver-qualifications-v1.json');s.observe(qualificationpin);bytest=defaultdict(list)
 for i,r in enumerate(selection['records']):
  for n in r.get('consumed_test_ordinals',r.get('consumer_test_ordinals',[])):bytest[n].append((r,ref(selectionpin,'/records/'+str(i))))
 primary=s.checked(actual['outputs']['primary89']);rows=copy.deepcopy(primary['tests'])
 for t in rows:
  ns=bytest[t['ordinal']];need(ns,'No selected producer for test'+str(t['ordinal']))
  if not t.get('actual_receiver'):t['actual_receiver']=' | '.join(dict.fromkeys(r['actual_receiver']for r,_ in ns))
  t['current_qualified_producers']=[p for _,p in ns];t['current_receiver_qualification']=qualificationpin;t.pop('actual_receiver_requires_root',None)
 out=OWN+f'admission-drafts-v{version}/';primarypin=write_owned(out+'primary89-admission-draft.json',dict(schema='Theory434Primary89RootAdmissionDraft-v1',tests=rows,root_selection=selectionpin,root_qualification=qualificationpin,root_adjudicated=False,adjudicated_by=None,automatic_promotions=0));consumerpins={}
 for kind in ['literal','source','discovery','discussion']:
  data=s.checked(actual['outputs'][kind]);draft=dict(data,current_root_selection=selectionpin,current_receiver_qualification=qualificationpin,root_adjudicated=False,adjudicated_by=None)
  consumerpins[kind]=write_owned(out+kind+'-consumer-admission-draft.json.gz',draft)
 report=dict(schema='Theory434ContinuityAdmissionDraftIndex-v1',root_test_adjudication=primarypin,consumer_adjudications=consumerpins,per_test_passes=actual['outputs']['per_test_packets'],root_selection=selectionpin,root_qualification=qualificationpin,root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.json'),root_mathematical_pertinence_approval_required=True,automatic_promotions=0)
 s.finish();return write_owned(out+'draft-index.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
