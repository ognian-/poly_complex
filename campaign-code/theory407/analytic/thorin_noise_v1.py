"""Certified finite Laplace observations and a quantitative noncompact hostile."""
from sage.all import QQ,RealIntervalField
from math import factorial
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent;R=RealIntervalField(200)
def observation(alpha,b,k,r,c,N):
    low=QQ(1)/2**16;cut=QQ(32);bounds=[];a=low
    while a<cut:
        z=min(2*a,cut)
        bounds.extend(a+(z-a)*QQ(j)/N for j in range(N));a=z
    bounds.append(cut)
    def tail(y):return (-R(y)).exp()*sum(R(y)**j/factorial(j)for j in range(k))
    f=lambda y:(1+R(b*c)/R(y)**r).log()
    lower=R(0);upper=R(0)
    for x,y in zip(bounds,bounds[1:]):
        w=tail(x)-tail(y);w=R(max(0,w.lower()),w.upper())
        lower+=w*f(y);upper+=w*f(x)
    zero=R(low)**k/factorial(k-1)*((1+R(b*c)).log()/k+r*((1/R(low)).log()/k+R(1)/k**2))
    inf=R(b*c)*R(cut)**(-r)*tail(cut)
    exponent=R(alpha)*R(lower.lower(),(upper+zero+inf).upper())
    return (-exponent).exp(),len(bounds)-1
rows=[]
for params in [('5/2','3/4',1,2),('7/3','5/4',2,3),('11/4','2/5',3,1)]:
    a,b,k,r=params;a,b=QQ(a),QQ(b)
    for c in [QQ(1)/4,QQ(1),QQ(4),QQ(16)]:
        start=time.perf_counter();v,calls=observation(a,b,k,r,c,128)
        assert 0<v.lower()<v.upper()<1
        rows.append({'parameters':[str(a),str(b),k,r],'c':str(c),'Laplace_interval':[str(v.lower()),str(v.upper())],'positive_cells':calls,'wall_seconds':time.perf_counter()-start})
out={'schema':'Theory407ThorinFiniteNoiseBounds-v1','automatic_promotions':0,'observations':rows,
 'positive_quadrature':'Integer k,r>0: exact Gamma survival e^-y sum_(j<k)y^j/j! gives cell masses; decreasing log(1+bc/y^r) brackets each cell. Endpoint0 bound epsilon^k/(k-1)!*[log(1+bc)/k+r(log(1/epsilon)/k+1/k^2)] and infinity bound bc R^-r GammaSurvival_k(R) are included.',
 'quantitative_global_hostile':'For theta=(alpha,1,3,1), theta_prime=(alpha,2,5,2), all0<=c<=C satisfy |L_theta(c)-L_theta_prime(c)|<=2 alpha C/3. Indeed log(1+x)<=x and E Gamma(k,1)^(-r)=Gamma(k-r)/Gamma(k) give F_theta<=C/2 and F_theta_prime<=C/6. Parameter separation is at least2 in k, yet observations become arbitrarily close as alpha->0. No globally uniform inverse modulus exists for any bounded finite Laplace window without compact/alpha-lower guards.',
 'finite_compact_theorem':'For every compact positive parameter box K and epsilon>0, finitely many positive Laplace parameters c_1,...,c_m and delta>0 distinguish every pair theta,theta_prime in K at distance>=epsilon by max_i |L_theta(c_i)-L_theta_prime(c_i)|>=delta. Thus feature errors<=delta/3 and a fit within delta/3 force distance<epsilon. This is a source-dependent finite-existence stability theorem, not an explicit four-observer inverse radius.',
 'compact_proof':'Full-law injectivity proved406 gives a separating Laplace value for every distinct pair. Parameter continuity follows dominated convergence uniformly on compact positive parameter sets, using Gamma-density endpoint envelopes. Cover the compact epsilon-separated pair set by neighborhoods on which one selected Laplace difference exceeds half its positive value; a finite subcover supplies m and the minimum delta.',
 'finite_Gamma_sum_obstruction':'For every positive alpha,b,k,r the original Thorin rate measure has a strictly positive continuous density. A finite independent Gamma sum has a finite atomic Thorin measure. Stieltjes uniqueness excludes equality, including the original k1,r2 law. This excludes finite Gamma SUMS only; finite Gamma-product Mellin and unrestricted Fox-H representations remain open.',
 'guards':['Certified12 observations are separately checked finite inputs and do not certify a nonsingular four-parameter Jacobian.','Full Fisher/RKHS equality, native sampling and a specified finite-observer inverse modulus remain.','The original k1,r2 first moment remains infinite.'],'native_composable':False}
(D/'thorin-noise-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS12 certified four-feature observations; global noisy hostile and compact finite theorem')
