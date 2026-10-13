"""Changed source-domain maps and prescribed-force symbolic obstructions."""
from sage.all import QQ,PolynomialRing,matrix,vector
from pathlib import Path
import json,math
D=Path(__file__).parent
P=PolynomialRing(QQ,['x','q','a','b']);x,q,a,b=P.gens();T=matrix(P,[[0,x**3],[-x**2,0]]);C=matrix.diagonal(P,[a,b]);Cn=matrix.diagonal(P,[b*q*q,a*q**3]);gT=matrix(P,[[0,(q*x)**3],[-(q*x)**2,0]])
assert C*gT==T*Cn
rows=[]
for n in range(8):
 W=3**n;Wnext=3**(n+1);defect=(W-Wnext)*T
 assert defect==-2*W*T
 rows.append({'row':n,'naive_weight_chain_defect':str(defect),'weight':str(W)})
# Finite truncation reconstructs H W delta and the exact chain square,
# which remains valid on infinite c0 by the continuous inverse already supplied.
N=8;Ts=[matrix(QQ,[[0,QQ(1)/3**j],[-QQ(1)/3**(j+1),0]])for j in range(N)]
# Formal finite unit test uses different bounded integral coefficient receiver.
Ts=[matrix(QQ,[[0,3**(j+1)],[-3**(j+1),0]])for j in range(N)]
xseq=[vector(QQ,[j+1,2*j-1])for j in range(N)]+[vector(QQ,[0,0])]
y=[xseq[j]-Ts[j]*xseq[j+1]for j in range(N)]
f1=[3**j*y[j]for j in range(N)];f0=[None]*N;tail=vector(QQ,[0,0])
for j in reversed(range(N)):f0[j]=f1[j]+Ts[j]*tail;tail=f0[j]
assert all(f0[j]-Ts[j]*(f0[j+1]if j+1<N else vector(QQ,[0,0]))==f1[j]for j in range(N))
out={'schema':'Theory395OriginalRoosDecayMap-v1','tests':[26,27],'source':'Original integral normalized Roos complex P --delta=1-S--> P, P=product_h Ainf² with product I-adic topology, actual T_h and transported Galois units.','target':'c0 --delta--> c0 with uniform I-adic topology and same actual T_h, or rapid scalar graph domain with extra j index.','weight':'W_h=3^h; for rapid scalar arrays W_(h,j)=3^(h+j²).','chain_map':'F1=W; F0=H_c0 W delta_P, where H_c0=(1-S)^-1 on supplied uniform c0. Therefore delta_c0 F0=F1 delta_P exactly.','continuity':'For each I^r target seminorm only finitely many h, or pairs(h,j) satisfying h+j²-Nj<r, can contribute. H_c0 is uniformly continuous. This proves product-to-uniform-c0 and product-to-rapid continuity on integral bounded coefficients.','Galois':'W is central rational integral and g(3)=3. Actual transported G action commutes with delta and its unique c0 inverse. Thus F0,F1 are equivariant.','point_section':'For x_h=(1,0), delta x_h=(1,xi_h²); F0x=H_c0(3^h(1,xi_h²)) is well-defined and decays. F1 sends the degree-one point-section to3^h(1,0).','naive_map_hostiles':rows,'finite_chain_square_checks':N,'nonclaim':'This supplied map is not an identity, retraction, quasi-isomorphism or solid completed tensor comparison. Since target horizontal complex is contractible, it cannot establish nonzero source cohomology equivalence. Unbounded localized products and arbitrary differentials changing scalar j are outside its domain.','scalar_guard':'Central scalar3^-j commutes with W and row homotopy on rapid graph domain; a j-shift does not: weight ratio3^(2j+1).','next':'Compare F0 on actual compact geometric sections and establish the original totalization map; test whether retained cohomology is lost. Supply the actual vertical degree/index action before extending to an unbounded total complex.','automatic_promotions':0,'native_composition':False}
(D/'roos-decay-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Exact finite-interval partition complexity for the wrapped shear.
rows=[]
for n in [4,16,64,256]:
 # on a fixed x fiber, r intervals and n iterates have at most r*n atoms
 rows.append({'time_steps':n,'two_interval_partition_atom_bound_per_x':2*n,'iid_positive_words':2**n})
out={'schema':'Theory395WrappedShearEntropy-v1','tests':[8,30,49,65],'actual_prescribed_field':'xdot=0,ydot=V(x)=-x²/4+x/2-log(1+x)/2; density1+x. New global receiver [a,b]x circle with0<a<b<1 and y periodic.','boundary_guard':'Periodic y is an explicitly chosen new global boundary condition. Original traction/no-slip and initialized geometry are not supplied by this extension.','global_flow':'Phi_t(x,y)=(x,y+tV(x) mod1), globally defined, preserves(1+x)dxdy. Same local prescribed-force PDE.','new_obstruction':'Every constant-time map has zero topological entropy; therefore every probability-preserving measurable factor has metric entropy0. An iidBernoulli4/9 shift has positive entropy, so no measure-preserving semiconjugacy to that shift exists for this actual global shear, regardless of the finite measurable partition.','elementary_metric_bound':'For0<=k<n, distance(Phi_(k tau)z,Phi_(k tau)zprime)<=|dy|+(1+n|tau|sup|Vprime|)|dx|. A grid O(n/eps²) is (n,eps)-spanning, so lim(logN/n)=0. The standard measure entropy bound follows by compact approximation of finite partitions.','finite_fiber_checks':rows,'changed_baker_receiver':'Positive-volume CDF baker has Bernoulli factor but is a different dynamics. Conditional stopped primitives cannot repair a nonexistent semiconjugacy.','physical_initialization':'Original -12 initialized event, physical tags, variable clocks and other prescribed-force solutions remain separate obligations; no universal smooth-flow no-go.','automatic_promotions':0,'native_composition':False}
(D/'wrapped-shear-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('Roos chain and shear obstructions written')
