from pathlib import Path
from hashlib import sha256
import json
from sage.all import Matrix,ZZ
R=Path(__file__).resolve().parents[3]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p='campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json';x=json.loads((R/p).read_bytes())
B=Matrix(ZZ,x['joint_saturated_exceptional_basis']);T=Matrix(ZZ,x['individual_to_saturated']);M=Matrix(ZZ,x['primitive_individual_targets'])
assert T*B==M
out=dict(schema='Theory371RootJointTargetBinding-v2',status='PASS',previous=pin('campaign-code/theory371/root/independent-joint-lattice-v1.json'),input=pin(p),actual_12_target_rows_equal_previously_checked_product=True,qualification='Previous identities/Smith check used T*B as M. This narrow check binds that M to the actual12 supplied primitive target rows; no prior Smith calculation is replayed.',automatic_promotions=0)
f=R/'campaign-code/theory371/root/independent-joint-target-binding-v2.json';assert not f.exists();f.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(out))
