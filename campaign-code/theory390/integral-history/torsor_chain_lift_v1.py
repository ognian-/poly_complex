from pathlib import Path
import json,sys
from sage.all import matrix,ZZ,GF
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
labels=C.top_labels();cycles=C.top_basis();dual=C.top_dual()
P=matrix(ZZ,84,324,{(i,j):v for i,l in enumerate(labels)for j,v in cycles[l].items()})
S=matrix(ZZ,324,84,{(i,j):v for j,l in enumerate(labels)for i,v in dual[l].items()});assert P*S==1
d=matrix(ZZ,324,486,{(j,i):v for j in range(324)for i,v in C.boundary(3,{j:1}).items()});assert P*d==0
old=json.load(open('campaign-code/theory361/period-frontier/retained-complement-maps.json'));A=matrix(ZZ,old['adapted_unimodular_cohomology_frame']);Ai=A.inverse()
cut=[0,10,40,60,84];block=lambda i:next(b for b in range(4)if i<cut[b+1]);allowed=[(i,j)for i in range(84)for j in range(84)if block(i)>block(j)]
N=matrix(ZZ,84,84,{(i,j):(-1)**i*(1+(3*i+j)%5)for i,j in allowed});M=matrix(ZZ,84,84,{(i,j):(-1)**j*(1+(i+j)%4)for i,j in allowed})
assert N**4==M**4==0
T=1+N;Ti=1-N+N*N-N**3;U=1+M;Ui=1-M+M*M-M**3;native=Ai*T*A;inverse=Ai*Ti*A
lift=matrix.identity(ZZ,324)+S*(native-1)*P;linv=matrix.identity(ZZ,324)+S*(inverse-1)*P
assert lift*linv==1 and lift*d==d and P*lift==native*P
E=[matrix.diagonal(ZZ,[int(cut[b]<=i<cut[b+1])for i in range(84)])for b in range(4)]
ps=[Ai*Ti*e*T*A for e in E];qs=[Ai*Ui*e*U*A for e in E];parallel=Ai*Ui*T*A
lp=[S*p*P+(matrix.identity(ZZ,324)-S*P if i==0 else matrix.zero(ZZ,324))for i,p in enumerate(ps)]
lq=[S*q*P+(matrix.identity(ZZ,324)-S*P if i==0 else matrix.zero(ZZ,324))for i,q in enumerate(qs)]
lc=matrix.identity(ZZ,324)+S*(parallel-1)*P
assert sum(lp)==1 and all(x*x==x for x in lp)and all(lc*x==y*lc for x,y in zip(lp,lq))
# First Bockstein of the actual sign-axis0 Z/4 lift, evaluated in the same84 basis.
sd=matrix.zero(ZZ,324,486)
for j in range(324):
 v,I=C.decode_cell(3,j)
 for r,axis in enumerate(I):
  J=I[:r]+I[r+1:];w=list(v);w[axis]=(w[axis]+1)%3
  sd[j,C.cell_address(tuple(w),J)]+=(-1)**r*(-1 if axis==0 and v[axis]==2 else 1)
  sd[j,C.cell_address(v,J)]-=(-1)**r
H2=matrix(ZZ,486,6,{(a,j):v for j,I in enumerate(C.AXIS_SETS[2])for a,v in C.cubical.seam_cochain(I).items()})
assert d*H2==0 and all(v%2==0 for v in (sd*H2).list())
bock=(P*sd*H2/2).change_ring(GF(2));tmod=native.change_ring(GF(2));rank=bock.rank();aug=bock.augment(tmod*bock).rank()
assert rank==3; defect=lift*sd-sd; assert defect!=0; defect_mod32=sum(int(v)%32!=0 for v in defect.list())
enc=lambda m:dict(shape=list(m.dimensions()),entries=[[int(i),int(j),int(v)]for(i,j),v in sorted(m.dict().items())])
out=dict(schema='Theory390OrdinaryNativeTorsorChainLift-v1',tests=[46],automatic_promotions=0,actual_receiver='Ordinary integral cochains of the original1215-cell X3; top84 marked basis from theory348_integral.top_labels. Signed Z32 ghost kept as a separate receiver.',dense_parameter_count=len(allowed),projection=enc(P),section=enc(S),dense_N=enc(N),dense_M=enc(M),native_top_action=enc(native),chain_lift_formula='L3=I324+S(Tnative-I84)P; L0,L1,L2 identity. P*S=I and P*d2=0 prove all chain and inverse equations.',projector_lift='Q0=(I-SP)+SP0P, Qi=SPiP for i>0; in lower degrees Q0=I, others0. Four genuine chain projectors sumI, remain pairwise orthogonal and commute with differential.',parallel_lift='LC3=I+S(C-I)P, lower LC=I; LC Qb(T)=Qb(U)LC. Parameter law retains NM, not addition.',all_four_projectors_checked=True,all_1215_cells_retained=True,first_signed_lift_obstruction=dict(coefficient='Z/4, hence necessary for any Z/32 lift',Bockstein=enc(bock),rank=rank,image_with_transformed_image_rank=aug,ordinary_lower_identity_lift_defect_nonzero_mod32=defect_mod32,obstruction='The full ordinary lift with identity in lower degrees does not commute with the signed differential modulo32. The necessary Bockstein image test passes for this dense T (rank3 stays3), so it does not rule out some other signed lift. Constructing or obstructing a lower-degree correction remains pending.',unital_F2_to_Z32_map=False),remaining='Ordinary marked chain lift is supplied algebraically using actual cells. The particular signed ghost is not supplied by this ordinary lift; geometric/MHS realization and a coefficient-correct opposite-left Cartier functor remain separate original obligations.')
(D/'ordinary-torsor-chain-lift-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('ordinary fullchain lift, signed beta ranks',rank,aug)
