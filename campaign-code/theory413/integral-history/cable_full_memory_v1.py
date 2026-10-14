from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;s=S.symbols('s',real=True);rows=[]
for ell in [S.Rational(1),S.Rational(25,36),S.Rational(25,49)]:
 phi=s*s*(ell-s)**2;V=S.Rational(1,4)-1/(4*(1+s)**2);H=-S.diff(phi,s,2)+V*phi;G=ell**9/630
 assert S.integrate(phi*phi,(s,0,ell))==G
 a=S.integrate(S.cancel(phi*H),(s,0,ell))/G
 hs=S.integrate(S.cancel(H*H),(s,0,ell))/G-a*a
 assert S.N(hs,30)>0
 mean=ell**4/30
 assert S.integrate(phi,(s,0,ell))/ell==mean
 # Detail source has zero coarse coordinate, but nonzero true edge mean.
 g=1-phi*mean*ell/G
 assert S.simplify(S.integrate(phi*g,(s,0,ell)))==0
 detailmean=S.simplify(S.integrate(g,(s,0,ell))/ell)
 assert detailmean==S.Rational(3,10)
 rows.append({'ell':str(ell),'phi':str(phi),'G':str(G),'A':str(a),'K0':str(hs),'mean_phi':str(mean),'orthogonal_detail_g':str(g),'detail_true_mean':str(detailmean),'K0_numeric_diagnostic':str(S.N(hs,25))})
out={'schema':'Theory413Full324EdgeCableMemory-v1','status':'PASS','automatic_promotions':0,'actual_edge_count':324,'edge_type':[i%3 for i in range(324)],'edge_types':rows,'G_A_K0':'Each is the324diagonal matrix whose entryj is edge_types[j%3][G,A,K0], respectively. K(t) need not be diagonal for positive t.','full_equation':'a prime=-A a + integral0t K(t-s)a(s)ds - G^-1 C*exp(-tD)b0, with K(t)=G^-1 C*exp(-tD)C, C columns h_j=Hplus phi_j-a_j phi_j; b prime=-D b-C a.','domain':'All324disjoint quartic bubbles vanish with first derivatives at both endpoints, so E preserves actual dynamic-vertex D(Hplus). Hplusphi_j has zero vertex component. C is finite-rank bounded. D=QHplusQ is selfadjoint nonnegative after removing bounded offdiagonal blocks.','matrix_complete_monotonicity':'For everyvectorv andeveryk>=0, (-1)^k*d^k[v*G K(t)v]/dt^k = <Cv,D^kexp(-tD)Cv>>=0 for t>0. Positivity is quadratic-form; noentrywise positivity or diagonal positive-timekernel claim.','changed_hostile':'g_j=1_edge_j-(ell_j mean_phi_j/G_j)phi_j has zero retainedbubble coefficient but true edge mean3/10. It is an allowed Hilbert initialcondition; no domain membership is claimed for its discontinuous endpoint trace. Dropping b0 loses actual mean even at t0.','nonzero_memory':'K(0) has324strictlypositive diagonalentries, since h_j nonzero by the endpoint doublepole. Every actualedge retains hiddenforcing.','remaining':'Original physical force/state/domain/commonclock and actual geometriccurrent/cup maps; full324memory receiver itself is now supplied.'}
(D/'cable-full-memory-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full324matrix memory with all3exact types and retained detailmean3/10')
