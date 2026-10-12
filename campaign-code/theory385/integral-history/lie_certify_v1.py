from pathlib import Path
import json,gzip
from sage.all import matrix,ZZ
D=Path(__file__).resolve().parent;r=json.load(gzip.open(D/'lie-full-weight10-v1.json.gz','rt'));X=matrix(ZZ,r['boundary_coordinates_in_saturated_kernel']);S,U,V=X.smith_form();assert U*X*V==S and all(S[i,i]==1 for i in range(300));R=V.matrix_from_columns(range(300))*U;assert X*R==matrix.identity(ZZ,300)
(D/'lie-weight10-rightinverse-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(right_inverse=[list(r)for r in R.rows()],identity='X*R=I300 over Z',right_inverse_shape=R.dimensions(),all_three_order2_classes_killed_by_full_allowed_boundary=True),default=int).encode(),mtime=0));print(R.dimensions())
