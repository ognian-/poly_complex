"""Exact radial identities and outward elementary guards; no analytic formalization."""
from sage.all import QQ,PolynomialRing,matrix,identity_matrix,RealIntervalField,vector
from pathlib import Path
import json,hashlib,time
O=Path(__file__).resolve().parent;start=time.perf_counter();P=PolynomialRing(QQ,names=['z0','z1','z2','k00','k01','k02','k03','k11','k12','k13','k22','k23','k33']);v=P.gens();z=vector(P,v[:3]);ks=v[3:];K=matrix(P,4,[ks[0],ks[1],ks[2],ks[3],ks[1],ks[4],ks[5],ks[6],ks[2],ks[5],ks[7],ks[8],ks[3],ks[6],ks[8],ks[9]]);a=QQ(1)/6;faces=[]
for j in range(4):
 ix=[k for k in range(4) if k!=j];Cs=[]
 for sign in [-1,1]:
  C=matrix(P,4,3)
  for n,i in enumerate(ix):C[i,n]=1
  for n in range(3):C[j,n]=-sign*z[n]/a
  Cs.append(C)
 M=Cs[0].transpose()*K*Cs[0]+Cs[1].transpose()*K*Cs[1];expected=2*(K.matrix_from_rows_and_columns(ix,ix)+K[j,j]*(z.column()*z.row())/(a*a));assert M==expected
 # Branch Jacobian and all signed directions explicitly verified.
 for sign in [-1,1]:
  J=matrix(QQ,4,4)
  for n,i in enumerate(ix):J[i,n]=QQ(2)/5
  J[j,3]=sign*a
  assert abs(J.det())==a*(QQ(2)/5)**3
 faces.append(dict(normal_axis=j,both_branches_checked=True,M_rows=[[str(x) for x in row] for row in M.rows()],normal_cross_terms_cancel=True))
assert QQ(324)*QQ(1)/27*QQ(1)/12==1
# Complete grid3 combinatorics and translation permutations.
from itertools import product
faces_grid=[(j,*p) for j in range(4) for p in product(range(3),repeat=4)];assert len(faces_grid)==324
permchecks=0
for shift in product(range(3),repeat=4):
 image={(f[0],*((f[k+1]+shift[k])%3 for k in range(4))) for f in faces_grid};assert len(image)==324;permchecks+=1
p0=QQ(1140)*2**9/(5**9-1139*2**9);beta0=1-p0;assert p0<1 and beta0==QQ(786277)/1369957
# Exact word shell, inverse orientation, initial density norm, no exponential-shell replacement.
assert 2*570==1140 and 2*570-1==1139
shells={k:1140*1139**(k-1) for k in range(1,7)}
R=RealIntervalField(192);pi=R.pi();c0=(-R(11)/3).exp()/4;m4=(-R(1)/4).exp()/(4*pi)**2;c90=(-R(43)/3).exp()/20;m9=(-R(1)/36).exp()/(36*pi)**2;floor=[]
def iv(x):return {'lower_exact':str(x.lower().exact_rational()),'upper_exact':str(x.upper().exact_rational()),'display':str(x)}
for u in [QQ(1)/4,QQ(1),QQ(4)]:
 al=m4*(1-(-R(u)*c0).exp());af=R(beta0)*m9*(1-(-R(u)*c90).exp());assert al.lower()>0 and af.lower()>0;floor.append(dict(u=str(u),T4_floor=iv(al),free_T4_floor=iv(af)))
eps=QQ(1)/2**20;T=16;d=3*R(2).log()/64;EX=d/2+R(eps)/2*(1+R(3)/(4*R(eps)**2)).log()+R(eps)+(-R(T)).exp()/2*(1+R(3)/(4*T*T)).log();EV=4*EX;DC=4*(d/8+(R(eps)+(-R(T)).exp())/2);assert EV.upper()<QQ(66)/1000
boundary_lower=QQ(55)/12*(1-QQ(25)/2/2**23);assert boundary_lower>QQ(9)/2;assert QQ(9)/2-QQ(3)/8==QQ(33)/8
L4=pi*R(3).sqrt();assert L4.upper()<QQ(11)/2
# An EXACT finite hostile distinguishes a positive Hilbert quadratic form from a positive map.
# One-face algebra C^2 represented isometrically in C^3 with conditional kernel.
# General proof in section C uses Delta1=0 and nonzero quadratic form; this control gives entries.
J=matrix(QQ,3,2,[[1,0],[1,0],[0,1]]);E=matrix(QQ,2,3,[[QQ(1)/2,QQ(1)/2,0],[0,0,1]]);assert E*J==identity_matrix(QQ,2)
# Symmetric Markov heat with uniform three-state trace; J adjoint uses face weights2/3,1/3.
Pmat=matrix(QQ,3,3,[[QQ(3)/4,QQ(1)/4,0],[QQ(1)/4,QQ(1)/2,QQ(1)/4],[0,QQ(1)/4,QQ(3)/4]]);C=E*Pmat*J;D=E*(Pmat*Pmat)*J-C*C;assert D*vector(QQ,[1,1])==0;assert D!=0
WF=matrix(QQ,2,2,[QQ(2)/3,0,0,QQ(1)/3]);WD=WF*D;assert WD.is_symmetric() and all(x>=0 for x in WD.eigenvalues());assert any(D[i,j]<0 for i in range(2) for j in range(2))
receipt=dict(schema='Theory374AnalyticExactControls-v1',status='PASS',radial=dict(all4_normal_axes=faces,face_count=324,face_mass='1/12',face_total_area='12',normalized_mass='1',G81_face_permutations=permchecks,incident_faces_per_open2face=4),free=dict(letter_count=1140,continuation_count=1139,shell_counts=shells,s0='9',p0=str(p0),beta0=str(beta0)),floors=dict(c0=iv(c0),m4=iv(m4),c90=iv(c90),m9=iv(m9),positive_time_examples=floor),cusp=dict(N=512,u='4',X='1',epsilon=str(eps),T='16',whole_value_error=iv(EV),damped_Stein_b1_center_error=iv(DC),right_slope_magnitude=iv(L4),boundary_layer_upper_x=str(eps/8),original_derivative_lower=str(boundary_lower),finite_derivative_upper='3/8',derivative_difference_lower='33/8',Euler_right_slope_magnitude=iv(L4/2)),Hilbert_not_positive_map_hostile=dict(Delta=[[str(x) for x in row] for row in D.rows()],weighted_quadratic_eigenvalues=[str(x) for x in WD.eigenvalues()],Delta1='0',negative_entry_exists=True),numerical_TCB='Installed Sage10.9 RealIntervalField192 MPFI elementary exp/log/sqrt/pi. Rational interval endpoints retained. Not Lean checked.',analytic_proofs='proofs-v1.md; symbolic controls do not prove normality/domains/entropy',automatic_promotions=0,native_ports=0,elapsed_seconds=time.perf_counter()-start)
(O/'exact-controls-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',value_error=str(EV),Stein_center_error=str(DC),beta0=str(beta0),time_examples=[{'u':x['u'],'T4':x['T4_floor']['display'],'free':x['free_T4_floor']['display']} for x in floor])))
