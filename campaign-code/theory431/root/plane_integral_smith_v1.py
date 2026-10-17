"""Exact integral pairing presentation of the literal512plane coefficient module."""
from sage.all import *
from pathlib import Path
from collections import Counter
import itertools,json
D=Path(__file__).resolve().parent
labels=list(itertools.product(range(8),repeat=3))
entry={0:0,1:1,2:-6,3:43}
G=matrix(ZZ,512,512,lambda i,j:entry[sum(a==b for a,b in zip(labels[i],labels[j]))])
assert G*G==64*G
sn=G.smith_form(transformation=False);ds=[abs(ZZ(v))for v in sn.diagonal()if v]
assert len(ds)==344 and all(64%d==0 for d in ds)
out=dict(schema='Theory431PlaneIntegralPairingPresentation-v1',status='PASS',rank=344,kernel_rank=168,
 entry_by_equal_coordinates=entry,smith_multiplicities={str(k):v for k,v in Counter(ds).items()},
 pairing_cokernel_free_rank=168,pairing_cokernel_torsion_order=str(prod(ds)),
 projector_identity='G^2=64G',
 guards=['This is the actual512plane intersection matrix, but its cokernel is a coefficient-pairing presentation, not ambient integralH4 saturation or torsion.','The radical is factored as an integral saturated kernel; identifying its quotient with the entire integral geometric lattice still requires the original24/Pham comparison.','Finite Haar orthogonality does not make its basis unimodular.'],automatic_promotions=0)
(D/'plane-integral-smith-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['smith_multiplicities'])
