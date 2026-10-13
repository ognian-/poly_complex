"""Full mixed jump Hessian of diagonal spatial phases at actual real amplitudes."""
from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(240)
sig=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);xs=[QQ(209024142080186)/10**16,QQ(243762201222295)/10**16,QQ(304703436195960)/10**16];pairs=[(0,1),(0,2),(1,2)];V=matrix(QQ,3)
for (i,j),x in zip(pairs,xs):V[i,j]=V[j,i]=x
A=sig+V;AA0=A.change_ring(AA);es=AA0.eigenvalues();Id=matrix.identity(AA,3);L=matrix(R,3)
for lam in es:
 pp=Id
 for eta in es:
  if eta!=lam:pp=pp*(AA0-eta*Id)/(lam-eta)
 L+=R(lam).log()*pp.change_ring(R)
Ts=[matrix.diagonal(QQ,[1,0,0]),matrix.diagonal(QQ,[0,1,0])]
com=lambda X,Y:X*Y-Y*X
C=matrix(R,2,2,lambda i,j:-(com(Ts[i],A)*com(Ts[j],L)).trace())
assert C[0,1].overlaps(C[1,0]);trace=C.trace();disc=((C[0,0]-C[1,1])**2+4*C[0,1]*C[1,0]).sqrt();mineig=(trace-disc)/2
# All amplitude points withinradius1e-7, spatial perturbationepsilon etaH with|eta|<=3.
r=QQ(1)/10**7;eps=QQ(1)/10**12;delta=3*r+3*eps;m=QQ(1)/25;v=QQ(3)/50;ell=QQ(2)
# At x,y: |entry Cxy-C0|<=3[(2delta)(2ell)+(2v)(2delta/m)+(2delta)(2delta/m)].
entry=3*(4*delta*ell+4*v*delta/m+4*delta**2/m);matrix_defect=2*entry
margin=mineig-R(matrix_defect);assert margin.lower()>0
phase=QQ(1)/10**6;remainder_coeff=QQ(512);assert R(remainder_coeff*phase**2).upper()<margin.lower()
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
out={'schema':'Theory400ActualSpatialPhaseHessian-v1','tests':[9,45],'base_amplitudes':list(map(str,xs)),'amplitude_cube_radius':str(r),'original_profile_epsilon':str(eps),'C0':[[enc(x)for x in row]for row in C.rows()],'minimum_eigenvalue':enc(mineig),'entry_perturbation_bound':str(entry),'uniform_matrix_margin':enc(margin),'phase_size':str(phase),'quartic_remainder_per_phase4_energy_bound':str(remainder_coeff),
 'actual_jump_formula':'Forrho_x realpositive and diagonalT, Cxy=-1/2 Tr([T,rho_x][T,logrho_y]+[T,rho_y][T,logrho_x]). Spatialphase curvature isintegral(fx-fy)^2 Cxy J(dx,dy), pluslocaldiffusion limit ifpresent. ForT=sum_i theta_i Ti, the displayed2x2 matrix isbilinear in theta; itsconstant-modekernel is the removed scalarphase.',
 'full_mixed_guard':'The real-profile family includes actual eta=g+Bg/lambda, unchangedlambda=Psi(2973/200), |eta|<=3. Real-amplitude versus imaginary-phase mixed second derivatives vanish bycomplex-conjugation symmetry at everyreal profile. Cross-spatialphase entries are explicitly theoffdiagonalC entries; omitted crossjump terms are bounded uniformlybythe displayed entryestimate.',
 'conclusion':'On the original unchanged symmetric jump/Dirichlet generator, all nonconstant diagonal spatialphase directions are strictlypositive inthisamplitude cube. Boundedphase finitechangesretainpositivity at1e-6 usingquartic remainder. At the actual amplitudecriticalpoint this is a positive phase sector, coexisting with adopted fixed-real negative saddle direction; it doesnot turnthepoint intoaminimum.',
 'authority':'Receiver-local written derivative argument plus outward spectral coefficients anduniform remainder; actual criticalpoint containment is inherited current399v4 operand. Not a globalphase/allunitaryclassification.',
 'automatic_promotions':0,'native_ports':0}
(D/'spatial-phase-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('minimum',mineig,'uniformmargin',margin)
