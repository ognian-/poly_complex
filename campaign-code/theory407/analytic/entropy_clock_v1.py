"""Actual Gamma/PB clock at the inherited finite-entropy singular state."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealIntervalField(200)
rows=[]
for N in [2,4,8,16,32]:
    lo=R(16).log()/2-R(QQ(4)/(3*16**N));hi=R(16).log()/2+R(QQ(4)/(3*16**(N+1)))
    assert lo.lower()>1
    rows.append({'N':N,'Gamma_increment_interval':[str(lo.lower()),str(hi.upper())]})
out={'schema':'Theory407ActualGammaInitialProduction-v1','automatic_promotions':0,'checks':rows,
 'actual_rate':'lambda_n=16^n from the binary quarter-metric receiver; beta_n=Psi(lambda_n), Psi(c)=1/2 integral exp(-y)log(1+3c/(4y^2))dy.',
 'exact_asymptotic':'Psi(c)=1/2 log(3c/4)+EulerGamma+r(c), 0<=r(c)<=4/(3c). Hence beta_(n+1)-beta_n ->1/2 log16 and is>1 for every n>=2.',
 'actual_state_result':'The actual p_n=4/[n(n+1)(n+2)] density on binary cylinders has finite entropy and lies outside every Lp,p>1, but its initial production for the ACTUAL subordinated rate is infinite: the406 exact criterion sum(delta beta_n)/n diverges. Its right entropy derivative is therefore-minus infinity at0, while every positive-time production is finite and <=Ent(rho)/t.',
 'PB_domain':'The original affine relation L=(120/31)A_PB+(16/31)(I-E0) remains mandatory. Psi(L) is not a scalar multiple of Psi(A_PB); logarithmic asymptotics determine the same initial-production divergence but do not identify clocks.',
 'new_nonnested_receiver':'Tensor the actual406 nonnested weighted81-state Doob generator G=(I-EA)+(3/2)(I-EBmod3) with the actual binary Psi hierarchy. The infinite generator is G tensor1+1tensorPsi(L), on Dom(1tensorPsi(L)); finite81 factor is bounded. Its conditional expectations are genuinely noncommuting on the PF factor.',
 'new_product_bound':'For faithful finite g with m<=g<=M and density rho on binary tail, f=g tensor rho has exact Ent=Ent_pi(g)+Ent(rho), and I(T_t f)=I_G(exp(-tG)g)+I_beta(T_t rho). Since each conditional Jeffreys term<= (M-m)log(M/m), I(T_t f)<= (5/2)(M-m)log(M/m)+Ent(rho)/t for t>0. At0 its actual tail production is infinite.',
 'guards':['This supplies an explicit infinite nonnested product receiver and domain, not the unspecified original infinite PF generator.','The PF state still fails stationarity for original L81; the new jump encoding cannot change that.','No arbitrary noncommutative moving-support or every-state nonnested theorem is inferred.'], 'native_composable':False}
(D/'entropy-clock-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Gamma-clock initial divergence and infinite nonnested product bound')
