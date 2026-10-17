"""Reproduce staging adapter semantic issues without mutating dependencies."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import importlib.util,json,subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
P=R/'campaign-code/theory428/publication-engineering/service-inputs-v1/checked_services_v1.py'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
spec=importlib.util.spec_from_file_location('publication_adapter_review',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
req=D/'new-support-branch-request.json'
proc=subprocess.run(['python3','-B',str(P),'t428-octic-marked-class-membership-checked-v1',str(req)],cwd=R,capture_output=True,text=True,timeout=45)
body=json.loads(proc.stdout);assert proc.returncode==0 and body['status']=='checked' and 'actual_ideal'in body['child_output']
(D/'adapter-v1-cross-geometry-output.json').write_text(proc.stdout)
rows=[dict(id='cross-service-kind',observed='Octic membership service accepted sheetflip request and returned actual_ideal.',actual_call=True,service='t428-octic-marked-class-membership-checked-v1',request=pin(req),output=pin(D/'adapter-v1-cross-geometry-output.json'))]
for status in [None,'UNRECOGNIZED']:
 fake=dict(automatic_promotions=0)
 if status is not None:fake['status']=status
 result=subprocess.CompletedProcess(args=[],returncode=0,stdout=json.dumps(fake).encode(),stderr=b'')
 with patch.object(m.subprocess,'run',return_value=result):
  out,code=m.execute('t428-original-support-deck-checked-v1',req)
 assert code==0 and out['status']=='checked'
 rows.append(dict(id='unrecognized-child-status',child_status=status,observed=out,actual_child=False,method='mocked subprocess response at normalization boundary; original pins verified'))
report=dict(schema='Theory428PublicationAdapterIndependentDefects-v1',status='DEFECTS-REPRODUCED',implementation=pin(P),specification=pin(P.with_name('service-specifications.json')),defects=rows,automatic_promotions=0,root_adjudicated=False,scope='Publication interface only; no mathematical claim or dependency change.',protected_paper_execution_minutes=0)
(D/'adapter-defects-v1.json').write_text(json.dumps(report,indent=2)+'\n');print('REPRODUCED cross-service actual call and two mocked unknown-status cases')
