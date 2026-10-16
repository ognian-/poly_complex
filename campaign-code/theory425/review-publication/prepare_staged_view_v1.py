"""Build a bounded read-only hardlink view from the exact frontend read set.
No whole-repository traversal, root installation or authority mutation.
"""
from pathlib import Path
from hashlib import sha256
import json,os,sys
ROOT=Path(__file__).resolve().parents[3];OWN=ROOT/'campaign-code/theory425/review-publication'
stage=Path(sys.argv[1]);stage=stage if stage.is_absolute()else ROOT/stage
view=OWN/sys.argv[2];assert view.parent==OWN and not view.exists()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
s=json.loads(stage.read_bytes());assert s['schema']=='Theory425StagedPublication-v1';overlay={r['destination']:r for r in s['outputs']};files={}
def source(path):return ROOT/(overlay[path]['staged']['path']if path in overlay else path)
def add(ref):
 ref={k:ref[k]for k in ['path','bytes','sha256']}
 p=source(ref['path']);actual=pin(p);assert actual['bytes']==ref['bytes']and actual['sha256']==ref['sha256'],ref
 assert not p.is_symlink()and p.resolve().is_relative_to(ROOT);assert p.stat().st_size<100000000
 if ref['path']in files:assert files[ref['path']]==(p,ref)
 files[ref['path']]=(p,ref);return p
def read(ref):return json.loads(add(ref).read_bytes())
cfg=read(s['configuration']);manifest=read(cfg['reviewed_frontier']['manifest'])
for ref in cfg['reviewed_frontier'].get('operator_dependencies',[]):add(ref)
for l in manifest['libraries']:
 read(l['admission']);rs=read(l['records'])
 for r in rs['records']:
  for p in r['evidence']:add(p)
q=read(cfg['reviewed_frontier']['current_receiver_qualifications'])
for r in q['qualifications']:
 for p in r['evidence']:add(p)
reg=read(cfg['checked_source_services']['manifest']);read(cfg['checked_source_services']['admission'])
for r in reg['services']:
 for p in [r['implementation'],*r['dependencies'],*r['evidence']]:add(p)
q=read(reg['receiver_qualifications'])
for r in q['qualifications']:
 for p in r['evidence']:add(p)
for name in ['apoly/reviewed_frontier_qualified.py','apoly/checked_source_service_qualified.py','apoly/checked_source_service.py']:
 add(pin(ROOT/name))
for r in reg['services'][-3:]:
 for k in ['positive','changed']:add(r[k])
add(s['manual'])
view.mkdir()
for dest,(origin,p)in sorted(files.items()):
 target=view/dest;target.parent.mkdir(parents=True,exist_ok=True);os.link(origin,target)
receipt=dict(schema='Theory425BoundedStagedFrontendView-v1',stage=pin(stage),view=str(view.relative_to(ROOT)),files=len(files),logical_file_bytes=sum(p['bytes']for _,p in files.values()),hardlinked_read_only=True,automatic_promotions=0,root_installation=False,configuration=s['configuration'],manual=s['manual'],file_pins=[p for _,p in files.values()],scope='Exact direct read sets of written qualified frontend and checked service registry, plus3 current service positive/changed requests; no native-policy historical view.')
(OWN/(sys.argv[2]+'-receipt.json')).write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({k:v for k,v in receipt.items()if k!='file_pins'}))
