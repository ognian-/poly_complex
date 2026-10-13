from pathlib import Path
from fractions import Fraction as Q
import json
D=Path(__file__).parent
rows=[]
for alpha in[-1,0,1,2,3,4,5]:
 exponent=alpha-3;rows.append(dict(weight_power=alpha,radial_integrand_power=exponent,finite_L2=exponent>-1,borderline_log=exponent==-1))
# Flat oriented4metric volume r^3drdomega; unitperiodangular3form =pullbackS3volume/(2pi²), normr^-3/(2pi²).
# Onconformalmetric r^(2beta)g:3formnorm²rescalesr^-6beta,4volr^4beta => thresholdalpha-2beta>2.
out=dict(schema='Theory396OriginalResidueMetricDomain-v1',tests=[7,39,55],carrier='Original81puncturedflatT4',normalized_form='omega=(1/(2pi²)) sum_i(-1)^i x_i/r^4 dx_0 wedge...omitdx_i...wedge dx_3, integralS3omega=1',pointwise_norm_squared='1/(4pi^4*r^6)',weighted_L2_radial='(1/(2pi²))*integral_0^epsilon r^(alpha-3)dr',exact_threshold='finite iff alpha>2; alpha=2 logarithmic divergence',rows=rows,conformal_threshold='For g_beta=r^(2beta)g_flat anddensityr^alpha relativeg_beta, finite iff alpha-2beta>2.',energy_obstruction='NonzerolinkingperiodforcesunweightedL2divergence foranyclosedrepresentative: byCauchy-Schwarz on eachS_r,1<=area(S_r)*integral_Sr|omega|²; area2pi²r³, sointegraldr lowerbound(2pi²)^-1 integralr^-3dr. Thisisnotmerelytheparticularangularform.',domain_guard='Topologicalintegralclassesandtheactual84pairingarevalid. Unweightedfiniteenergy/coremembershiprequiresadifferenttarget, cutoff/relativeboundarycondition, orvanishinglinkingresidue. Aweightwithalpha>2 onlysettleslocalL2; closedformdomains,adjoints,selfadjointboundaryextensions andglobalGamma/RDICintertwiningneedseparatechecks.',automatic_promotions=0)
(D/'original-residue-metric-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
