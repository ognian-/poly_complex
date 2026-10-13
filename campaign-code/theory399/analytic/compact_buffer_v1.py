"""New exact sufficient slope and compactness route beyond strong resolvent."""
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(220);K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);lp=(67+r)/150;lm=(67-r)/150;k=lm/lp;J=(Q-lm*matrix.identity(K,2))/(lp-lm);a=J*vector(K,[1,1]);P=matrix(K,2,2,lambda i,j:Q[i,j]*a[j]/(lp*a[i]));M=matrix(K,2,2,lambda i,j:P[i,j]**(-3));rho=(AA(M.trace())+AA(M.trace()**2-4*M.det()).sqrt())/2
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for slope in [QQ(6)/5,QQ(121)/100,QQ(49)/40,QQ(5)/4]:
 # Compare rho*kappa^(2slope)<1 by integer powers, avoiding real logs.
 z=AA(rho)**slope.denominator()*AA(k)**(2*slope.numerator());good=z<1
 rows.append({'slope':str(slope),'integer_power_test':enc(z),'sufficient_energy_bound_decays':bool(good)})
assert not rows[0]['sufficient_energy_bound_decays'] and rows[1]['sufficient_energy_bound_decays']
pmax=max(AA(v)for v in P.list());assert pmax<1
out={'schema':'Theory399CompactBufferNormResolvent-v1','tests':[70,62],
 'receiver':'Same actual stationary DoobP, canonical PB massmetric diam[v]=mu[v]², finite-survival prefix plusPtail and natural square-root densityunitary.',
 'changed_exact_slope_tests':rows,'new_sufficient_terminal_slope':'121/100','previous_sufficient_strong_slope':'5/4',
 'compactness_argument':'The fixed PB form has finite multiplicity levels and eigenvalues tending uniformly toinfinity, becausemaxP<1 andlambda_v>=c mu[v]^-4. Thus its formunitball embedscompactly inL2. Uniformclose density/kernel coefficients give q(v)<=C q_n(v) before densityunitary; bounded resolventimages therefore form a bounded fixed-form set. Since U_n=sqrt(r_n)->I inoperatornorm, their transportedimages are collectivelycompact. Previously established Mosco gives strongresolvent; selfadjointness and collectivecompactness upgrade to normresolvent.',
 'proof_norm_upgrade':'If normconvergence fails, choose boundedf_n withdefect>=epsilon. Extract weakf_n->f. Collectivecompactness gives stronglyconvergentR_n f_n; selfadjointness and strongR_n imply its limitRf by pairings. CompactR givesRf_n->Rf, contradiction.',
 'operator_domain':'No equality of unboundedoperatordomains or uniform relative-formbound claimed. Compactness yields qualitative normresolvent with no rate.',
 'sufficient_slope_proof':'Actual P(-3)rho bound gives E(sqrt r_n)<=C kappa^(2ceil(cn))rho^n plus vanishingrooterror. Integer-power test for121/100 isrho^100*kappa^242<1. Burn-in any divergentsequence, includingceil(log_3(n+1)).',
 'lower_slope_control':'At6/5, rho^5*kappa^12>1, so this integrated-energy upperbound doesnot decay. This is no nonconvergence or impossibility theorem.',
 'essential_guards':['Uniform coefficientcomparison uses exactlythe frozen finite-survival/P-tail PBkernel anddensity; no arbitrary varyingmetric.', 'A stronglyconvergent family withoutcollectivecompactness canfail normconvergence: rankoneprojectionsonto movingbasisvectors.', 'The spectrum andstate arePB massmetric, notshiftedAFHilberttrace orphysicalGamma.'],
 'automatic_promotions':0,'native_composition':False}
(D/'compact-buffer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('121/100 succeeds;6/5 fails upperbound',rows)
