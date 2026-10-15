"""A noncentral truth neighborhood with the corrected preconditioned Gaussian event."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
x=json.load(open('campaign-code/theory419/analytic/observer-fisher-guard-output-v3.json'));N=QQ(16623);H=QQ(640);K=16*N*H;r=1/(2*K);delta=r/16;bias=QQ(1)/10**15
shift=delta+K*delta*delta/2;rows=[]
for row in x['rows']:
 rho=max(map(QQ,row['same_covariance_new_preconditioned_Gaussian_event']['rational_rho']));total=shift+rho+N*bias;assert total<r/2
 rows.append(dict(original_standard_deviations=row['original_standard_deviations'],truth_radius=str(delta),truth_image_shift_upper=str(shift),raw_systematic_bias_infinity=str(bias),bias_preconditioned_bound=str(N*bias),Gaussian_preconditioned_bound=str(rho),total_image_displacement_upper=str(total),image_radius=str(r/2),strict_margin=str(r/2-total),parameter_error_relative_to_actual_truth=str(2*(rho+N*bias)),failure_probability_upper='8 exp(-18)'))
# Hostile fullchart truth radius consumes more than entire image budget before noise.
assert r+K*r*r/2>r/2
out=dict(schema='Theory420ObserverUniformTruth-v1',status='PASS',receiver=x['receiver'],rows=rows,proof='For ||h*||inf<=delta, Taylor gives ||A(F(theta0+h*)-F0)||inf<=delta+(K/2)delta². Add ||Aepsilon||<=rho and ||Abias||<=Nb. Their sum<r/2 gives a fixedpoint in originalradiusr. Both truth and estimate are in thatball, where ||A DF-I||<=1/2. Subtractingtheirtwoequations gives ||estimate-truth||<=2(rho+Nb).',noise_event='SameoriginalGaussian covariance and corrected event |(Aepsilon)i|<=rho_i. Transformedcoordinates maycorrelate; only marginalChernoff plusunion bound isused.',hostile='The fulloriginalchart-radius truthball doesnot fit the same imagebudget; neither the rejected raw6sigmabox nor a selected-law Laplace value is substituted.',remaining='Global81chartselection and originalcontinuousdensityscore/Fisher/RKHS; actualsame-lawGammaMellin-to-originalk2observermap, with allphysical/periodmarkings.',automatic_promotions=0,native_composable=False)
(D/'observer-uniform-truth-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS samecovariance noise plusnoncentraltruth andsystematicbias')
