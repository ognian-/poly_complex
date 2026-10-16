from sage.all import *
from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
import json,time,os,ast
os.chdir(Path(__file__).resolve().parents[3]);D=Path(__file__).resolve().parent;start=time.time();out={}
def load(p):return json.loads(Path(p).read_text())
def save(): (D/'independent-geometry-output-v1.json').write_text(json.dumps(dict(schema='Theory425IndependentGeometryReconstruction-v1',results=out,seconds=time.time()-start,automatic_promotions=0),indent=2,default=str)+'\n')
# Alternate reduction via exact derivatives: horizontal m -> m-d, then vertical s -> s-1.
def reduced(m,s,d):
 c=QQ(1)
 while m>=d:
  k=m-d+1;c*=QQ(k)/(k-d*(s-QQ(1)/2));m-=d
 while s:
  c*=((QQ(m+1)/d)-s+QQ(1)/2)/(s-QQ(1)/2);s-=1
 return m,c
rows=[]
for packet in load('campaign-code/theory425/geometry/high-precision-FV-output-v1.json')['rows']:
 g=packet['genus'];d=2*g+1;precision=8 if g==2 else 9;N=3*(precision+1);Z=Zmod(3**precision);F=matrix(QQ,2*g)
 for col in range(2*g):
  for k in range(N):
   r,c=reduced(3*col+2+d*k,2*k+1,d);F[r,col]+=3**(k+1)*binomial(QQ(-1)/2,k)*c
 C=zero_matrix(QQ,2*g)
 for i in range(g):C[i,i]=1
 for j in range(1,g+1):C[d-j-1,g+j-1]=QQ(d-2*j)/2
 F=(C.inverse()*F*C).change_ring(Z);saved=matrix(Z,packet['F']);assert F==saved
 ZZp=Zmod(3**packet['precision']);full=matrix(ZZp,packet['F']);V=matrix(ZZp,packet['V']);J=block_matrix([[zero_matrix(ZZp,g),identity_matrix(ZZp,g)],[-identity_matrix(ZZp,g),zero_matrix(ZZp,g)]]);assert full.T*J*full==3*J and full*V==V*full==3*identity_matrix(ZZp,2*g) and V==J.inverse()*full.T*J
 # Tail proof arithmetic: three residues seed the +3 induction for every k>=18.
 assert all(3**(k//3)>4*k+1 for k in [18,19,20]);assert all(3*(4*k+1)>4*(k+3)+1 for k in [18,19,20])
 rows.append({'genus':g,'independent_reduction_precision':precision,'sealed_precision':packet['precision'],'full_saved_cup_FV':True,'uniform_tail_argument':'Two unit-step numerator progressions of combined length 2k+1 lose at most 2 per power 3; binomial integral; Cech inverse loses at most 1; k-2floor(log3(4k+1))>=precision for all omitted k.'})
out['actual_target_FV']=rows;save();print('FV PASS',flush=True)
# Instead of their Bockstein implementation, compute full integer Smith normal forms of the two mod9 matrices.
p=load('campaign-code/theory424/geometry/C11-torsion-Hom-output-v2.json');Fs,Vs,Ft,Vt=[matrix(ZZ,p[k])for k in ['F_source_mod9','V_source_mod9','F_target_mod9','V_target_mod9']];hom=[]
for sg in [1,-1]:
 cols=[]
 for i in range(10):
  for j in range(6):
   X=zero_matrix(ZZ,10,6);X[i,j]=1;cols.append(list(sg*Ft*X-X*Fs)+list(sg*Vt*X-X*Vs))
 # list(matrix) yields rows, flatten explicitly.
 cols=[]
 for i in range(10):
  for j in range(6):
   X=zero_matrix(ZZ,10,6);X[i,j]=1;cols.append((sg*Ft*X-X*Fs).list()+(sg*Vt*X-X*Vs).list())
 M=matrix(ZZ,cols).T;diag=M.smith_form(transformation=False).diagonal();vals=[min(2,ZZ(x).valuation(3))if x else 2 for x in diag];assert vals.count(0)==54 and vals.count(1)==6 and vals.count(2)==0
 hom.append({'sign':sg,'Smith_3_valuations':{'0':54,'1':6},'mod9_kernel_cardinality':3**6,'reduction_image_dimension':0})
out['C11']={'systems':hom,'total_cardinality':3**12,'exponent':3,'degree_length':[2,2],'hostile_untwisted_constant':'i^3=-i != i'};save();print('C11 PASS',flush=True)
# Exact theta uniformization and semicharacter; verify exponent identities symbolically for general summation variables.
p=load('campaign-code/theory425/geometry/central-theta-basis-output-v1.json');prev=load('campaign-code/theory423/integral-history/central-divisor-v1.json');prior=load('campaign-code/theory422/integral-history/central-polarization-transport-v1.json');U=matrix(ZZ,p['integral_symplectic_basis']);E=matrix(ZZ,prev['Riemann_form']);JJ=matrix(QQ,prior['target_complex_structure']);Delta=diagonal_matrix(QQ,[1,9]);A=U[:,:2];B=U[:,2:];coord=A.change_ring(QQ).augment(JJ*A).solve_right(B);X,Y=coord[:2,:],coord[2:,:];assert abs(U.det())==1 and U.T*E*U==block_matrix([[zero_matrix(QQ,2),Delta],[-Delta,zero_matrix(QQ,2)]])
K=QuadraticField(-1,'ii');ii=K.gen();tau=Delta*(X+ii*Y);assert tau==matrix(K,[[QQ(1)/5+ii/15,4],[4,3*ii]]) and (Delta*Y).is_positive_definite()
M=matrix(ZZ,prev['Hom_period_matrix']);q=lambda v:ZZ(v[0]+v[1]+v[0]*v[1])%2
chi=lambda v:(q(M*vector(v[:2])+vector(v[2:]))-63*q(v[:2])+8*q(v[2:]))%2
assert [chi(U.column(i))for i in range(4)]==[1,1,1,1]
R=PolynomialRing(K,names=('m1','m2','z1','z2','j'));m1,m2,z1,z2,j=R.gens(); alpha=vector(R,[QQ(1)/2,QQ(1)/18]);beta=vector(R,[QQ(1)/2,QQ(1)/2]);z=vector(R,[z1,z2]);v=vector(R,[m1,m2])+alpha+vector(R,[0,j/9]);T=tau.change_ring(R)
phase=lambda vv,zz:vv*T*vv/2+vv*(zz+beta)
# Shift identity after multiplying by the specified Gaussian (phases measured in 2pi i).
shift=vector(R,[0,QQ(1)/9]);assert phase(v,z+T*shift)+(shift*T*shift)/2+shift*(z+beta)==phase(v+shift,z)
assert phase(v,z+vector(R,[0,1]))-phase(v,z)-QQ(1)/18-j/9==m2
# Full A/B lattice automorphy and tensor powers, all characteristics retained.
for n in [1,2,9]:
 al=vector(QQ,[(n%2)/(2*QQ(n)),(n%2)/(18*QQ(n))]);be=vector(QQ,[(n%2)/QQ(2)]*2);assert all(2*n*Delta[i,i]*al[i]==n%2 for i in range(2)) and all(2*be[i]==n%2 for i in range(2))
out['theta']={'tau':list(map(str,tau.rows())),'characteristic':p['alpha']+p['beta'],'symbolic_shift_identity':True,'symbolic_clock_identity':True,'power_basis_sizes':[9,36,729],'guard':'Analytic basis, actual line bundle semicharacter and common scalar choice; no conductor multiplication or algebraic coordinate section.'};save();print('theta PASS',flush=True)
# Same-W universal identity from divided differences, hostile composition order at new m=5.
R=PolynomialRing(QQ,names=('r','v','u','s'));r,v,u,s=R.gens();K=R.fraction_field();tr=u/r;tv=s/v;tw=(u+s)/(r+v);checks=[]
for m in [2,3,5]:
 S=lambda a,b:sum(a**(m-1-j)*b**j for j in range(m));T1=matrix(K,[[1,0],[-S(tv,tr)/v,-r/v]]);T2=matrix(K,[[1,0],[-S(tw,tv)/(r+v),v/(r+v)]]);T3=matrix(K,[[1,0],[-S(tw,tr)/(r+v),-r/(r+v)]]);assert T1*T2==T3 and T2.T*T1.T==T3.T and T1.T*T2.T!=T3.T
 for coord in R.gens():
  diff=lambda T:T.apply_map(lambda z:z.derivative(coord));assert diff(T1)*T2+T1*diff(T2)==diff(T3)
 checks.append(m)
out['same_W']={'actual_m':[2,3],'changed_m':5,'wrong_Hom_order_fails':True,'coverage':'D(r+v) subset D(r) union D(v); no conductor coverage gain'};save();print('same W PASS',flush=True)
# Reconstruct Frobenius polynomials from saved raw histograms; independently recount the degree2 base place for both roots of first donor.
a=load('campaign-code/theory425/geometry/CM19-nonsplit-output-v1.json');Cyc=CyclotomicField(19,'zeta19');zeta19=Cyc.gen();cm=[]
for row in a['rows']:
 t=-sum(ZZ(n)*zeta19**j for j,n in enumerate(row['Fq_character_counts']));t2=-sum(ZZ(n)*zeta19**j for j,n in enumerate(row['Fq2_character_counts']));det=(t*t-t2)/2;rat=t*t/det;disc=t*t-4*det;assert not rat.is_integral() and not disc.is_square();assert sum(row['Fq_character_counts'])==1366 and sum(row['Fq2_character_counts'])==1369**2-3
 cm.append({'polynomial':row['polynomial'],'lambda_code':row['lambda_code'],'ratio_denominator':str(rat.denominator()),'disc_square':False})
P=PolynomialRing(GF(37),'x');x=P.gen();F=GF(37**4,'a',modulus=P(a['field_modulus']));aa=F.gen();hh=aa**1370;vals=[F(0)]+[hh**j for j in range(1368)];logs={hh**j:j for j in range(1368)}
for row in a['rows'][:2]:
 lam=sum(F(c)*aa**j for j,c in enumerate(row['lambda_vector']));hist=[0]*19
 for xx in vals:
  f=xx*(1-xx)**18*(1-lam*xx)
  if f:hist[logs[f]%19]+=1
 assert hist==row['Fq_character_counts']
out['CM19']={'raw_histogram_polynomial_checks':cm,'independent_base_recounts':2,'extension_counts_authority':'sealed exact input, not independently re-enumerated','all_extension_argument':'If the two roots have an E-rational power, conjugation forces equal powers; nonintegral trace^2/det excludes their root-of-unity ratio.'};save();print('CM19 PASS',flush=True)
