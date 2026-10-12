"""Actual CM11 fixed-lattice obstruction, with retained regular summand fixed."""
from pathlib import Path
import json,hashlib
from sage.all import QQ,ZZ,matrix
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def enc(A):return [[str(x)for x in r]for r in A.rows()]
def main():
 path='campaign-code/theory392/root/experiments/cm11-complement-v1.json';j=read(path)
 K=matrix(ZZ,j['complement_basis']);TK=matrix(ZZ,j['complement_action']);U=matrix(ZZ,j['unimodular_split_basis']);Ui=U.inverse().change_ring(ZZ)
 Phi=U[:,:10];Ret=Ui[:10,:];Kleft=Ui[10:,:];A=TK-matrix.identity(ZZ,40)
 fixed=A.right_kernel().basis_matrix().transpose();S,L,V=A.smith_form();assert L*A*V==S
 rank=A.rank();F=L[rank:,:];pair=F*fixed
 assert rank==36 and F*A==0 and F.rank()==fixed.ncols()==4
 norm=sum((TK**k for k in range(10)),matrix(ZZ,40));Q=norm/10
 assert Q**2==Q and Q*fixed==fixed and Q*TK==Q and Q==fixed*pair.inverse()*F
 # Exact free-coinvariant restriction: any equivariant retraction K -> K^G
 # must satisfy M*(F*fixed)=I. Thus the unique rational one has these denominators.
 smith=[abs(int(x))for x in pair.smith_form()[0].diagonal()]
 coker_smith=[abs(int(x))for x in S.diagonal()if x]
 regular_action=Ui*matrix.block([[matrix(ZZ,25),matrix(ZZ,read('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json')['divisor_action']).transpose()],[matrix(ZZ,read('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json')['divisor_action']).transpose(),matrix(ZZ,25)]])*U
 T=U*regular_action*Ui; P=Phi*Ret;Pplus=P+K*Q*Kleft
 allfixed=(T-matrix.identity(ZZ,50)).right_kernel().basis_matrix().transpose()
 assert Pplus**2==Pplus and Pplus*T==T*Pplus and Pplus*Phi==Phi and Ret*Pplus==Ret
 assert Pplus*allfixed==allfixed and Pplus.rank()==14 and allfixed.ncols()==5
 Norm=sum((T**k for k in range(10)),matrix(ZZ,50));E=Norm/10
 assert E**2==E and E*allfixed==allfixed
 # Clear denominator does not make an idempotent: record the exact obstruction.
 den=ZZ(Pplus.denominator());J=(den*Pplus).change_ring(ZZ)
 assert J*J==den*J and (den==1 or J*J!=J)
 out=dict(schema='Theory393CM11FixedSplitting-v1',automatic_promotions=0,input=pin(path),complement_action=enc(TK),fixed_basis=enc(fixed),free_coinvariant_map=enc(F),coinvariant_smith=coker_smith,fixed_to_coinvariant_matrix=enc(pair),fixed_to_coinvariant_smith=smith,fixed_to_coinvariant_index=str(abs(pair.det())),unique_rational_fixed_retraction=enc(pair.inverse()*F),fixed_projection=enc(Q),fixed_projection_denominator=str(Q.denominator()),integral_equivariant_fixed_retraction_exists=abs(pair.det())==1,regular_rank=10,complement_rank=40,full_fixed_rank=5,regular_plus_fixed_rank=14,regular_plus_fixed_projector=enc(Pplus),regular_plus_fixed_denominator=str(den),regular_plus_fixed_preserves_retained_retraction=True,regular_plus_fixed_preserves_full_fixed_lattice=True,whole_fixed_average_denominator=str(E.denominator()),cleared_projector_relation='J^2 = denominator * J',guards=['Actual marked NS50 and its retained integral regular C10 splitting, not an abstract replacement.','Nonexistence concerns an equivariant retraction onto the specified fixed sublattice; no universal prohibition on other integral images or actual geometric correspondences.','The rank14 formula preserves the chosen regular retraction and uses canonical rational averaging on its complement; minimality among all different-image projectors is not claimed.','No new Chow realization is supplied by a module projector; actual divisor/curve comparison and original CM15 H1/cup remain separate.'])
 (D/'experiments/cm11-fixed-splitting-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps({k:out[k]for k in ['fixed_to_coinvariant_smith','fixed_to_coinvariant_index','fixed_projection_denominator','integral_equivariant_fixed_retraction_exists','regular_plus_fixed_denominator','whole_fixed_average_denominator']}),flush=True)
if __name__=='__main__':main()
