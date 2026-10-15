"""Independent direct equation and flatness-input audit, without author execution."""
from sage.all import *
from pathlib import Path
import json, time
D=Path(__file__).parent; started=time.monotonic()
old=json.load(open('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json'))
saved=json.load(open('campaign-code/theory420/geometry/cubic-closure-output-v1.json'))
R=PolynomialRing(QQ,6,'x'); x=R.gens()
g=list(map(R,old['generator_order'])); L=list(map(R,old['F_lift']))
M=matrix(R,[[x[0],x[1],x[3]],[x[1],x[2],x[4]]])
pairs=[(0,1),(0,2),(1,2)]
def minors(A):return [A[0,i]*A[1,j]-A[0,j]*A[1,i] for i,j in pairs]
assert minors(M)==g[:3]
I=R.ideal(g[:3]); IT=R.ideal(g)
assert I.dimension()==4 and IT.dimension()==3
assert I.quotient(R.ideal(g[3]))==I
# Actual Hilbert--Burch columns, including their orientation.
HB=matrix(R,[[M[0,2],M[1,2]],[-M[0,1],-M[1,1]],[M[0,0],M[1,0]]])
assert matrix(R,[g[:3]])*HB==0
assert R.ideal(HB.minors(2))==I
def monomials(n):return [prod(x[i]**e[i] for i in range(6)) for e in IntegerVectors(n,6)]
m2=monomials(2);m3=monomials(3);gb=IT.groebner_basis();b2=[m for m in m2 if m.reduce(gb)==m]
params=[]
for i in range(2):
 for j in range(3):
  for k in range(6):
   A=matrix(R,2,3);A[i,j]=x[k];params.append((A,R(0),[R(0)]*4))
for q in m2:params.append((matrix(R,2,3),q,[R(0)]*4))
for i in range(4):
 for k in range(6):
  ll=[R(0)]*4;ll[i]=x[k];params.append((matrix(R,2,3),R(0),ll))
def coeff(f,ms):return vector(QQ,[f.monomial_coefficient(m) for m in ms])
Jcols=[];Tcols=[]
for A,q,ll in params:
 dg=[M[0,i]*A[1,j]+A[0,i]*M[1,j]-M[0,j]*A[1,i]-A[0,j]*M[1,i] for i,j in pairs]+[q]
 Jcols.append(coeff(sum(L[i]*dg[i]+ll[i]*g[i] for i in range(4)),m3))
 Tcols.append(vector(QQ,sum([list(coeff(v.reduce(gb),b2)) for v in dg],[])))
J=matrix(QQ,Jcols).transpose();T=matrix(QQ,Tcols).transpose();V=matrix(QQ,saved['slice_basis']).transpose()
assert J.rank()==55 and V.rank()==18 and (J*V).rank()==10
assert (T*J.right_kernel_matrix().transpose()).rank()==8
assert (T*V*(J*V).right_kernel_matrix().transpose()).rank()==8
# Construct the nonlinear restriction from the defining matrix over an
# independent coefficient ring, then test every annihilator polynomial.
A=PolynomialRing(QQ,18,'u');u=A.gens();P=PolynomialRing(A,6,'x');xx=P.gens();v=V*vector(A,u)
MM=matrix(P,[[xx[0],xx[1],xx[3]],[xx[1],xx[2],xx[4]]]);n=0
for i in range(2):
 for j in range(3):
  for k in range(6):MM[i,j]+=v[n]*xx[k];n+=1
Q=P(g[3])
for q in m2:Q+=v[n]*P(q);n+=1
LL=list(map(P,L))
for i in range(4):
 for k in range(6):LL[i]+=v[n]*xx[k];n+=1
assert n==81
GG=minors(MM)+[Q]
delta=sum(LL[i]*GG[i]-P(L[i]*g[i]) for i in range(4))
cs=vector(A,[delta.monomial_coefficient(P(m)) for m in m3])
ann=(J*V).left_kernel_matrix();assert ann.nrows()==46 and (ann*cs).is_zero()
nonlinear_degree=max(f.degree() for f in cs);assert nonlinear_degree<=3
# The author's outside-slice pair is independently substituted to check a
# genuine failure of extension to the full parameter space.
ep=vector(QQ,81);ep[0]=ep[24]=1
dm=sum((ep[i]*params[i][0] for i in range(81)),matrix(R,2,3))
bad=coeff(sum(L[i]*minors(dm)[i] for i in range(3)),m3)
ob=J.left_kernel_matrix()*bad;assert not ob.is_zero()
out=dict(schema='Theory420IndependentCubicReview-v1',status='PASS',
  full_jacobian_rank=55,slice_dimension=18,restricted_jacobian_rank=10,
  nonlinear_annihilator_identities=46,actual_restricted_degree=int(nonlinear_degree),normal_tangent_image_rank=8,
  minor_ideal_height=2,quadric_nonzerodivisor=True,surface_projective_dimension=2,
  hilbert_burch_syzygies_exact=True,outside_slice_obstruction=list(map(str,ob)),
  geometric_conclusion='On the open grade-two plus quadric-regular locus, the Hilbert--Burch mapping cone has fiberwise exact fixed shifts. The relative flatness criterion gives a flat family. The smooth8D slice maps unramified to Hilb(X), whose tangent dimension8 forces its local ring regular.',
  boundary='Written scheme-theoretic inference, not formal proof; inherited interpretation of normal tangent Hom and fixed cohomology class retained.',
  seconds=time.monotonic()-started,automatic_promotions=0)
(D/'cubic-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
