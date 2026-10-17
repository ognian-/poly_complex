"""Independent changed-adapter controls, without altering pinned children."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import importlib.util,json,subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
P=R/'campaign-code/theory428/publication-engineering/service-inputs-v2/checked_services_v1.py'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
spec=importlib.util.spec_from_file_location('publication_adapter_v2_review',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
rows=[]
def actual(name,ident,path,accepted):
 proc=subprocess.run(['python3','-B',str(P),ident,str(path)],cwd=R,capture_output=True,text=True,timeout=60)
 value=json.loads(proc.stdout);assert proc.returncode==(0 if accepted else 2),(name,proc.stderr,value)
 assert value['status']==('checked'if accepted else'guard-rejected')
 out=D/(name+'-output.json');out.write_text(proc.stdout)
 rows.append(dict(name=name,actual_child=True,accepted=accepted,output=pin(out),request=pin(path),service=ident));return value
support=D/'new-support-branch-request.json';octic=D/'new-octic-constant-combination-request.json'
actual('adapter-v2-support-changed','t428-original-support-deck-checked-v1',support,True)
actual('adapter-v2-octic-changed','t428-octic-marked-class-membership-checked-v1',octic,True)
actual('adapter-v2-octic-reject-sheetflip','t428-octic-marked-class-membership-checked-v1',support,False)
actual('adapter-v2-support-reject-octic','t428-original-support-deck-checked-v1',octic,False)
for name in ['duplicate-valid-kind','nonfinite-negative','extra-authority','request-over-cap']:
 actual('adapter-v2-'+name,'t428-original-support-deck-checked-v1',D/(name+'-request.json'),False)
def mock_case(name,payload,code=0,expect_reject=True):
 result=subprocess.CompletedProcess(args=[],returncode=code,stdout=(payload if type(payload)is bytes else json.dumps(payload).encode()),stderr=b'')
 with patch.object(m.subprocess,'run',return_value=result):
  try:out,ret=m.execute('t428-original-support-deck-checked-v1',support)
  except ValueError as e:
   assert expect_reject;rows.append(dict(name=name,actual_child=False,rejected=True,reason=str(e)));return
 assert not expect_reject;assert out['status']=='guard-rejected'and ret==2
 rows.append(dict(name=name,actual_child=False,rejected=True,normalized=out))
for name,payload in [('missing-status',{'automatic_promotions':0}),('unknown-status',{'status':'UNRECOGNIZED','automatic_promotions':0}),('wrong-schema',{'status':'PASS','schema':'foreign','automatic_promotions':0}),('boolean-authority',{'status':'PASS','automatic_promotions':False}),('child-duplicate',b'{"status":"PASS","status":"PASS","automatic_promotions":0}'),('child-nonfinite',b'{"status":"PASS","automatic_promotions":0,"x":NaN}')]:mock_case(name,payload)
mock_case('recognized-refusal',{'status':'REFUSED','automatic_promotions':0},2,False)
# Corrupt only bytes returned at the verification boundary. No file mutation.
read=Path.read_bytes;target=R/'campaign-code/theory428/geometry/octic-higher-jets-output-v1.json'
for phase in ['before','after']:
 state={'executed':False}
 def corrupt(p):
  raw=read(p);return raw+b' ' if p==target and (phase=='before'or state['executed'])else raw
 def child(*a,**kw):
  state['executed']=True;return subprocess.CompletedProcess(args=[],returncode=0,stdout=b'{"status":"PASS","automatic_promotions":0}',stderr=b'')
 with patch.object(Path,'read_bytes',corrupt),patch.object(m.subprocess,'run',child):
  try:m.execute('t428-original-support-deck-checked-v1',support)
  except ValueError as e:assert 'Changed dependency'in str(e)
  else:raise AssertionError('dependency mutation accepted')
 assert state['executed']==(phase=='after')
 rows.append(dict(name='dependency-'+phase,rejected=True,actual_child=False,delegate_ran=state['executed']))
report=dict(schema='Theory428PublicationAdapterIndependentReview-v2',status='PASS-BOUNDED-ADVISORY',implementation=pin(P),specification=pin(P.with_name('service-specifications.json')),contracts=pin(P.with_name('candidate-service-contracts.json')),controls=rows,prior_defects=pin(D/'adapter-defects-v1.json'),v1_defects_fixed=True,automatic_promotions=0,root_adjudicated=False,protected_paper_execution_minutes=0,publication_required=['Actual public dispatcher configuration must pin this v2 adapter/specification and expose all14 contracts.','Installed public path must preserve direct request JSON and service-specific schema/kind boundaries.'],limitations=['Pre/post dependency verification does not guarantee atomic snapshots or transient A-B-A detection.','Child status/schema mismatch controls use mocked subprocess outputs to isolate the normalization boundary.','Root alone admits the mathematics; this is software interface evidence.'])
(D/'adapter-review-v2.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS eight actual CLI cases, seven mocked child-output cases, two dependency boundaries')
