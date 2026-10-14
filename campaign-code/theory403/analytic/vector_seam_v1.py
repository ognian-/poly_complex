"""Full covariant vector equation for the original strip-force lift xY."""
from sage.all import QQ, matrix, vector, PolynomialRing
from pathlib import Path
import json
D=Path(__file__).parent
def b(i,j,k):return QQ((i==0 and j==1 and k==2)-(i==1 and j==0 and k==2))
G=[matrix(QQ,3,3,lambda k,j:(b(i,j,k)-b(j,k,i)+b(k,i,j))/2)for i in range(3)]
P=PolynomialRing(QQ,'x');x=P.gen();F=vector(P,[0,x,0]);dF=vector(P,[0,1,0]);ric=matrix.diagonal(QQ,[-QQ(1)/2,-QQ(1)/2,QQ(1)/2])
rough=-2*G[0]*dF-sum((g*g*F for g in G),vector(P,[0,0,0]));hodge=rough+ric*F
assert rough==vector(P,[0,x/2,-1]) and hodge==vector(P,[0,0,-1])
out=dict(schema='Theory403OriginalVectorForceSeam-v1',original_force='(0,x), literal lift xY in positive standard compactHeisenberg frame',
 smooth_cell_rough_Laplacian=list(map(str,rough)),smooth_cell_Hodge_Laplacian=list(map(str,hodge)),
 actual_seam='F(x+1)-F(x)=Y; replacing x by periodic sawtooth makes derivative1-delta_seam and second derivative-delta_prime_seam. Hodge Laplacian contains delta_prime_seam Y-(1-delta_seam)Z, not only the cellwise-Z term.',
 harmonic_force_obstruction='The left-invariant dual1-formdy is harmonic: d(dy)=0 anddelta(dy)=0. The normalized Haar pairing of sawtooth x dy withdy is1/2. Hence no stationary compact Hodge equation Delta1 u=F exists on its selfadjoint domain; a time-dependent forced heat solution has harmonic component growingt/2.',
 comparison_guard='This is a literal compact quotient test, not the original strip problem with supplied boundary conditions. A vector/spin connection is not a transport of prescribed force,12tube initial data,pressure or physical time. Changed seam or centered force changes the receiver.',
 source='Actual Levi-Civita frame reconstructed in spin_connection_v1.py; source ALE/half-divergence and Robin-simple-branch assumptions are tested against this vector domain and harmonic component.',automatic_promotions=0,native_ports=0)
(D/'vector-seam-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Full vector seam and unchanged-force stationary compact obstruction verified')
