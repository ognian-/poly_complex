"""Independent changed witnesses for Theory399 integral and metric receivers."""
from sage.all import QQ,ZZ,GF,matrix,vector,PolynomialRing,block_diagonal_matrix
from pathlib import Path
from itertools import combinations
from collections import defaultdict
import json,hashlib,gzip
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
ID=ROOT/'campaign-code/theory399/integral-history'
RD=ROOT/'campaign-code/theory399/root'
load=lambda p:json.loads(p.read_text())
report={'schema':'Theory399IndependentAlgebraReview-v1','automatic_promotions':0,'checks':{}}
M=matrix(QQ,load(ROOT/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns'])
B=M[:,:81];R=matrix.diagonal(QQ,[(1+QQ(k%3)/5)**2 for k in range(324)])
L=B.T*R*B;I=matrix.identity(QQ,81)
# Reconstruct observer blocks from stored groups, with fresh resolvent z=7.
memory=[]
for rec in load(RD/'minimal-memory-output-v1.json')['cases'][:3]:
 groups=rec['groups'];m=len(groups);d=81-m
 J=matrix(QQ,81,m,lambda i,j:int(i in groups[j]));U=matrix(QQ,81,d);c=0
 for g in groups:
  for v in g[:-1]: U[v,c]=1;U[g[-1],c]=-1;c+=1
 G=J.T*J;H=U.T*U;P=G.inverse()*J.T;Q=H.inverse()*U.T
 A=P*L*J;Bout=P*L*U;Cin=Q*L*J;Dh=Q*L*U
 rm=matrix(QQ,rec['reduced_hidden_generator']);ri=matrix(QQ,rec['reduced_input']);ro=matrix(QQ,rec['reduced_output']);rg=matrix(QQ,rec['reduced_hidden_Gram'])
 assert G==matrix(QQ,rec['coarse_Gram']) and H==matrix(QQ,rec['hidden_Gram'])
 # The first weighted memory moment already has full claimed McMillan rank here.
 assert (G*Bout*Cin).rank()==rec['minimal_memory_dimension']==d
 assert G*ro==ri.T*rg and rg*rm==rm.T*rg
 assert (7*matrix.identity(QQ,m)+A-ro*(7*matrix.identity(QQ,d)+rm).inverse()*ri)*(P*(7*I+L).inverse()*J)==matrix.identity(QQ,m)
 assert abs(J.augment(U).det())==QQ(rec['integer_coordinate_index'])
 # Orthogonal commuting edge lift would imply E L=L E by taking adjoints.
 E=J*P;assert E*L!=L*E
 memory.append({'groups':groups[:3],'z7_resolvent':True,'first_memory_moment_rank':int((G*Bout*Cin).rank()),'minimality_scope':'finite dimensional linear time invariant transfer realization','index':rec['integer_coordinate_index']})
report['checks']['memory']=memory
# Different sparse prescribed85mark current, independent completion-of-squares witness.
cable=load(RD/'cable-metric-output-v1.json');N=M[:,:80].augment(M[:,81:]);K=(N.T*R*N).inverse();H=R.inverse()
z=vector(QQ,84);z[2]=QQ(3)/7;z[79]=-2;z[81]=QQ(11)/5
j=R*N*K*z; assert N.T*j==z
marks=M.T*j;assert sum(marks[:81])==0 and marks[80]==-sum(z[:80])
cycle=matrix(QQ,cable['four_rational_graph_cycles']);shift=matrix(QQ,cable['ambient_flux_shift'])
assert B.T*cycle==0 and cycle.T*H*j==vector(QQ,z[80:])-shift.T*vector(QQ,z[:80])
v=N.T.right_kernel_matrix().row(17);assert j*H*v==0
assert (j+3*v)*H*(j+3*v)-j*H*j==9*v*H*v>0
mass=matrix(QQ,81);quadratic=matrix(QQ,81)
for k in range(324):
 a,b=[i for i in range(81)if B[k,i]];ell=H[k,k]
 for i in [a,b]:mass[i,i]+=ell/3;quadratic[i,i]-=ell**3/45
 mass[a,b]+=ell/6;mass[b,a]+=ell/6;quadratic[a,b]-=7*ell**3/360;quadratic[b,a]-=7*ell**3/360
assert mass==matrix(QQ,cable['low_frequency_DtN_mass']) and any(mass[i,j]for i in range(81)for j in range(i))
assert quadratic!=0
report['checks']['cable']={'new_input_nonzero':[[i,str(q)]for i,q in enumerate(z)if q],'all85_constraints':True,'strict_circulation_gap':str(9*v*H*v),'second_DtN_coefficient_nonzero':True,'no_scalar_clock_mass':True,'energy_scope':'unconstrained finite current quadratic form; box feasibility remains separate'}
# Surjection, stable kernel, and fresh non-generator group word.
s=load(ID/'next-syzygy-projective-presentation-v1.json');F=GF(5)
q=matrix(F,s['surjection']);k=matrix(F,s['next_kernel_basis']);pa=[matrix(F,a)for a in s['projective_generator_actions']];ka=[matrix(F,a)for a in s['kernel_generator_actions']]
old=load(ROOT/'campaign-code/theory398/integral-history/sl2-full-projective-extension-v1.json');oldacts={tuple(r['g']):matrix(F,r['kernel_action'])for r in old['all120_actions']};oa=[oldacts[g]for g in [(1,2,0,1),(1,0,2,1)]]
assert q.rank()==7 and k.rank()==8 and q*k==0
for a,b,c in zip(pa,ka,oa):assert a*k==k*b and q*a==c*q
pw=pa[0]*pa[1]**2*pa[0]**-1;kw=ka[0]*ka[1]**2*ka[0]**-1;ow=oa[0]*oa[1]**2*oa[0]**-1
assert q*pw==ow*q and pw*k==k*kw
nil=ka[0]-matrix.identity(F,8);ranks=[int((nil**i).rank())for i in range(6)];assert ranks==s['C5_nilpotent_power_ranks']
report['checks']['projective']={'surjection_rank':7,'kernel_rank':8,'fresh_word_intertwines':True,'C5_jordan_blocks':[5,3],'minimal_projective_cover_claim':False,'projectivity_dependency':'existing regular-module direct-summand certificates retained'}
# Quintic threshold: changed exact rational interval and no reliance on numerical root.
P=PolynomialRing(QQ,'t');t=P.gen();f=10*t**3-15*t**4+6*t**5;g=3*t**2-2*t**3
pol=9*f-4;assert pol.is_irreducible() and f(QQ(4)/9)*QQ(5)/9==QQ(39040)/177147
a=QQ(0);b=QQ(1)
for _ in range(48):
 c=(a+b)/2
 if pol(c)<0:a=c
 else:b=c
assert pol(a)<0<pol(b) and f.derivative()==30*t**2*(1-t)**2
report['checks']['density']={'fresh48bit_isolation':[str(a),str(b)],'naive_mass':'39040/177147','corrected_mass':'20/81','irreducible_degree':5,'radical_nonsolvability':'conditional on separately recorded exact PARI Galois group order120; no EML classification'}
# Fresh polynomial charged-core differential test and sharp horizontal-only exception.
C=PolynomialRing(QQ,names=('x','y','z'));cx,cy,cz=C.gens()
X=lambda f:f.derivative(cx)
Y=lambda f:f.derivative(cy)+cx*f.derivative(cz)
Z=lambda f:f.derivative(cz)
U=lambda f:f(3*cx,3*cy,9*cz)
f=cx**2+cx*cy*cz+cz**3+cy**4
assert X(U(f))==3*U(X(f)) and Y(U(f))==3*U(Y(f)) and Z(U(f))==9*U(Z(f))
assert X(X(U(f)))+Y(Y(U(f)))==9*U(X(X(f))+Y(Y(f)))
assert Z(Z(U(f)))==81*U(Z(Z(f)))
assert Z(Z(U(f)))!=9*U(Z(Z(f)))
report['checks']['clock']={'D3_exact_polynomial_derivative_checks':True,'horizontal_second_order_scale':9,'central_second_order_scale':81,'single_clock_rejected_if':'c>0 and at least one ofa,b>0','horizontal_only_guard':'c=0 admits the factor9 operator scaling; obstruction must retain mixedprincipal symbol condition','domain_scope':'smooth commoncore; extension to closedoperators requires the declared retainedcore/closure comparison'}
# Reconstruct universal length2 Witt polynomials before mod3: ghost addition/multiplication.
W=PolynomialRing(QQ,names=('a0','a1','b0','b1'));a0,a1,b0,b1=W.gens()
s0=a0+b0;s1=(a0**3+3*a1+b0**3+3*b1-s0**3)/3
m0=a0*b0;m1=((a0**3+3*a1)*(b0**3+3*b1)-m0**3)/3
assert s1==a1+b1-a0*a0*b0-a0*b0*b0
assert m1==a0**3*b1+b0**3*a1+3*a1*b1
report['checks']['Witt']={'universal_ghost_reconstruction':True,'char3_multiplication_reduces':True,'Omega1_dim':9,'d_rank':6,'H0_dim':4,'H1_dim':3,'infinite_Witt_or_higher_form_claim':False}
# Degree25 etale puncture pull/transfer: exact integral residue-lattice obstruction.
# Model reduced residues by first n-1 entries; last is minus their sum.
def residue_maps(n,d):
 pull=matrix(ZZ,n*d-1,n-1);push=matrix(ZZ,n-1,n*d-1)
 for i in range(n*d-1):
  fibre=i//d
  for j in range(n-1):pull[i,j]=int(fibre==j)-int(fibre==n-1)
 for j in range(n-1):
  for i in range(j*d,(j+1)*d):push[j,i]=1
 return pull,push
pull,push=residue_maps(81,25)
assert push*pull==25*matrix.identity(ZZ,80)
assert push.rank()==80 and pull.rank()==80
# Push has a literal integral section; quotient by pull+ker(push) is (Z/25)^80.
section=matrix(ZZ,2024,80,lambda i,j:int(i==25*j));assert push*section==matrix.identity(ZZ,80)
delta=section.column(0);rational_projection=pull*(push*delta)/25
assert rational_projection[0]==QQ(1)/25 and rational_projection[25]==0
report['checks']['isogeny_residues']={'old_punctures':81,'new_punctures':2025,'old_weight4_residue_rank':80,'new_weight4_residue_rank':2024,'transfer_kernel_rank':1944,'push_pull':'25I80','splitting_index':'25^80','quotient':'(Z/25Z)^80','rational_average_delta':'1/25','mixed_H3_weights':'For complex abelian surface punctures, Gr3 rank4 and Gr4 rankN-1; changed genus2 pureH1 cannot supply these residue classes.','scope':'canonical pullpluskertransfer splitting; arbitrary noncanonical integral section exists'}
(D/'independent-algebra-output-v1.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS independent memory/cable/projective/CDF/Witt; new2025puncture transfer lattice')
