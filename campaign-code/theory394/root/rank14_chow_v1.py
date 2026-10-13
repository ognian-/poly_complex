"""Actual rational curve-times-divisor realization of the marked rank14 map."""
from pathlib import Path
import json,hashlib
from sage.all import QQ,matrix
D=Path(__file__).parent;R=D.parents[2]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def main():
 ps='campaign-code/theory393/root/experiments/cm11-fixed-splitting-v1.json';cs='campaign-code/theory392/root/experiments/cm11-complement-v1.json';p=read(ps);c=read(cs)
 M=matrix(QQ,p['regular_plus_fixed_projector']);W=matrix(QQ,c['curve_pairing_basis']);W2=matrix.block_diagonal(W,W);C=M*W2.inverse()
 assert C*W2==M and C*W2*C==C and M*M==M and M.rank()==14
 # A product C_j x D_i acts on the NS column x by D_i*(C_j.x).
 # Thus sum_ij C_ij C_j x D_i has exact Chow composition coefficients C W C.
 den=C.denominator();denM=M.denominator();J=den*M;assert J*J==den*J
 original=read('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json');A=matrix(QQ,original['divisor_action']).transpose();T=matrix.block([[matrix(QQ,25),A],[A,matrix(QQ,25)]]);assert T**10==matrix.identity(QQ,50) and M*T==T*M
 coords=[]
 for k in range(10):
  # Symmetric divisor classes have canonical rational Chow representatives.
  # The transformed cycle coefficients give the same marked endomorphism.
  Dk=T**k;Fk=C*W2*T**(-k);assert Dk*Fk==M
  for l in range(10):assert M*T**l*M==T**l*M
  coords.append(dict(orbit=k,divisor_action=enc(Dk),curve_functionals=enc(Fk)))
 out=dict(schema='Theory394Rank14Chow-v1',automatic_promotions=0,receiver='X=J11 disjoint-union J11 over algebraic closure F3, actual F243-defined norm pushforward curves and symmetric divisor representatives',inputs=[pin(ps),pin(cs)],rank=14,actual_curve_indices=c['actual_curve_indices'],actual_curve_norm_labels=c['actual_curve_norm_labels'],curve_pairing_basis=enc(W2),correspondence_coefficients=enc(C),projector=enc(M),displayed_cycle_denominator=str(den),necessary_NS_denominator=str(denM),exact_Chow_idempotence_identity='C W2 C = C',rational_descent_orbit=coords,descent='Replace each divisor by (D+[-1]^*D)/2, preserving all curve degrees. The resulting CH1_Q span identifies with NS_Q and is stable under the actual order10 swap/Galois action. Every conjugate correspondence has image in the same rank14 divisor subspace and is identity there. Their pairwise compositions e_a e_b=e_b make the average an idempotent. Average over Gal or all10 for rational descent and swap invariance.',integral_obstruction='Any integral correspondence induces an integral matrix on the actual NS50 lattice. This exact M has denominator10, so no integral correspondence can induce this specified map. Multiplication by the displayed denominator gives J²=den*J, not an idempotent.',H1_realization=0,guards=['Actual rational Chow idempotent for this explicitly special-characteristic receiver, not only a numerical projector.','Displayed norm-curve coefficient denominator is not claimed minimal among all rational representatives.','Rational symmetric divisor representatives and rational Galois averaging are essential; no integral descent inferred.','Divisor-factorizing correspondence kills H1 and cannot supply the original CM15 weight-one/cup target.','C13 uses a different actual variety and rank18 lattice;67-torsion is invisible after rational coefficients.'])
 (D/'experiments/rank14-chow-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('rank',M.rank(),'NSden',denM,'cycle-den',den,flush=True)
if __name__=='__main__':main()
