from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(220)
x=json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'));J=matrix(R,[[R(z)for z in row]for row in x['jacobian']]);assert J.nrows()==J.ncols()==4 and not J.det().contains_zero()
N=QQ(16623);H=QQ(640);radius=1/(32*N*H);obs_radius=radius/2
rows=[]
for scales in [[1,2,3,4],[4,1,2,3]]:
 cov=diagonal_matrix(R,[QQ(k*k)/10**28 for k in scales]);F=J.T*cov.inverse()*J
 # Sylvester criterion is checked with outward balls for this actual J.
 minors=[F[:k,:k].det()for k in range(1,5)];assert all(z.lower()>0 for z in minors)
 eta=6*max(scales)*QQ(1)/10**14;assert eta<obs_radius
 rows.append(dict(noise_standard_deviations=[str(QQ(k)/10**14)for k in scales],conditional_noise_radius=str(eta),Gaussian_event_failure_upper=str((R(8)*R(-18).exp()).upper()),noise_event='Condition on ||epsilon||infty<=6 max_i sigma_i; Gaussian noise is not deterministically bounded',local_inverse_parameter_error_upper=str(2*N*eta),conditional_Gaussian_Fisher=[[str(z)for z in row]for row in F.rows()],positive_principal_minors=list(map(str,minors))))
out=dict(schema='Theory419ActualObserverFisherGuard-v2',status='PASS',receiver='Original four Laplace observers at1/4,1/2,1,2 in the inherited Euler-sheared parameter chart near alpha5/2,b3/4,k2,r2',new_result='For a declared independent Gaussian measurement-noise model with known diagonal covariance Sigma, the actual local observation Fisher matrix is J^T Sigma^-1 J. Two changed anisotropic covariances give positive definite certified matrices and give a conditional noise event inside the original nonlinear inverse radius. Gaussian tails remain explicit.',local_observation_radius=str(obs_radius),rows=rows,source_law_guard='This is Fisher information of the declared noisy four-observation experiment. It is not Fisher information of the original continuous Gamma/Thorin density and not an identification with Work2/Prym polarization.',mellin_port_guard='The new selected complex Mellin certificates are different observables. They cannot be inserted as the four original Laplace values without an actual coordinate adapter and its error bounds.',remaining=['Original density score/Fisher and RKHS comparison','Global81chart image selection and injectivity','Exact Gamma/Mellin-to-original-observer map if desired','Actual geometric period/marked metric comparison'],automatic_promotions=0,native_composable=False)
(D/'observer-fisher-guard-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual4observer anisotropic Fisher and inverse noise guards')
