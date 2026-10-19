"""Use the canonical disposition enum; retain the descriptive reason separately."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/root/'
f=R/P/'closure-plan-v1.json';v=json.loads(f.read_bytes())
for cid,a in v['attempts'].items():
 old=a['atlas_disposition']['status']
 a['atlas_disposition']['detail']=old
 if cid=='search-native-policy-migration-437':
  a['atlas_disposition'].update(status='unchanged',reason='The migration publishes runtime admissions/configuration only; mathematical atlas and native contracts are unchanged by this operational attempt.')
 else:a['atlas_disposition']['status']='published'
p=R/P/'closure-plan-v2.json';b=(json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists() or p.read_bytes()==b;p.write_bytes(b)
print('Canonical disposition labels corrected; no outcomes or mathematical evidence changed.')
