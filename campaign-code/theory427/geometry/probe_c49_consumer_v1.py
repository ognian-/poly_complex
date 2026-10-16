from sage.all import *
import json,hashlib
from pathlib import Path
D=Path(__file__).parent; p=Path('campaign-code/theory427/root/expanded-prym-lattice-output-v1.json');d=json.load(open(p))
G=matrix(QQ,d['restricted_gram']);O=matrix(QQ,d['observer_on_saturation']);W=matrix(QQ,d['W_in_saturation'])
O=O.transpose()
assert O.is_invertible() and W.rank()==2 and G.rank()==2 and W*G==0
U=G.left_kernel().basis_matrix(); rows=list(U.rows())
for e in identity_matrix(QQ,8).rows():
 if matrix(QQ,rows+[e]).rank()>len(rows):rows.append(e)
C=matrix(QQ,rows);assert C.is_invertible();Q=C[6:,:]*G*C[6:,:].transpose();assert Q.is_invertible()
L=C.inverse()[:,:6];A=O.inverse()*L
assert U*O*A==identity_matrix(QQ,6) and C[6:,:]*O*A==0
out=dict(schema='Theory427ActualC49GeometryConsumer-v1',status='PASS',input=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),actual_W_span_contained_in_six_dimensional_radical=True,radical_basis=[list(map(str,r))for r in U],chosen_quotient_gram=[list(map(str,r))for r in Q],radical_coordinates_from_actual_observer=[list(map(str,r))for r in A],positive='Actual eight-coordinate observer recovers all six restricted-pairing-radical coordinates, including the two-dimensional W subspace, while the quotient by the full radical has rank2 nondegenerate alternating form.',hostile='Discarding the new even-character coordinate restores the old observer kernel; radical of the restricted pairing is not the kernel of the full current observer.',guard='All statements on the literal C49 eight-span overQ. No canonical integral complement, full98 inverse, K3NS identification or original134/18/84/Work2 comparison.',automatic_promotions=0,root_adjudicated=False)
(D/'c49-consumer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
