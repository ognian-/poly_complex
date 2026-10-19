from pathlib import Path
import json,hashlib,os
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory434/root';p=R/'campaign-code/theory434/publication-engineering/publication-stage-v1.json';d=json.loads(p.read_text())
def verify(pin):
 q=R/pin['path'];b=q.read_bytes();assert len(b)==pin['bytes'] and hashlib.sha256(b).hexdigest()==pin['sha256'],pin['path'];return b
for x in d['inputs']:verify(x)
assert d['root_admission']['path']=='campaign-code/theory434/root/publication-admission-v1.json';verify(d['root_admission'])
prepared=[]
for x in d['outputs']:
 raw=verify(x['staged']);e=x['expected'];assert hashlib.sha256(raw).hexdigest()==e['sha256'] and len(raw)==e['bytes']<100_000_000
 dest=R/x['destination'];assert dest.resolve().is_relative_to(R)
 if x['mutable']:assert dest.read_bytes()==verify(x['expected_previous'])
 else:assert not dest.exists(),str(dest)
 prepared.append((dest,raw,e))
for dest,raw,e in prepared:
 dest.parent.mkdir(parents=True,exist_ok=True);temp=dest.with_name(dest.name+'.theory434-install');assert not temp.exists();temp.write_bytes(raw);os.replace(temp,dest);verify(e)
receipt=dict(schema='Theory434RootInstalledPublication-v1',status='INSTALLED-AWAITING-INDEPENDENT-RUNTIME',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,stage=dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()),outputs=[e for _,_,e in prepared],aliases_activated=False,campaign_closed=False)
(D/'publication-installation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print('Installed',len(prepared),'exact publication files; aliases unchanged')
