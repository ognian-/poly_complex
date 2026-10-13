#!/usr/bin/env python3
"""Check the namespace-only overlay against every immutable source byte."""
from pathlib import Path
from hashlib import sha256
import ast,importlib.util,json,subprocess,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
manifest=json.loads((HERE/'publication-overlay-manifest-v2.json').read_bytes())
checks=[]
def check(name,condition):
 if not condition:raise AssertionError(name)
 checks.append(dict(name=name,status='PASS'))
def raw(ref):
 p=ROOT/ref['path'];data=p.read_bytes()
 check('exact-pin:'+ref['path'],len(data)==ref['bytes']and sha256(data).hexdigest()==ref['sha256'])
 return data.decode()
for row in manifest['files']:
 old=raw(row['predecessor']);current=raw(row['overlay']);expected=old.replace('parents[3]','parents[4]')
 for left,right in manifest['paths'].items():expected=expected.replace(left,right)
 check('only-explicit-mechanical-diff:'+row['overlay']['path'],current==expected)
 ast.parse(current)
check('exact-11-modules',len(manifest['files'])==11)
check('seven-changed-modules',sum(row['changed']for row in manifest['files'])==7)
check('no-source-mathematics-or-admission',manifest['source_mathematics_changed']is False and manifest['admission_performed']is False and manifest['automatic_promotions']==0)
engine=HERE/'publication-prep-v2'
# Importing only the IO module cannot trigger publication and confirms actual root resolution.
spec=importlib.util.spec_from_file_location('overlay_io',engine/'publication_io_v1.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
check('overlay-resolves-real-repository-root',module.ROOT==ROOT)
check('import-does-not-authorize-runner',module.ACTIVE is False)
help_run=subprocess.run([sys.executable,str(engine/'run_publication_v14.py'),'--help'],capture_output=True,text=True)
check('all-and-activate-cli-preserved',help_run.returncode==0 and '{publish,assemble,continuity,all,activate}'in help_run.stdout)
preflight=(engine/'preflight_v4.py').read_text();publish=(engine/'publish_scoped_math_v9.py').read_text();assembly=(engine/'assemble_records_v11.py').read_text()
check('runtime-only-actual-path', 'review-runtime/review-v1.json'not in preflight+publish and 'runtime-review/advisory-packet-v2.json'in preflight and 'runtime-review/advisory-packet-v2.json'in publish)
check('trajectory-only-declared-paths','review-runtime/trajectory/'not in preflight+assembly and 'trajectory-policy/evaluation-v1.json'in preflight+assembly and 'trajectory-policy/publication-qualification-v2.json'in assembly)
check('no-legacy-fixed-work-count','42122'not in publish+assembly and "contract['work_count']"in assembly and "capture['first_work_number']"in assembly)
report=dict(schema='Theory396PublicationOverlayControls-v2',status='PASS',automatic_promotions=0,controls=checks,control_count=len(checks),repository_publication_mutations=0,limit='Mechanical namespace and CLI validation; complete publication dryrun awaits exact root decisions and sealed continuity/trajectory. No mathematical or publication admission.')
encoded=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();path=HERE/'publication-overlay-controls-v2.json'
if path.exists()and path.read_bytes()!=encoded:raise ValueError('Immutable overlay control receipt differs')
path.write_bytes(encoded);print(json.dumps(dict(status='PASS',controls=len(checks),repository_publication_mutations=0)))
