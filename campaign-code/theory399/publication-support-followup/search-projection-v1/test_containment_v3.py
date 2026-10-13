"""Changed path guard only; prior actual-owner projection controls stay evidence."""
from pathlib import Path
from hashlib import sha256
import json,tempfile
from search_projection_validation_v3 import file_pin
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
count=0
def reject(root,path):
 global count
 try:file_pin(root,path)
 except ValueError:count+=1;return
 raise AssertionError('Hostile path admitted')
with tempfile.TemporaryDirectory(prefix='.containment-',dir=D)as value:
 root=Path(value);(root/'valid').write_text('exact input')
 (root/'nested').mkdir();(root/'link').symlink_to(root/'valid')
 assert file_pin(root,'valid')['bytes']==11
 for path in ['/tmp/external-projection-fixture','../external-projection-fixture',root/'valid',None,7,'nested/../valid','link']:
  reject(root,path)
def pin(p):
 raw=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())
report=dict(schema='Theory399SearchProjectionContainmentControls-v3',status='PASS',automatic_promotions=0,hostile_paths_rejected=count,ordinary_relative_pin_verified=True,implementation=pin(Path(__file__)),validator=pin(D/'search_projection_validation_v3.py'),unchanged_mathematical_projection_controls=pin(D/'controls-v2.json'),mathematical_controls_replayed=False,public_execution_performed=False)
p=D/'containment-controls-v3.json';assert not p.exists();p.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(pin(p)))
