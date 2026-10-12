"""Actual marked CM11 regular complement and curve-times-divisor realization."""
from pathlib import Path
import json
from sage.all import QQ,ZZ,matrix,lcm
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).with_name('experiments')
def read(p):return json.loads((ROOT/p).read_text())
def enc(A):return [[str(x) for x in r] for r in A.rows()]
def main():
 q=read('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json');old=read('campaign-code/theory388/geometry/CM11-order-pairing-v1.json');prior=read('campaign-code/theory391/root/experiments/completed-augmentation-v1.json')['geometric_square']
 L=matrix(QQ,q['divisor_lattice_basis']);A=matrix(ZZ,q['divisor_action']).transpose();G=L*matrix(QQ,old['rosati_gram'])*L.transpose();H=matrix.block_diagonal(G,G)
 Phi=matrix(ZZ,prior['marked_map']);R=matrix(ZZ,prior['Abel_trace_preserving_retraction']);T=matrix.block([[matrix(ZZ,25),A],[A,matrix(ZZ,25)]])
 K=R.right_kernel().basis_matrix().transpose();U=Phi.augment(K);Ui=U.inverse();assert abs(U.det())==1 and Ui[:10,:]==R
 TK=K.solve_right(T*K).change_ring(ZZ);assert TK**10==matrix.identity(ZZ,40)
 P=Phi*R;assert P*P==P and P*T==T*P and R*K==0
 f=matrix(QQ,1,50,prior['Abel_functional']*2);assert f*K==0
 blocks=U.transpose()*H*U;Greg=blocks[:10,:10];Gcross=blocks[:10,10:];GK=blocks[10:,10:]
 orth=Phi*Greg.inverse()*Phi.transpose()*H
 assert orth**2==orth and orth*T==T*orth and orth!=P
 # Explicit actual curves: each inherited norm or polarized norm is an
 # integral combination of actual pushforwards of the Abel curve.
 norms=matrix(ZZ,old['quadratic_norm_curve_pairings']);marked=norms*L.transpose()
 piv=marked.transpose().pivots();W=marked.matrix_from_rows(piv);assert W.nrows()==25 and W.rank()==25
 W2=matrix.block_diagonal(W,W);C=R*W2.inverse();assert C*W2==R
 denom=lcm(x.denominator() for x in C.list());integralW=matrix(ZZ,old['curve_pairing_lattice_basis'])*L.transpose()
 allnorm=matrix.block_diagonal(integralW,integralW)
 minimal_d=lcm(x.denominator() for x in (R*allnorm.inverse()).list())
 # A rational correspondence sum_i curve_i x divisor_i gives Phi R exactly.
 # Curve_i are the rows of C; divisor_i are columns of Phi. Composition
 # coefficients are R Phi=I, so the actual Chow correspondence is idempotent.
 assert (C*W2)*Phi==matrix.identity(QQ,10)
 norm=sum((T**k for k in range(10)),matrix(ZZ,50));normK=sum((TK**k for k in range(10)),matrix(ZZ,40))
 Kfix=(TK-matrix.identity(ZZ,40)).right_kernel().basis_matrix().transpose()
 h1ker=normK.right_kernel().basis_matrix().transpose();h1map=h1ker.solve_right(TK-matrix.identity(ZZ,40)).change_ring(ZZ)
 h1smith=[abs(int(x)) for x in h1map.smith_form()[0].diagonal() if x]
 out=dict(schema='Theory392CM11Complement-v1',automatic_promotions=0,receiver='Full marked geometric NS25 over F3, two disjoint copies, C10 child-swap/arithmetic action',complement_basis=enc(K),unimodular_split_basis=enc(U),split_determinant=str(U.det()),complement_action=enc(TK),complement_rank=40,complement_invariant_rank=Kfix.ncols(),regular_gram=enc(Greg),cross_gram=enc(Gcross),complement_gram=enc(GK),cross_pairing_rank=int(Gcross.rank()),complement_gram_det=str(GK.det()),regular_gram_det=str(Greg.det()),full_gram_det=str(H.det()),orthogonal_projector_denominator=str(orth.denominator()),orthogonal_projector_preserves_Abel_trace=bool(f*orth==f),retained_retraction_is_orthogonal=bool(P==orth),complement_H1_nonzero_smith=h1smith,actual_curve_indices=list(map(int,piv)),actual_curve_norm_labels=[old['quadratic_norm_labels'][i] for i in piv],curve_pairing_basis=enc(W),rational_curve_coefficients=enc(C),displayed_curve_denominator=str(denom),least_denominator_in_full_retained_curve_span=str(minimal_d),divisor_columns=enc(Phi),curve_divisor_pairing_identity=enc(R*Phi),rational_Chow_projector=True,orbit_curve_seed_coefficients=list(map(str,C.row(0))),orbit_divisor_seed='((1-zeta)^*Theta - 2Theta) on first copy',cycle_action='sigma=childswap times Gal(F243/F3); sigma^10=1, sigma^5=swap, sigma^6=Gal',orbit_representative_Chow_projector='sum_k sigma^k(C0) x sigma^k(D0); Ck.Dj=delta_kj; all representatives F243-defined',rational_Galois_descent=True,geometric_realization='On X=A disjoint-union A, sum_i C_i x D_i is codimension5; each rational C_i is an explicit signed sum of actual norm pushforward Abel curves and each D_i an actual marked divisor.',completion='Kernel(f)=Phi(I) direct-sum K; finite integral split extends to c0(Zp). Connecting component in K is zero using Phi(e0), while I component keeps order2/5 and vanishes at3.',guards=['Rosati polarization pairing is declared, not the top intersection form.','Cycle-level equivariance uses the explicit orbit representatives, not arbitrary representatives of the same NS functionals; descent is rational.','Rational Chow idempotence follows from exact intersection degrees; no integral realization outside the retained norm-curve family is excluded.','The correspondence acts through divisor classes and has zero H1 realization; no original CM15 H1 producer.'])
 (OUT/'cm11-complement-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
 print(json.dumps({k:out[k] for k in ['complement_rank','complement_invariant_rank','cross_pairing_rank','orthogonal_projector_denominator','orthogonal_projector_preserves_Abel_trace','displayed_curve_denominator','least_denominator_in_full_retained_curve_span','complement_H1_nonzero_smith']}),flush=True)
if __name__=='__main__':main()
