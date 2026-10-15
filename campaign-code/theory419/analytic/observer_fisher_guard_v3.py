"""Append-only correction of the observer image-radius units and noise event."""
from sage.all import *
from pathlib import Path
import hashlib
import json

D = Path(__file__).parent
R = RealBallField(240)


def pin(path):
    p = Path(path)
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def upper_rational(ball):
    return QQ(ceil(ball.upper() * 10**30)) / 10**30


source = Path('campaign-code/theory412/analytic/thorin-k2-output-v1.json')
old = json.loads(source.read_text())
J = matrix(R, [[R(z) for z in row] for row in old['jacobian']])
assert J.nrows() == J.ncols() == 4 and not J.det().contains_zero()
A = J.inverse()
N, H = QQ(16623), QQ(640)
K = 16*N*H
r = 1/(2*K)
q = K*r
threshold = r*(1-q)
assert q == QQ(1)/2 and threshold == QQ(1)/680878080
inverse_row_sums = [sum(abs(A[i,j]) for j in range(4)) for i in range(4)]
assert all(z.upper() < N for z in inverse_row_sums)
tail = R(8)*R(-18).exp()
assert tail.upper() < QQ(122)/10**9
rows = []
for scales in [[1,2,3,4], [4,1,2,3]]:
    sig = [QQ(k)/10**14 for k in scales]
    eta = 6*max(sig)
    cov = diagonal_matrix(R, [s*s for s in sig])
    F = J.T*cov.inverse()*J
    minors = [F[:k,:k].det() for k in range(1,5)]
    assert all(z.lower() > 0 for z in minors)
    box_rows = [6*sum(abs(A[i,j])*sig[j] for j in range(4)) for i in range(4)]
    assert box_rows[1].lower() > threshold
    assert eta < threshold and N*eta > threshold
    signs = [1 if A[1,j].lower() > 0 else -1 for j in range(4)]
    assert all(A[1,j].lower() > 0 or A[1,j].upper() < 0 for j in range(4))
    hostile_noise = vector(QQ, [6*sig[j]*signs[j] for j in range(4)])
    hostile_image = A*vector(R, hostile_noise)
    assert hostile_image[1].lower() > threshold
    assert all(abs(hostile_noise[j]) <= 6*sig[j] <= eta for j in range(4))

    # The true exact Jacobian and inverse lie in these outward enclosures.
    # Four transformed coordinates may be correlated; no independence is used
    # in their marginal Gaussian Chernoff bound followed by a union bound.
    transformed_covariance = A*cov*A.T
    six_std = [6*sum(A[i,j]**2*sig[j]**2 for j in range(4)).sqrt() for i in range(4)]
    rho = [upper_rational(z) for z in six_std]
    assert all(z.upper() <= b for z,b in zip(six_std,rho))
    assert max(rho) < threshold

    # Explicitly changed receiver: every standard deviation is divided by 40.
    smaller_sig = [s/40 for s in sig]
    smaller_eta = 6*max(smaller_sig)
    assert max(smaller_sig) == QQ(1)/10**15
    assert N*smaller_eta < threshold
    smaller_box_rows = [z/40 for z in box_rows]
    assert all(z.upper() < threshold for z in smaller_box_rows)
    smaller_cov = cov/(40**2)
    smaller_F = J.T*smaller_cov.inverse()*J
    assert all((smaller_F[i,j]-1600*F[i,j]).contains_zero() for i in range(4) for j in range(4))
    smaller_minors = [smaller_F[:k,:k].det() for k in range(1,5)]
    assert all(z.lower() > 0 for z in smaller_minors)

    rows.append(dict(
        original_standard_deviations=list(map(str,sig)),
        original_covariance=[[str(z) for z in row] for row in cov.rows()],
        original_Fisher=[[str(z) for z in row] for row in F.rows()],
        original_positive_leading_principal_minors=list(map(str,minors)),
        rejected_original_raw_event=dict(
            event='||epsilon||_infinity <= eta at y=F(theta0)+epsilon',
            eta=str(eta),
            erroneous_raw_eta_less_than_preconditioned_threshold=True,
            correct_sufficient_raw_eta_threshold=str(threshold/N),
            sufficient_raw_test_fails=True,
            preconditioned_norm_bound=str(N*eta),
            anisotropic_event='|epsilon_j| <= 6 sigma_j for each of four coordinates',
            actual_anisotropic_preconditioned_row_bounds=list(map(str,box_rows)),
            anisotropic_event_also_fails=True,
            explicit_noise_in_both_old_boxes=list(map(str,hostile_noise)),
            hostile_preconditioned_image=list(map(str,hostile_image)),
            interpretation='These old events do not imply the certified local image condition. This is not a proof that inversion fails outside that sufficient image.'),
        same_covariance_new_preconditioned_Gaussian_event=dict(
            event='For each i=1,...,4, |(J0^-1 epsilon)_i| <= rho_i, with the rational rho_i below',
            six_times_four_row_standard_deviations=list(map(str,six_std)),
            rational_rho=list(map(str,rho)),
            maximum_rho=str(max(rho)),
            exact_acceptance_inequality=f'{max(rho)} < {threshold}',
            transformed_covariance=[[str(z) for z in row] for row in transformed_covariance.rows()],
            failure_probability_upper='8 exp(-18)',
            failure_probability_enclosure=str(tail),
            parameter_error_infinity_upper=str(2*max(rho)),
            error_theorem='||theta_hat-theta0||_infinity <= 2 ||J0^-1 epsilon||_infinity <= 2 max_i rho_i',
            center_guard='The true parameter is theta0 and observations are F(theta0)+epsilon. No full-radius assertion is made about an arbitrary nearby truth.',
            independence_guard='The original four errors are independent centered Gaussians with the declared diagonal covariance. Transformed coordinates need not be independent.'),
        changed_smaller_noise_receiver=dict(
            relation_to_original='Each sigma is divided by 40; covariance is divided by 1600. This is a separately declared noise receiver.',
            standard_deviations=list(map(str,smaller_sig)),
            maximum_sigma=str(max(smaller_sig)),
            raw_six_sigma_radius=str(smaller_eta),
            preconditioned_upper_from_raw_event=str(N*smaller_eta),
            exact_acceptance_inequality=f'{N*smaller_eta} < {threshold}',
            anisotropic_preconditioned_row_bounds=list(map(str,smaller_box_rows)),
            event='||epsilon||_infinity <= 6 max_j sigma_j at y=F(theta0)+epsilon',
            failure_probability_upper='8 exp(-18)',
            parameter_error_infinity_upper=str(2*N*smaller_eta),
            Fisher_scaling='1600 times the original declared Fisher matrix, as an exact algebraic covariance-scaling identity',
            positive_leading_principal_minors=list(map(str,smaller_minors)))
    ))

out = dict(
    schema='Theory419ActualObserverFisherGuard-v3',
    status='PASS-WITH-EXPLICIT-ORIGINAL-EVENT-REJECTION',
    precision_bits=240,
    receiver='Original four log-Laplace observers at 1/4, 1/2, 1, 2 in the inherited Euler-sheared parameter chart at theta0=(alpha=5/2,b=3/4,k=2,r=2)',
    parameters=dict(N=str(N),H=str(H),K=str(K),parameter_radius=str(r),contraction=str(q),preconditioned_image_radius=str(threshold),sufficient_raw_image_radius=str(threshold/N)),
    exact_inverse_enclosure=[[str(z) for z in row] for row in A.rows()],
    inverse_infinity_row_sums=list(map(str,inverse_row_sums)),
    rows=rows,
    provenance=[pin(source), pin('campaign-code/theory417/analytic/observer-uniform-bound-output-v2.json'), pin('campaign-code/theory418/analytic/observer-noise-budget-output-v1.json'), pin('campaign-code/theory419/analytic/observer-fisher-guard-output-v1.json'), pin('campaign-code/theory419/analytic/observer-fisher-guard-output-v2.json'), pin('campaign-code/theory419/review-math-b/analytic-independent-output-v2.json')],
    authority='Outward Arb computations plus the inherited local contraction proof and the elementary Gaussian Chernoff/union-bound argument. No formal, native, global inverse or underlying density-Fisher admission.',
    affected_test_ordinals=[8,13,14,35,41,49,64,65,70],
    nonclaims=['The original raw-coordinate event is not certified by this correction.', 'Arbitrary nearby truth needs an explicit remaining image margin.', 'The declared observation Fisher matrix is not identified with continuous Gamma/Thorin density Fisher, RKHS, or geometric polarization.', 'Selected Mellin values require an actual adapter before substitution for the original observers.'],
    automatic_promotions=0,
    native_composable=False)
(D/'observer-fisher-guard-output-v3.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: original boxes rejected; same-covariance preconditioned Gaussian events and changed smaller-noise receiver certified at theta0')
