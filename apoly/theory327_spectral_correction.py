"""Append-only annulus binding correction; preserve v1 evidence and bytes."""
import json,subprocess,sys,os
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory327-spectral-evidence.json').read_text());new=deepcopy(old)
 archives=[]
 for p,a in [('apoly/theory327_spectral.py','apoly/history/theory327_spectral-v1.py'),
             ('apoly/test_theory327_spectral.py','apoly/history/test_theory327_spectral-v1.py')]:
  assert file_sha(ROOT/a)==old['files'][p],a
  archives.append({'historical_path':p,'historical_sha256':old['files'][p],'archive':{'path':a,'sha256':file_sha(ROOT/a)}})
  new['files'][p]=file_sha(ROOT/p)
 env=dict(os.environ,PYTHONPATH=str(ROOT/'apoly'),PYTHONDONTWRITEBYTECODE='1')
 r=subprocess.run([sys.executable,'-m','unittest','test_theory327_spectral','test_theory327_artin','-v'],cwd=ROOT,env=env,capture_output=True,text=True)
 assert r.returncode==0 and 'Ran 17 tests' in r.stderr
 new['schema']='Theory327SpectralEvidence-v2'
 new['validation']={'command':r.args,'tests':17,'exit_code':r.returncode,'output':r.stdout+r.stderr}
 new['previous_receipt']={'path':'theory327-spectral-evidence.json','sha256':file_sha(ROOT/'theory327-spectral-evidence.json')}
 new['correction']='literal operator point must meet the nonzero coupling floor; outside-annulus point now rejects. Existing mathematical formulas and default packets unchanged.'
 install('theory327-spectral-evidence-v2.json',json_data(new))
 install('theory327-spectral-correction.json',json_data({'schema':'Theory327AnnulusBindingCorrection-v1','archives':archives,
  'old_receipt':new['previous_receipt'],'current_receipt':{'path':'theory327-spectral-evidence-v2.json','sha256':file_sha(ROOT/'theory327-spectral-evidence-v2.json')},
  'scope':new['correction'],'automatic_promotions':0}))
 print('PASS annulus binding correction; v1 bytes retained')
if __name__=='__main__':build()
