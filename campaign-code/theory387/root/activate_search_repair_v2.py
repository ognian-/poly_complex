"""Root-authorized guarded activation of the reviewed literal-schema repair."""
from pathlib import Path
from hashlib import sha256
import json,os,sys
R=Path(__file__).resolve().parents[3]
d=json.loads((R/'theory387-search-deployment-repair-v1.json').read_bytes())
assert d['root_adjudicated'] and d['automatic_promotions']==0
for k in ['new_configuration','new_manual','new_admission']:
 p=d[k];z=(R/p['path']).read_bytes();assert len(z)==p['bytes'] and sha256(z).hexdigest()==p['sha256']
sys.path.insert(0,str(R/'apoly'));import checked_source_service_qualified as runtime
assert len(runtime.load(str(R/d['new_configuration']['path']))[0])==134
pairs=[('search-current.json','new_configuration','old_configuration'),('search-manual.md','new_manual','old_manual')]
for alias,new,old in pairs:assert (R/alias).read_bytes() in [(R/d[k]['path']).read_bytes() for k in [new,old]]
for alias,new,old in pairs:
 p=R/(alias+'.theory387-repair.tmp');assert not p.exists();p.write_bytes((R/d[new]['path']).read_bytes());os.replace(p,R/alias)
print('ACTIVATED-V2:134 literal service admissions; mathematical contracts unchanged')
