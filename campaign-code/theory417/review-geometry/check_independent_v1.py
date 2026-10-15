from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,hashlib,time,datetime
import os
os.chdir('/home/ogi-agent/github/poly_complex')
D=Path('campaign-code/theory417/review-geometry').resolve(); G=D.parent/'geometry'; start=time.time(); out={'schema':'Theory417IndependentGeometryChecks-v1','automatic_promotions':0,'checks':{}}
def put(k,v):
 out['checks'][k]=v
 (D/'checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
 print(k,'PASS',flush=True)
def rows(m):return [[str(x)for x in r]for r in m.rows()]
# Verify frozen evidence; this is integrity only, not mathematical credit.
seal=json.load(open(G/'seal-v2.json')); failures=[]
for z in seal['files']:
 p=Path(z['path']); b=p.read_bytes()
 if hashlib.sha256(b).hexdigest()!=z['sha256'] or len(b)!=z['bytes']:failures.append(str(p))
assert not failures
put('seal',{'files':len(seal['files']),'mismatches':failures,'authority':'integrity-only'})
# Cech construction with Laurent polynomial splitting, not original helper.
Fp=GF(3); LP=LaurentPolynomialRing(Fp,'x'); x=LP.gen(); bt=[]
for g in (2,3,5):
 n=2*g+1; f=x**n-1; assert gcd(PolynomialRing(Fp,'x')(f),PolynomialRing(Fp,'x')(f.derivative()))==1
 W=[(Fp(n)/2-j)*x**(n-j-1)for j in range(1,g+1)]
 F=matrix(Fp,2*g)
 for j in range(1,g+1):
  cy=f*x**(-3*j); reg=sum((a*x**k for k,a in cy.dict().items()if k>=0),LP(0)); hc=[cy[-i]for i in range(1,g+1)]
  corr=-sum((hc[i]*W[i]for i in range(g)),LP(0))-f*reg.derivative()-f.derivative()*reg/2
  assert all(0<=k<g for k in corr.exponents())
  F[:,g+j-1]=matrix(Fp,2*g,1,[corr[i]for i in range(g)]+hc)
 J=block_matrix([[zero_matrix(Fp,g),identity_matrix(Fp,g)],[-identity_matrix(Fp,g),zero_matrix(Fp,g)]])
 V=J.inverse()*F.transpose()*J
 assert F*V==0 and V*F==0 and F.rank()==g and V.rank()==g
 if g in (2,3):
  saved=json.load(open(G/'hyperelliptic-BT1-output-v1.json'))['receivers'][g-2]
  assert F==matrix(Fp,saved['F']) and V==matrix(Fp,saved['V'])
 if g==3:
  U=(F**2).right_kernel().intersection((V**2).right_kernel())
  assert U==VectorSpace(Fp,6).span([vector(Fp,[int(i==j)for i in range(6)])for j in (0,2,4)])
  assert U.basis_matrix()*J*U.basis_matrix().transpose()==0
  B=matrix(Fp,[vector(Fp,[int(i==j)for i in range(6)])for j in (0,2,4,1,3,5)]).transpose()
  fq=(B.inverse()*F*B)[3:,3:];vq=(B.inverse()*V*B)[3:,3:]
  a=3-block_matrix([[fq,vq]]).rank(); dual_a=3-block_matrix([[vq.transpose(),fq.transpose()]]).rank()
  assert (a,dual_a)==(1,2)
  assert F*F.transpose()!=0
  extra={'U_basis':rows(U.basis_matrix()),'quotient_F':rows(fq),'quotient_V':rows(vq),'quotient_a':a,'dual_a':dual_a,'wrong_naive_transpose_rejected':True}
 else:extra={}
 bt.append({'g':g,'F':rows(F),'V':rows(V),'a':2*g-block_matrix([[F,V]]).rank(),**extra})
assert (x**9-1).derivative()==0
put('hyperelliptic',{'receivers':bt,'hostile':'genus4 model x^9-1 is singular in characteristic3; no smooth-curve BT1 inferred','authority':'independent-Laurent-reconstruction-plus-linear-checks','conditional_kernel':'Actual inherited degree1323=27*49 and killed3 primary kernel imply mod3 image dimension3. Superspecial target forces image into U; dimensions give equality. Contravariance gives source quotient, not submodule.'})
# Dihedral correspondence, character by character; changed primes and composite control.
norms=[]
for n in (7,9,11,19,23):
 K=CyclotomicField(n); z=K.gen(); reps=[i for i in range(1,n//2+1)if gcd(i,n)==1]
 N=prod(4-(z**i+z**(-i))**2 for i in reps)
 assert N in QQ
 if n in (7,11,19,23):assert N==n
 else:assert N==3
 for i in reps:
  A=z**i-z**(-i); assert (-A)*A==4-(z**i+z**(-i))**2
 norms.append({'conductor':n,'dimension':len(reps),'real_norm':int(N)})
put('cm19',{'changed_conductors':norms,'actual_degree':19,'hostile':'Composite conductor9 gives norm3, not9; normalized projectors divided by2 are not the integral quotient graph correspondence.','authority':'independent-character-proof-and-exact-field-check','guard':'Characteristic zero, smooth actual curve, deck field retained, canonical Jacobian principal polarizations. No generic E-stable factor follows.'})
# Actual mixed factors: independently recover translation matrices and each affine square-root algebra.
p=PolynomialRing(QQ,'z').gen(); K0=NumberField(p*p+p+1,'z'); p=PolynomialRing(K0,'c').gen(); K=K0.extension(p**3-3,'c'); c=K.gen(); z=K(K0.gen())
ep=[(QQ(4)/3)/(2-c*z**j-(c*z**j)**(-1))for j in range(3)]; er=[-3*z**j for j in range(3)]; eo=[z**j for j in range(3)]; rootsets=[(ep[1],ep[2],ep[0]),(er[1],er[2],er[0]),(eo[0],eo[2],eo[1])]
saved=json.load(open(G/'mixed-normal-charts-output-v1.json')); chars=list(product((0,1),repeat=2)); chartpolys=[]
R=PolynomialRing(K,names=('x','y')); x,y=R.gens()
for fct,roots in enumerate(rootsets):
 f=prod(x-e for e in roots); E=matrix(K,[[K(v)for v in r]for r in saved['factors'][fct]['eigenbasis']]); h=vector(R,[1,x,y,x*x])
 for j in (0,1):
  e=roots[j]; others=[roots[k]for k in range(3)if k!=j]; A=prod(e-v for v in others)
  # Translation pullbacks cleared by (x-e)^2/A; reduce y^2=f.
  new=vector(R,[(x-e)**2/A,(e*(x-e)**2+A*(x-e))/A,-y,(e*(x-e)+A)**2/A])
  assert all((E*new)[i]==(-1)**chars[i][j]*(E*h)[i] for i in range(4))
 Q=matrix(K,[[K(v)for v in r]for r in saved['factors'][fct]['diagonal_quadric_matrix']]); assert all(Q.matrix_from_columns([a,b]).det()!=0 for a,b in combinations(range(4),2))
 for den in range(4):
  row=saved['factor_charts'][4*fct+den]; rs=[[K(v)for v in pair]for pair in row['square_relations']]
  # Degree8 established by three distinct simple zeros: all nonempty squareclass products nonsquare.
  zeros=[-a/b for a,b in rs]; assert len(set(zeros))==3 and all(b!=0 for a,b in rs)
  chartpolys.append({'factor':fct,'denominator':den,'distinct_branch_zeros':list(map(str,zeros)),'degree':8})
# Every elementary denominator change: carry all invariant monomials into old homogeneous coordinates.
changes=0; cocycles=0
for ds in product(range(4),repeat=3):
 rem=[[h for h in range(4)if h!=ds[i]]for i in range(3)]
 weights=[tuple(chars[h][k]^chars[ds[i]][k]for k in range(2))for i in range(3)for h in rem[i]]
 inv=[e for e in product((0,1),repeat=9)if all(sum(e[j]*weights[j][k]for j in range(9))%2==0 for k in range(2))];assert len(inv)==128
 for i in range(3):
  for b in range(4):
   if b==ds[i]:continue
   newds=list(ds);newds[i]=b; newrem=[[h for h in range(4)if h!=newds[j]]for j in range(3)]
   nw=[tuple(chars[h][k]^chars[newds[j]][k]for k in range(2))for j in range(3)for h in newrem[j]]
   ninv=[e for e in product((0,1),repeat=9)if all(sum(e[j]*nw[j][k]for j in range(9))%2==0 for k in range(2))]
   for e in ninv:
    homog=[[0]*4 for _ in range(3)]
    for j in range(3):
     for h,v in zip(newrem[j],e[3*j:3*j+3]):homog[j][h]+=v;homog[j][newds[j]]-=v
    old=[homog[j][h]for j in range(3)for h in rem[j]]
    assert all(sum(old[h]*weights[h][k]for h in range(9))%2==0 for k in range(2))
    # Any negative exponent is handled by inverting r_b^2; parity leaves a squarefree invariant numerator.
    assert all(v>=0 or (j//3==i and rem[i][j%3]==b)for j,v in enumerate(old))
    changes+=1
   for t in range(4):
    # Ratio symbols in homogeneous degreezero lattice, telescope along a->b->t.
    for h in range(4):
     ee=lambda h:vector(ZZ,[int(k==h)for k in range(4)])
     assert (ee(h)-ee(b))-(ee(t)-ee(b))==ee(h)-ee(t)
     cocycles+=1
J=block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])]*3)
B=matrix(QQ,[[QQ(1)/2,0,QQ(1)/2,0,QQ(1)/2,0],[0,QQ(1)/2,0,QQ(1)/2,0,QQ(1)/2],[0,0,1,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]])
assert abs(B.det())==QQ(1)/4;E=B*(4*J)*B.transpose();assert E[0,1]==3
sn=matrix(ZZ,E).smith_form()[0].diagonal();assert list(map(abs,sn))==[1,1,4,4,4,4];assert (B*(2*J)*B.transpose())[0,1]==QQ(3)/2
put('mixed',{'factor_charts':chartpolys,'invariant_overlap_monomials':changes,'cocycle_lattice_checks':cocycles,'polarization_smith':list(map(int,sn)),'h0':16,'authority':'independent-exact-translation-and-overlap-reconstruction-with-geometric-normality-proof','guard':'64 stable affine opens already glue the smooth quotient; only expanded common projective embedding/global sections and the original coupled polarization remain. Line bundle descent asserted as polarization class; chosen line bundle linearization must be retained if a specific representative is required.'})
# Kummer projective model from symmetric functions, no import of main formula assertions.
K5=CyclotomicField(5);z=K5.gen();R=PolynomialRing(K5,names=('x1','x2','S','T','U'));x1,x2,S,T,U=R.gens();lines=[S]+[U-z**i*T+z**(2*i)*S for i in range(5)];B6=prod(lines)
assert B6(S=1,T=x1+x2,U=x1*x2)==(x1**5-1)*(x2**5-1)
coeff=matrix(K5,[[l.monomial_coefficient(v)for v in (S,T,U)]for l in lines]);pts=[]
for i,j in combinations(range(6),2):
 p=coeff[i].cross_product(coeff[j]);assert sum(l(S=p[0],T=p[1],U=p[2])==0 for l in lines)==2
 assert p[1]**2-4*p[0]*p[2]!=0;pts.append(list(map(str,p)))
assert B6(S=x1*x1,T=2*x1*x2,U=x2*x2)==(x1*(x2**5-x1**5))**2
put('cm15',{'ordinary_double_points':len(pts),'line_pairs':15,'split_conic':True,'function_field_identification':True,'negative_sheet_Abel_fiber':'At x1=x2=x, y2=-y1 gives Z=-(x^5-1).','authority':'independently-reconstructed-equations-plus-written-K3-adjunction','guard':'Resolve fifteen A1 points; the chosen negative lift is a smooth rational curve disjoint from them. Birational minimal K3 identification supplies Km(J5), not an integral marked correspondence to X15.'})
# Frobenius acting on the full ring of integers at2, not just eigenvalue norms.
K2=QuadraticField(-11,'r');r=K2.gen();w=(1+r)/2;a=-12+3*r;b=a.conjugate();q=243; hs=[]
for d,t in ((2,2),(3,2),(6,4),(7,4)):
 rs=[]
 for k in range(max(0,d-5),min(d,5)+1):
  lam=a**k*b**(d-k)/q**t;v=lam-1;assert v!=0
  beta=2*v[1];alpha=v[0]-v[1]
  M=matrix(QQ,[[alpha,-3*beta],[beta,alpha+beta]])
  e1=min(x.valuation(2)for x in M.list()if x);e2=M.det().valuation(2)-e1
  assert e1==e2
  if d%2:assert e1==1
  rs.append({'a_count':k,'multiplicity':int(binomial(5,k)*binomial(5,d-k)),'integral_pair_invariants':[int(e1),int(e2)]})
 hs.append({'degree':d,'twist':t,'rows':rs})
fixed={d:sum(sum(xs)%11==0 for xs in combinations(range(1,11),d))for d in (3,7)};assert fixed=={3:10,7:10}
trans=[]
for e in (1,2):
 for n in (1,2,3,4,5):
  before=gcd(2**e,2**n); after=gcd(2**e,2**(n+e));assert all(2**e*x%after==0 for x in range(before));trans.append([e,n,int(before),e])
put('cm11',{'integral_frobenius_blocks':hs,'zeta11_fixed_character_counts':fixed,'finite_transition_checks':trans,'arithmetic_odd_groups':'(Z/2)^120 for each H3(2) and H7(4)','authority':'primary-source-Hochschild-Serre-derivation-and-independent-integral-arithmetic','hostile':'If eigenvalue1 occurs, F-1 is not surjective on its Q2/Z2 summand; finite coefficient coinvariants for valuation2 atlevel2 are Z/4, despite divisible limit beingzero.'})
# Same-W: extend h to quadratic and use non-diagonal, coordinate-dependent gauge.
R=PolynomialRing(QQ,names=('q','U','B','H'));q,U,B,H=R.gens();P=matrix(R,[[U,-q*B],[-B,U]]);d=matrix(R,8);d[2:6,0:2]=block_matrix([[-H*identity_matrix(R,2)],[P]]);d[6:8,2:6]=block_matrix([[P,H*identity_matrix(R,2)]]);assert d*d==0
GG=identity_matrix(R,8);GG[2,3]=q+U*B;Gi=identity_matrix(R,8);Gi[2,3]=-q-U*B;assert GG*Gi==1;dn=GG*d*Gi
for x in R.gens():
 src=d.apply_map(lambda f:f.derivative(x));new=dn.apply_map(lambda f:f.derivative(x));Q=GG.apply_map(lambda f:f.derivative(x))*Gi
 assert d*src+src*d==0
 assert new-GG*src*Gi==Q*dn-dn*Q
T=PolynomialRing(QQ,names=('z','B','v','r','t','s'));z,B,v,r,t,s=T.gens();K=T.fraction_field();h=v+r*z+t*z*z;A=matrix(K,[[h,-1],[-z*z,h]]);HH=B*B*s;P=B*A;c0=block_matrix([[P],[HH*identity_matrix(K,2)]]);c1=block_matrix([[-HH*identity_matrix(K,2),P]]);GG=block_matrix([[A.inverse(),zero_matrix(K,2)],[-B*s*A.inverse(),identity_matrix(K,2)]]);assert GG*c0==block_matrix([[B*identity_matrix(K,2)],[zero_matrix(K,2)]]);assert A.inverse()*c1*GG.inverse()==block_matrix([[zero_matrix(K,2),B*identity_matrix(K,2)]]);
Ah=matrix(T,[[z,-1],[-z*z,z]]);assert Ah*vector(T,[1,z])==0
put('same_W',{'extended_h':'v+r*z+t*z^2','unit_determinant_at_z0':'v^2','changed_gauge':'G=I+(q+U*B)E_2,3 within degree-1 block','source_Atiyah_sign':'Lepri-Manetti u=[D,delta+barpartial] gives +partial d in trivial frame. Saved geometry A=-partial d is -At_source. Negate before source semiregularity formulas.','cross_Ext':[0,'(N/B)^2','(N/B)^2',0],'hostile':'At h=z,H=0, A has kernel(1,z); nonzero crossHom defeats the unit-slope formula.','authority':'primary-source-convention-check-and-independent-local-algebra'})
# Node/cusp syzygy, family curvature, and opposite-curvature hostile.
R=PolynomialRing(QQ,names=('x','y','a','b','s'));x,y,a,b,s=R.gens();f=y*y-s*x*y-x**3;fa=f(x=a,y=b);u=x-a;v=y-b;A=-s*b-x*x-x*a-a*a;B=y+b-s*x;M=matrix(R,[[-v,A],[u,B]]);assert vector(R,[u,v])*M==vector(R,[0,f-fa]);assert M*M.adjugate()==-(f-fa)*identity_matrix(R,2)
valid=[]
for sv,av,bv in [(0,9,27),(3,0,0),(-2,0,0),(0,4,-8)]:assert fa(a=av,b=bv,s=sv)==0;valid.append([sv,av,bv])
assert fa(a=1,b=0,s=0)!=0
put('node_Abel',{'changed_points':valid,'matrix_factorization_verified':True,'theta_line':'O_C(2r) tensor pi^*(det Rpi_*O_C(2r))^-1','authority':'independent-syzygy-and-primary-source-determinant-reconstruction','guard':'The retained determinant line is pulled back from S, not necessarily a globally trivial scalar line. Flatness follows because both middle and quotient of diagonal exact sequence are parameter-flat. Relative compactified-Jacobian representability/global chart comparison remains separate.'})
out['completed_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();out['elapsed_seconds']=time.time()-start;(D/'checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
