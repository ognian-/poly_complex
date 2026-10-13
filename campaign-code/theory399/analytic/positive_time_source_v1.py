"""Changed block-domain smoothing and singular Thorin auxiliary quadrature."""
from sage.all import QQ,RealBallField,RealIntervalField
from pathlib import Path
import json,math
D=Path(__file__).parent;B=RealBallField(240);R=RealIntervalField(210);enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for levels in [[0,36,1296,46656],[0,216,46656,10077696]]:
 for order in [1,2,4]:
  time=QQ(1)/7;f=[B(l)**order*(-B(time*l)).exp()for l in levels];total=sum(abs(f[j]-f[j+1])for j in range(len(f)-1))+abs(f[-1]);bound=2*(B(order)/(B(1).exp()*time))**order;assert R(total).upper()<=R(bound).lower()
  rows.append({'changed_block_levels':levels,'order':order,'time':str(time),'finite_Abel_coefficient_sum':enc(total),'uniform_bound':enc(bound),'terminal_term_retained':True})
# nu(ds)=(5sqrt3/8)s^-3/2 exp(-sqrt3/(2sqrt(s)))ds for literal time5.
C=5*B(3).sqrt()/8;quad=[]
for m in [2,4,8]:
 N=3**(4*m);delta=QQ(1)/3**(2*m);c=QQ(1)/3;w=B(2*N).log()/N
 bias=2*C*(B.pi()/c).sqrt()*B(delta).sqrt();lip=C*B.pi().sqrt()/(2*B(c).sqrt()*B(delta)**(QQ(3)/2));error=bias+lip*w
 quad.append({'digits_per_auxiliary_stream':4*m,'N':str(N),'cutoff_delta':str(delta),'base_damped_auxiliary_error':enc(error),'derivative_bounds_through_four':[enc(error*2**(r+3)*math.factorial(r+2))for r in range(5)]})
out={'schema':'Theory399PositiveTimeAndThorinAuxiliary-v1','tests':[14,29,34,35,49,62],
 'actual_block_semigroup':'Any actual increasing block-end PF filtration with increasingLambda_j uses the retained normal state expectationsE_j. Abel summation withterminal term gives ||T_z||cb<=sec(argz), while forrealt>0, ||L^m T_t||cb<=2(m/(et))^m, m>=1, from totalvariation oflambda^m exp(-t lambda).',
 'positive_time_product':'Tensor withthe sameoriginalscalarPsi, whose actual complete sectorconstant is10^10. On disk|z-t|<=t/2 theproductconstant<=3*10^10. Cauchygives ||L_total^m T_t||cb<=3*10^10 m!(2/t)^m, providing a normalpositive-timegraphcore intoallpowers of the CHANGEDblockgenerator.',
 'block_domain_guard':'Positive-time regularization isfor itsownblockdomain. It doesnotmake the originalfinespectrum andblockdomains equal, nor supplyE81 or a physicalclock.',
 'changed_block_checks':rows,
 'actual_Thorin_density':'nu(ds)=(5sqrt3/8) s^(-3/2) exp[-sqrt3/(2sqrt(s))] ds. Derive by pushingmass(5/2)e^-x dx throughs=3/(4x²); this is the originaltimefiveThorinmeasure, not a fittedmixture.',
 'damped_auxiliary':'F_c(E)=integral s exp(-csE)nu(ds), withE~Exp1. Densitybound gives F_c(E)<=C sqrt(pi)/(sqrt(cE)) and |F_cprime(E)|<=C sqrt(pi)/(2sqrt(c) E^(3/2)), C=5sqrt3/8.',
 'inverse_auxiliary_approximation':'CapE belowdelta, evaluate at the actual rationalenclosed midpoint-exponential primitiveE_N. Original capbias<=2C sqrt(pi delta/c), and cappedLipschitzerror<=C sqrt(pi)/(2sqrt(c)delta^(3/2))*log(2N)/N. This is a certified changed inverse-auxiliary implementation for the sourceiteratedintegral, despite the original infinitefirstmoment.',
 'derivatives':'For theta in[1/2,3/2], differentiationthroughorder4 of exp(-c theta(X+sE)) is controlled using y^r exp(-y/2)<=2^r r! andthe same densitymajorant. The conservative multiplier2^(r+3)(r+2)! in the receipts bounds the corresponding capped auxiliary error for the scaled exponentialfeatures; this doesnot identify a full inverseCDF forX.',
 'changed_auxiliary_receipts':quad,
 'hostiles':['Uncapped uniformLipschitz boundfails atE=0 becauseF_c(E) growsatmostE^-1/2 anditsderivativeE^-3/2.','Undampedsourcefirstmoment diverges; theextra sourceintegrability hypothesis isnot met.','PrimitiveE_N isindependent onlyif itsnative digitblock isdisjoint from X and the secondleg.','ActualoriginalX inversequantile and complete derivative-tail comparison remain a missingproducer.'],
 'automatic_promotions':0,'native_composition':False}
(D/'positive-time-source-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('changedblock6 andsingularauxiliary3 throughfourderivatives')
