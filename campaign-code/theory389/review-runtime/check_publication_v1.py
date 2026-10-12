"""Verify the sealed engineering port and rerun changed-context guard kernels."""
from pathlib import Path
import json,subprocess,sys
sys.path.insert(0,str(Path(__file__).parent))
from prepare_review_v1 import R,D,read,pin,freeze
path='campaign-code/theory389/publication-prep/engineering-seal-v1.json';seal=read(path)
assert seal['checks']==121 and seal['authoritative_writes']==0
for p in seal['sources']+seal['test_results']+[seal['capture'],seal['predecessor_pointer'],seal['native_admission_compatibility']]:assert pin(p['path'])==p
checks=[]
for name in ['selfcheck_context_v1','selfcheck_native_v1']:
 p=subprocess.run(['python3','campaign-code/theory389/publication-prep/'+name+'.py'],cwd=R,text=True,capture_output=True,timeout=30)
 assert p.returncode==0,(name,p.stderr)
 result=json.loads(p.stdout);assert result['status']=='PASS' and result['automatic_promotions']==0 and result['authoritative_writes']==0
 receipt=freeze('publication-'+name+'-result-v1.json',result)
 checks.append(dict(name=name,checks=len(result['checks']),receipt=receipt))
freeze('publication-engineering-validation-v1.json',dict(schema='Theory389IndependentPublicationEngineeringReview-v1',status='PASS',sealed_checks_verified=121,engineering_seal=pin(path),changed_context_and_native_mutation_checks=checks,publish_executed=False,authoritative_writes=0,automatic_promotions=0,scope='Pinned engineering code/results checked and changed-context/native mutation kernels rerun; complete root input plan and actual publication remain root-owned.'))
print(json.dumps(dict(status='PASS',sealed=121,fresh=sum(x['checks']for x in checks))))
