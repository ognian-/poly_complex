from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
z=json.load(gzip.open('campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz','rt'))
M={int(k):matrix(ZZ,*v['shape'],{(i,j):a for i,j,a in v['entries']})for k,v in z['maps'].items()}
d4,d5,d6=[M[i]for i in [4,5,6]];assert d4*d5==0 and d5*d6==0
# Obtain a primitiveambientbasis through Hermitenormalform oftransposedinjectivemap.
S,U,V=d6.smith_form();r=d6.rank();assert r==d6.ncols() and all(S[i,i]==1 for i in range(r))
h5=V*S.T*U;assert h5*d6==1
P5=identity_matrix(ZZ,d5.ncols())-d6*h5;assert P5*P5==P5 and h5*P5==0
S5,U5,V5=d5.smith_form();r5=d5.rank();assert all(S5[i,i]==1 for i in range(r5))
Sinv=zero_matrix(ZZ,S5.ncols(),S5.nrows())
for i in range(r5):Sinv[i,i]=1
h4=P5*V5*Sinv*U5;assert d6*h5+h4*d5==1 and h5*h4==0
# Reconstruct integral4cycle primitive: d4kernel exactlyim d5.
K4=d4.right_kernel_matrix().T;assert d5*h4*K4==K4
# Actualchangedchains/cycles, integralpreservationandmissingtargetguard.
x=vector(ZZ,[((i*i+3*i)%17)-8 for i in range(d5.ncols())]);c=d5*x;b=h4*c;assert d5*b==c and b in ZZ**len(b)
y=vector(ZZ,[i%7-3 for i in range(d6.ncols())]);c5=d6*y;assert h5*c5==y
bad=vector(ZZ,[int(i==0)for i in range(d5.nrows())]);assert d4*bad!=0
# Persistactualhomotopies for reuse; largezeroarrays remain sparse.
def pack(A):return dict(shape=[A.nrows(),A.ncols()],entries=[[int(i),int(j),int(v)]for(i,j),v in A.dict().items()])
payload=dict(schema='Theory419SignedIntegralHomotopyMatrices-v1',degree=21,h4=pack(h4),h5=pack(h5),P5=pack(P5),automatic_promotions=0)
(D/'signed-contraction-matrices-v1.json.gz').write_bytes(gzip.compress((json.dumps(payload,separators=(',',':'))+'\n').encode(),mtime=0))
out=dict(schema='Theory419SignedIntegralSourceContraction-v1',status='PASS',automatic_promotions=0,actual_internal_strand=21,dimensions={str(i):M[i].dimensions()for i in M},unit_Smith_ranks=[r5,r],identities=['h5 d6=I6','d6 h5+h4 d5=I5','d5 h4=I on ker d4','h5 h4=0'],changed_integral4cycle_filled=True,changed_integral5cycle_filled=True,noncycle_rejected=True,source='2609.19560v1 weakselfhomotopy/comparisonrecursion lines499-527; sourcefieldassumptions replacedbyexplicitunitSmithintegralitychecks onactualZreceiver.',authority='Actualintegralconstructivehomotopies onstrand21; no uniformstrandresolution, geometriccellularbarcomparison or cuptransfer.',remaining='Findsymbolicuniformunitcontraction orfirstnonunitstrand; supplyoriginalgeometricchainmaps beforetransportinghighercochains.')
(D/'signed-contraction-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS integralcontraction',r5,r,flush=True)
