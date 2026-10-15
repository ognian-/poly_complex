from sage.all import *
from pathlib import Path
import json,itertools,time
D=Path(__file__).parent;start=time.time();F3=GF(3);P=PolynomialRing(F3,'x');x=P.gen();K=P.fraction_field();outputs=[]
for g in [2,3]:
 f=x**(2*g+1)-1
 # deRham Cech h_j=y/x^j. d h=(x f'−2j f)/(2x^(j+1)y) dx.
 omegaU=[]
 for j in range(1,g+1):
  a=F3(2*g+1-2*j)/2;b=F3(j)
  omegaU.append(a*x**(2*g-j))
 FF=matrix(F3,2*g);checks=[]
 for i in range(1,g+1):
  # h_i³=y*f/x^(3i); split Laurent powers into U,V, H1O.
  terms=[(2*g+1-3*i,F3(1)),(-3*i,F3(-1))];aU=P(0);hcoords=vector(F3,g)
  for n,c in terms:
   if n>=0:aU+=c*x**n
   elif 1<=-n<=g:hcoords[-n-1]+=c
  daU=f.derivative()*aU/2+f*aU.derivative()
  hol=-sum(hcoords[j]*omegaU[j]for j in range(g))-daU
  assert hol.degree()<g
  for k in range(g):FF[k,g+i-1]=hol[k]
  for k in range(g):FF[g+k,g+i-1]=hcoords[k]
  checks.append(dict(i=i,affine_gauge=str(aU)+'*y',H1O_coordinates=list(map(int,hcoords)),holomorphic_correction=str(hol)))
 # Cech cup: ResInfinity(h_j x^i dx/y)=ResInfinity(x^(i-j)dx)=-2delta_i,j-1=delta mod3.
 J=block_matrix([[zero_matrix(F3,g),identity_matrix(F3,g)],[-identity_matrix(F3,g),zero_matrix(F3,g)]])
 VV=J.inverse()*FF.transpose()*J
 assert FF*VV==0 and VV*FF==0
 a=2*g-block_matrix([[FF,VV]]).rank();assert a==1
 output=dict(genus=g,curve=f'y²=x^{2*g+1}−1',basis=[f'x^{i}dx/y'for i in range(g)]+[f'eta{i}'for i in range(1,g+1)],eta='(omegaU_i,omegaV_i,h_i=y/x^i), dh_i=omegaU_i−omegaV_i',omegaU=list(map(str,omegaU)),F=[list(map(int,r))for r in FF],V=[list(map(int,r))for r in VV],cup=[list(map(int,r))for r in J],F_rank=int(FF.rank()),V_rank=int(VV.rank()),a_number=int(a),Cech_gauge_checks=checks,scope='Actual mod3 deRham/BT1. No integral Z3 Frobenius lift/unit gauge is supplied.')
 if g==3:
  # Every image of a superspecial BT1 is contained in this canonical joint kernel.
  W=(FF**2).right_kernel().intersection((VV**2).right_kernel());WB=W.basis_matrix().transpose();output['joint_kernel_F2_V2_dimension']=W.dimension();output['joint_kernel_F2_V2_basis']=[list(map(int,r))for r in WB]
  output['joint_kernel_isotropic']=bool((WB.transpose()*J*WB).is_zero())
  output['joint_kernel_Frank']=int((FF*WB).rank());output['joint_kernel_Vrank']=int((VV*WB).rank())
  if W.dimension()==3:
   assert (WB.transpose()*J*WB).is_zero();assert W.has_coerce_map_from(W)
   output['conditional_actual_kernel_identification']='If the image of original contravariant f* mod3 has dimension3, it equals kerF² intersect kerV²; use the already proved order27 and killed3 to establish dimension3. This identifies the embedded image lattice modulo3, hence ker(f) as quotient of original J7 Dieudonne module, but not the original matrix f*, target identification or pairing transport.'
   # Quotient using complementary standard columns.
   cols=list(W.basis());span=W
   for e in VectorSpace(F3,6).basis():
    if e not in span:cols.append(e);span=VectorSpace(F3,6).span(cols)
   Bmat=matrix(F3,cols).transpose();Fb=Bmat.inverse()*FF*Bmat;Vb=Bmat.inverse()*VV*Bmat
   fq=Fb[3:,3:];vq=Vb[3:,3:];output['quotient_F']=[list(map(int,r))for r in fq];output['quotient_V']=[list(map(int,r))for r in vq];output['quotient_a']=3-block_matrix([[fq,vq]]).rank()
 outputs.append(output)
(D/'hyperelliptic-BT1-output-v1.json').write_text(json.dumps(dict(schema='Theory417ActualHyperellipticCechBT1-v1',status='PASS',automatic_promotions=0,receivers=outputs,source_credit=0,hostiles=['AS3 mod3module is a different curve and cannot supply these matrices.','A5 F4=−9 alone cannot determine this one-step mod3 extension.','Joint kernel identifies the actual embedded3-primary subquotient only after the actual degree/killed3 and target superspecial hypotheses; it does not supply coefficientwise Hermitian map.'],seconds=time.time()-start),indent=2,default=str)+'\n');print('PASS actual A5 J7BT1',[(r['genus'],r.get('joint_kernel_F2_V2_dimension'))for r in outputs])
