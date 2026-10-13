"""Bilateral boundary extension and exact incompatibility of original restriction/V."""
from pathlib import Path
import sympy as s,json
D=Path(__file__).parent
rows=[]
for n in [3,5,8]:
 # Window -n..n, inner-coordinate checks exclude declared finite endpoints.
 N=2*n+1;F=s.zeros(N);V=s.zeros(N);P=s.zeros(n+1,N);Vp=s.zeros(n+1);Fp=s.zeros(n+1)
 for i in range(N-1):F[i,i+1]=1;V[i+1,i]=3
 for i in range(n+1):P[i,n+i]=1
 for i in range(n):Fp[i,i+1]=1;Vp[i+1,i]=3
 assert (F*V)[1:-1,1:-1]==3*s.eye(N-2) and (V*F)[1:-1,1:-1]==3*s.eye(N-2)
 d=P*V-Vp*P
 assert d[0,n-1]==3 and sum(x!=0 for x in d)==1
 assert P*F==Fp*P
 rows.append({'window':[-n,n],'interior_FV_equals_p':True,'interior_VF_equals_p':True,'restriction_F_commutes':True,'restriction_V_defect':'3 phi^-1 x[-1] at coordinate0','defect_rank':int(d.rank())})
# A genuine nonzero vertical differential, preserve negative cohomology overZ/9.
z=s.symbols('z');d=s.diag(3,0);assert d.rank()==1
negative=[(a,b)for a in range(9)for b in range(9)if (3*a)%9==0];assert len(negative)==27
# Singular original ring mod3[e]/e10: Frobenius kills e4 and cannot hit e.
exponents=list(range(10));image=sorted(set(3*j for j in exponents if 3*j<10));kernel=[j for j in exponents if 3*j>=10];assert 1 not in image and 4 in kernel
out={'schema':'Theory400BilateralFVExtension-v1','tests':[26,27],'rows':rows,
 'actual_coefficients':'On perfectAinf withxi_h=phi^-h(xi) extendh toallZ, T_h=[[0,xi_h³],[-xi_h²,0]]. Etilde=union_m3^-m product_(h in Z)Ainf², withdeclaredproducttopology/common-denominatorlattice.',
 'construction':'F x_h=phi(x_(h+1)), Vx_h=3phi^-1(x_(h-1)); thenFV=VF=3, Fdelta=deltaF andVdelta=deltaV. Both arecontinuousfixedshifts andlatticepreserving. Bilateralextensionrepairsoperatorrelationsonthechangedcarrier.',
 'restriction':'r forgetsnegativeindices. rF=Fplusr, butrV-Vplusr=3phi^-1(x_-1)at0. To forcecommutationforanF-and-V-invariant subspace requiresx_-k=0for allk>=1 byVinvariance; Finvariance thenforcesx0,x1,...=0. Thus no nonzero subspace withoriginalzeroboundaryV supportsbothrestrictioncompatibilities when3injective. Generalextensionscanretainboundarymemoryinstead; no originalWitttowercomparison is claimed.',
 'negative_cohomology':'The suppliedverticalcomplexK=[(Z/9)^2 --diag(3,0)--> (Z/9)^2] hasnonzerodifferential andH^-1=Z/3 plusZ/9 oforder27. It mustremaininthecompleted comparison; deletingitcannotbeaquasiisomorphism.',
 'singular_F':{'monomial_F_image_exponents':image,'monomial_kernel_exponents':kernel,'e_has_no_preimage':True,'e4_nonzero_killed':True},
 'source_guard':'Theinsertionpaper splitmonomorphism/naturalinverse-limit mechanism suppliesneitherinvertibleF onR=F3[e]/e10norgeometricsourcecomparison. Bilateralperfectcoefficientextensionchanges thecarrieranddoesnottransplantthrough singularW(R).',
 'remaining':'Boundarymemoryextensioncompatiblewithactualrestriction,GaloisandderivedWittforms; continuousgeometricsectionandcompleted/solidtensorcomparisonwithallnegativecohomology.',
 'automatic_promotions':0,'native_ports':0}
(D/'bilateral-tail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('bilateral',len(rows),'restrictionrank1; negativeorder',len(negative))
