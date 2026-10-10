"""Independent exact identities and primitive-lattice check of new CM15 targets."""
from pathlib import Path
from hashlib import sha256
import json,itertools
from sage.all import Matrix,ZZ,QQ,gcd
R=Path(__file__).resolve().parents[3]
p='campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json';raw=(R/p).read_bytes();x=json.loads(raw)
B=Matrix(ZZ,x['joint_saturated_exceptional_basis']);T=Matrix(ZZ,x['individual_to_saturated']);Tb=Matrix(QQ,[[QQ(a) for a in row] for row in x['saturated_to_individual']]);M=T*B
assert B.nrows()==12 and B.ncols()==1001 and B.rank()==12
assert T*Tb==Matrix.identity(QQ,12) and Tb*M==B
assert [int(a) for a in B.elementary_divisors()]==[1]*12
assert [int(a) for a in M.elementary_divisors()]==[1]*8+[5]*4
assert abs(T.det())==625
assert all(gcd(list(row))==1 for row in M.rows())
# This is the actual lattice argument, rather than a gcd assertion: primitive
# B rows, same rational row span as M, therefore B=span_Q(M) intersect Z^1001.
out=dict(schema='Theory371RootIndependentCM15JointLattice-v1',status='PASS',input=dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest()),row_rank=12,coordinates=1001,individually_primitive=True,joint_individual_index=625,joint_basis_primitive=True,exact_forward_and_inverse_identities=True,authority='Exact independent identities/Smith check plus primitive-row-module argument; source marking and Hodge target typing adjudicated separately.',algebraic_exceptional_cycle_claimed=False,automatic_promotions=0)
f=R/'campaign-code/theory371/root/independent-joint-lattice-v1.json';assert not f.exists();f.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(out))
