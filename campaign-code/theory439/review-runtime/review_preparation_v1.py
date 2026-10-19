#!/usr/bin/env python3
"""Independent additive publisher/helper review; no positive publication admission."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import json,sys,subprocess,tempfile,difflib
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory439/publication'))
import publish_admitted_v1 as p
prep=json.loads((ROOT/'campaign-code/theory439/publication/preparation-receipt-v1.json').read_text())
for ref in prep['artifacts']+prep['implementation_ancestry']:
 assert p.pin(ref['path'])==ref
checks=[]
template=json.loads((ROOT/'campaign-code/theory439/publication/admission-template-v1.json').read_text())
for name,value,approved in [('unadmitted-template',0,False),('boolean-zero',False,True),('floating-zero',0.0,True),('integer-one',1,True)]:
 d=deepcopy(template);d.update(root_adjudicated=approved,adjudicated_by='root'if approved else'REQUIRED: root',automatic_promotions=value)
 f=HERE/('hostile-publisher-'+name+'-v1.json');f.write_bytes(p.encode(d))
 try:p.stage(str(f.relative_to(ROOT)),990)
 except ValueError as e:
  assert str(e)=='Explicit root publication admission required';checks.append(dict(case=name,status='REJECTED',reason=str(e)))
 else:raise AssertionError('Hostile admitted')
for value in [False,True,0.0,1,None,'0']:
 assert not p.zero(value)
checks.append(dict(case='strict-authority-predicate',status='PASS',rejected_values=['False','True','0.0','1','None','string0']))
helper='campaign-code/theory439/runtime/prepare_indexed_view_v1.py'
with tempfile.TemporaryDirectory(prefix='poly-complex-t439-review-existing-',dir=ROOT.parent)as directory:
 for name,config,target in [('helper-mismatched-binding','theory438-search-current-v2.json',str(ROOT.parent/'poly-complex-t439-review-never-created')),('existing-target','theory438-search-current-v2.json',directory)]:
  proc=subprocess.run([sys.executable,helper,'--config',config,'--directory',target],cwd=ROOT,capture_output=True,text=True)
  assert proc.returncode!=0
  expected='Configuration must bind this exact additive439 preparation helper'if name.startswith('helper')else'Use a new view directory'
  assert expected in proc.stderr;checks.append(dict(case=name,status='REJECTED',reason=expected))
assert not(ROOT.parent/'poly-complex-t439-review-never-created').exists()
assert not(ROOT/'campaign-code/theory439/publication/outputs-v990').exists()
# Only campaign identifiers differ in atlas builder and wrapper template.
a=(ROOT/'campaign-code/theory438/publication/atlas_delta_v1.py').read_text();b=(ROOT/'campaign-code/theory439/publication/atlas_delta_v1.py').read_text();assert a.replace('438','439').replace('theory437-mechanism-contracts','theory438-mechanism-contracts')==b
checks.append(dict(case='atlas-builder-only-campaign-rename-and-prior-inventory-successor',status='PASS'))
a=(ROOT/'campaign-code/theory438/publication/services/checked_services_v1.py').read_text();b=(ROOT/'campaign-code/theory439/publication/services/checked_services_template_v1.py').read_text();a=a.replace('438','439');a='\n'.join("SPEC_SHA256 = 'UNBOUND-UNTIL-RECEIVER-SPECIFICATIONS-ARE-FROZEN'"if line.startswith('SPEC_SHA256 = ')else line for line in a.splitlines())+'\n';assert a==b
checks.append(dict(case='wrapper-unchanged-except-namespace-and-unbound-digest',status='PASS'))
base=json.loads((ROOT/'theory438-search-current-v2.json').read_text());assert base['policy_bound_native_search']['native_rules']==436 and base['policy_bound_native_search']['native_interfaces']==443
for key in ['current_native_policy_admission','current_native_policy_metadata_admission']:
 p.Store().observe(base[key])
checks.append(dict(case='actual-baseline-native-admissions-and-rule-interface-counts',status='PASS'))
for old,new,label in [('campaign-code/theory438/policy-migration/prepare_indexed_view_v2.py',helper,'helper'),('campaign-code/theory438/publication/publish_admitted_v2.py','campaign-code/theory439/publication/publish_admitted_v1.py','publisher')]:
 diff=''.join(difflib.unified_diff((ROOT/old).read_text().splitlines(True),(ROOT/new).read_text().splitlines(True),fromfile=old,tofile=new));(HERE/(label+'-reviewed-diff-v1.txt')).write_text(diff)
result=dict(schema='Theory439IndependentPreparationReview-v1',status='PASS-ADVISORY',review_scope='Changed preparation helper and additive publisher only; actual positive staging/services/configured execution remain required.',checks=checks,preparation=p.pin('campaign-code/theory439/publication/preparation-receipt-v1.json'),helper=p.pin(helper),publisher=p.pin('campaign-code/theory439/publication/publish_admitted_v1.py'),baseline=p.pin('theory438-search-current-v2.json'),dependency_pins_verified=len(prep['artifacts'])+len(prep['implementation_ancestry']),native_migration_replayed=False,actual_view_created=False,positive_publication_stage_tested=False,root_admission_required=True,automatic_promotions=0)
(HERE/'preparation-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=result['status'],checks=len(checks),helper=result['helper']),indent=2))
