"""Koszul -> Levi-Civita spin connection on the actual Heisenberg carrier."""
from sage.all import QQ, QuadraticField, matrix, vector, identity_matrix, RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(-1,'ii');ii=K.gen();R=RealIntervalField(200)
sig=[matrix(K,[[0,1],[1,0]]),matrix(K,[[0,-ii],[ii,0]]),matrix(K,[[1,0],[0,-1]])]
c=[-ii*s for s in sig];I=identity_matrix(K,2)
def bracket(i,j,k):return QQ((i==0 and j==1 and k==2)-(i==1 and j==0 and k==2))
Gamma=[[[ (bracket(i,j,k)-bracket(j,k,i)+bracket(k,i,j))/2 for k in range(3)]for j in range(3)]for i in range(3)]
A=[sum((Gamma[i][j][k]/4*c[j]*c[k]for j in range(3)for k in range(3)),matrix(K,2))for i in range(3)]
connection=sum((c[i]*A[i]for i in range(3)),matrix(K,2));assert connection==-I/4
# Scalar curvature directly from R(X,Y)Z, with constant frame coefficients.
G=[matrix(QQ,3,3,lambda k,j:Gamma[i][j][k])for i in range(3)]
curv={}
for i in range(3):
 for j in range(3):curv[i,j]=G[i]*G[j]-G[j]*G[i]-sum((bracket(i,j,k)*G[k]for k in range(3)),matrix(QQ,3))
ric=matrix(QQ,3,3,lambda j,k:sum(curv[i,j][i,k]for i in range(3)))
assert ric==matrix.diagonal(QQ,[-QQ(1)/2,-QQ(1)/2,QQ(1)/2])
assert ric.trace()==-QQ(1)/2
# On a constant spinor D0=0, Dgeo^2=1/16; Bochner Laplacian
# is -sum A_i²=3/16, matching Scal/4=-1/8.
bochner=-sum((a*a for a in A),matrix(K,2));assert bochner==3*I/16
assert connection**2==bochner+ric.trace()*I/4
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for n in [1,2,3]:
 z=2*R.pi()*n
 for ell in [1,2,4]:
  w=(z*z+2*z*ell).sqrt();lamb=[-R(1)/4-w,-R(1)/4+w]
  t=R(QQ(1)/20);heat=sum((-t*l*l).exp()for l in lamb)
  formula=2*(-t*(w*w+R(1)/16)).exp()*(t*w/2).cosh()
  assert (heat-formula).contains_zero()
  rows.append(dict(charge=n,oscillator_level=ell,Dirac_pair=[enc(x)for x in lamb],squared_heat_pair=enc(heat)))
out=dict(schema='Theory403ActualHeisenbergGeometricDirac-v1',
 receiver='Compact quotient Gamma\\H3 with actual positive left-invariant orthonormal X,Y,Z,[X,Y]=Z; trivial spin structure for displayed integer charges',
 conventions='c_j=-i sigma_j; D0=sum c_j X_j=sum sigma_j P_j, P_j=-i X_j',
 Christoffel=Gamma,spin_connection_matrices=[[[str(v)for v in row]for row in a.rows()]for a in A],
 geometric_Dirac='Dgeo=D0-1/4 I',geometric_square='Dgeo^2=(Px^2+Py^2+Pz^2)I+sigma3 Pz-(1/2)D0+1/16 I',
 scalar_curvature='-1/2',Lichnerowicz_constant_spinor_check=True,
 closed_domain='Dgeo is the selfadjoint closure of its smooth equivariant spinor core on the compact quotient, domain H1 spinors; Dgeo² has domain H2. The bounded connection correction leaves D(D0)=D(Dgeo), but changes spectrum and heat return.',
 actual_spectrum='Per charge z=2pi*n: unpaired -|z|-1/4 and pairs -1/4 +/- sqrt(z²+2|z|ell),ell>=1; per sign charge multiplicity |n| for standard lattice. Other spin structures and finite covers require their own equivariance.',
 heat_pair='2 exp[-t(z²+2|z|ell+1/16)] cosh[(t/2)sqrt(z²+2|z|ell)]',
 checks=rows,source='Ammann-Bar math/9801091, §1 equation1.1, §3 equations3.2 and Theorem3.1; independent Koszul reconstruction here',
 force_guard='The original strip force (0,x) still fails quotient seams. This spinor domain is now actual but is not a vector-force, Leray-pressure, E81-state or original physical-clock adapter.',
 hostile='D0-only scalar cosh correction omits a first-order -(1/2)D0 term in the geometric square; even constant spinors have Dgeo²=1/16 while scalar Laplacian is0.',
 automatic_promotions=0,native_ports=0)
(D/'spin-connection-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('Koszul, curvature, spin connection and nine chargewise heat pairs verified')
