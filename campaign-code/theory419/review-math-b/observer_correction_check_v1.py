"""Independent receiver-local verification of the repaired Gaussian event."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
R=RealBallField(320)
src='campaign-code/theory412/analytic/thorin-k2-output-v1.json'
J=matrix(R,[[R(z) for z in row] for row in json.load(open(src))['jacobian']]);A=J.inverse()
output='campaign-code/theory419/analytic/observer-fisher-guard-output-v3.json'
pub=json.load(open(output));N=QQ(16623);H=QQ(640);r=1/(32*N*H);threshold=r/2
assert max(sum(abs(z).upper() for z in row) for row in A)<N
rows=[]
for row in pub['rows']:
    sig=vector(QQ,row['original_standard_deviations'])
    cov=diagonal_matrix(R,[z*z for z in sig]);cov2=A*cov*A.T
    corrected=row['same_covariance_new_preconditioned_Gaussian_event']
    rho=list(map(QQ,corrected['rational_rho']))
    # Compute each transformed variance independently as a diagonal covariance entry.
    actual=[6*cov2[i,i].sqrt() for i in range(4)]
    assert all(v.upper()<=z for v,z in zip(actual,rho)) and max(rho)<threshold
    assert QQ(corrected['parameter_error_infinity_upper'])==2*max(rho)
    hostile=vector(QQ,row['rejected_original_raw_event']['explicit_noise_in_both_old_boxes'])
    assert all(abs(hostile[j])<=6*sig[j] for j in range(4))
    assert max(abs(x).lower() for x in A*hostile)>threshold
    small=row['changed_smaller_noise_receiver'];sm=vector(QQ,small['standard_deviations'])
    assert sm==sig/40 and N*6*max(sm)<threshold
    assert QQ(small['parameter_error_infinity_upper'])==2*N*6*max(sm)
    rows.append(dict(original_sigma=list(map(str,sig)),independent_six_sigma=list(map(str,actual)),rational_rho=list(map(str,rho)),new_event_passes=True,old_event_has_actual_hostile_witness=True,smaller_receiver_passes=True))
assert (8*R(-18).exp()).upper()<QQ(122)/10**9
out=dict(schema='Theory419IndependentObserverCorrection-v1',status='PASS',automatic_promotions=0,inputs=[pin(src),pin(output),pin('campaign-code/theory419/analytic/observer_fisher_guard_v3.py')],precision_bits=320,rows=rows,
         proof='Each coordinate of A epsilon is centered Gaussian with variance (A Sigma A^T)_ii. Independence of transformed coordinates is unnecessary: four marginal two-sided Chernoff bounds sum to8exp(-18). The retained contraction gives parameter error <=2||A epsilon||∞ on the new event at truth theta0.',
         truth_guard='Only theta0; another truth needs a remaining image margin.',
         original_event_status='REJECTED-AS-A-CERTIFIED-IMAGE-EVENT; original Fisher matrices and Gaussian law remain valid.',
         affected_tests=[8,13,14,35,41,49,64,65,70],
         propagation_requirement='Final qualification must supersede both original inverse-noise interpretations across every affected literal/source/discovery/discussion consumer; mathematical blocker is resolved once these operative pins are adopted.')
(D/'observer-correction-check-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')

oldpath='campaign-code/theory418/analytic/observer-noise-budget-output-v1.json';old=json.load(open(oldpath))
assert QQ(old['maximal_preconditioned_observation_radius_from_this_envelope'])==threshold
for row in old['noise_budgets']:
    assert N*QQ(row['observation_infty_error'])/(1-QQ(old['contraction']))==QQ(row['parameter_error_target'])/2==QQ(row['noise_contribution_bound'])
selection='campaign-code/theory418/root/selected-records-input-v1.json';sel=json.load(open(selection));affected=[]
for row in sel['records']:
    fields=[k for k,v in row.items() if isinstance(v,str) and 'improvingcertifiedobservationimage' in v]
    if fields:affected.append(dict(record_id=row['id'],ordinal=row['ordinal'],fields=fields))
inherit=dict(schema='Theory419BoundedInheritedObserverCheck-v1',status='PASS-INHERITED418-EVIDENCE-UNCHANGED',automatic_promotions=0,inputs=[pin(oldpath),pin('campaign-code/theory418/analytic/observer_noise_budget_v1.py'),pin(selection)],finding='Theory418 explicitly reports a preconditioned image radius and includes N/(1-q) in every raw-noise budget. The mathematical error begins in Theory419 v1/v2. No invalidation of the inherited418 envelope or budgets is justified.',optional_clarity_rows=affected,optional_clarity_text='Replace or qualify the shorthand certified observation image with preconditioned observation image. This changes no proved bound and must preserve historical evidence.',rejected_inherited_records=0)
(D/'inherited-observer-check-v1.json').write_text(json.dumps(inherit,indent=2)+'\n')
print('PASS repaired observer events and bounded inherited418 check')
