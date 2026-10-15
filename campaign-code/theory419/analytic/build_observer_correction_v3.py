"""Append corrective authority overlay; never rewrite the sealed packets."""
from pathlib import Path
import gzip
import hashlib
import json

D = Path(__file__).parent
affected = [8,13,14,35,41,49,64,65,70]


def pin(path):
    p = Path(path)
    b = p.read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())


def write(name,obj):
    (D/name).write_text(json.dumps(obj,indent=2)+'\n')


base_checks = []
for name in ['seal-v1.json','supplement-seal-v1.json']:
    old = json.loads((D/name).read_text())
    for entry in old['files']:
        current = pin(entry['path'])
        assert current['sha256'] == entry['sha256']
        assert current['bytes'] == entry['bytes']
    base_checks.append(dict(seal=pin(D/name),all_files_unchanged=True,count=len(old['files'])))

correction = pin(D/'observer-fisher-guard-output-v3.json')
review = pin('campaign-code/theory419/review-math-b/observer-correction-check-output-v1.json')
records = json.loads((D/'proposed-records-v1.json').read_text())['records']
record_manifest = pin(D/'proposed-records-v1.json')
test_qualifications = []
for i,rec in enumerate(records):
    if rec['ordinal'] not in affected:
        continue
    test_qualifications.append(dict(
        ordinal=rec['ordinal'],
        record_id=rec['id'],
        full_original_record_ref=dict(manifest=record_manifest,json_pointer=f'/records/{i}'),
        full_original_test_ref=rec['full_test_ref'],
        correction=correction,
        qualified_families=['observer','metric'],
        original_questions_guards_and_completion_predicates_retained=True,
        other_family_claims_unchanged=True,
        parent_closed=False))
assert sorted(x['ordinal'] for x in test_qualifications) == affected

joins = []
for name in ['literal-results-v1.json.gz','discovery-consumer-results-v1.json.gz','source-action-results-v1.json','discussion-consumer-results-v1.json']:
    p = D/name
    raw = gzip.decompress(p.read_bytes()) if name.endswith('.gz') else p.read_bytes()
    obj = json.loads(raw)
    pointers = []
    direct_family_count = 0
    for i,row in enumerate(obj['rows']):
        encoded = json.dumps(row)
        family_match = any('/mechanisms/'+family in encoded for family in ['observer','metric'])
        ordinal_match = row.get('consumer_test_ordinal') in affected
        if family_match or ordinal_match:
            pointers.append(f'/rows/{i}')
            direct_family_count += int(family_match)
    joins.append(dict(
        manifest=pin(p),
        full_original_consumer_json_pointers=pointers,
        qualified_consumer_rows=len(pointers),
        direct_observer_or_metric_family_rows=direct_family_count,
        selectors='Rows referencing observer/metric mechanisms, plus every row routed to an affected test ordinal',
        retained='Full original literal/source/discovery question, completion predicate, guards and residuals through the pinned complete row; only the observer noise interpretation is qualified',
        closures_added=0,
        independent_experiment_credit=0))

qualification = dict(
    schema='Theory419ObserverNoiseQualification-v3',
    automatic_promotions=0,
    status='INDEPENDENTLY-CHECKED-ROOT-ADJUDICATION-REQUIRED',
    affected_test_ordinals=affected,
    historical_qualifications_preserved=[pin(D/'observer-noise-qualification-v1.json')],
    preserved_historical_outputs=[pin(D/'observer-fisher-guard-output-v1.json'),pin(D/'observer-fisher-guard-output-v2.json')],
    current_output=correction,
    current_code=pin(D/'observer_fisher_guard_v3.py'),
    full_derivation=pin(D/'observer-noise-derivation-v3.md'),
    independent_check=review,
    explicit_rejection='The v2 comparison eta < r/2 uses incorrect units. Both original common raw-coordinate events and the sharper anisotropic coordinate boxes fail to imply ||J0^-1 epsilon||infinity <= r/2; exact hostile vectors are retained. Old assertions of image inclusion and their conditional inverse-error interpretation are superseded.',
    preserved_claim='The original declared Gaussian observation Fisher matrices J0^T Sigma^-1 J0 remain positive definite pointwise at theta0.',
    operative_same_receiver_claim='At truth theta0 and y=F(theta0)+epsilon with the original independent Gaussian covariance, the new event |(J0^-1 epsilon)_i| <= rho_i for four rational rho_i bounds has failure probability <= 8 exp(-18). The actual six-times-row-standard-deviation bounds are below rho_i and max rho_i < r/2. On this new event, ||theta_hat-theta0||infinity <= 2 max rho_i. This does not reuse the old raw-coordinate event or its 2N eta estimate.',
    separate_changed_receiver='Dividing each original sigma by 40 gives max sigma=1e-15 and a separately accepted common raw-coordinate event with eta=6e-15, N eta < r/2 and error <= 2N eta. The covariance changes by 1/1600 and the Fisher matrix by 1600.',
    center_guard='At another true parameter theta*, an explicit remaining image margin is needed: ||J0^-1(F(theta*)-F(theta0))||infinity plus the preconditioned noise bound must be <= r/2. No arbitrary-nearby-truth use of the full noise radius is admitted.',
    probability_guard='The transformed four Gaussian coordinates can be correlated; the union bound uses only the four marginal tails. Original diagonal Gaussian covariance is a declared experiment, not derived from the underlying density.',
    unchanged_residuals=['Original density Fisher/score/RKHS comparison','Global 81-chart image and inverse','Actual selected Mellin to original four-observer adapter','Original geometric cochain/period/polarization comparison','Certified remaining image margin for other true parameters'],
    per_test_qualifications=test_qualifications,
    consumer_propagation=joins,
    propagation_to_peer_consumers='Any peer or root consumer importing the sealed observer/metric v1 producer or v2 qualification must compose this v3 overlay, retaining its original full question, predicates and other family claims. Old pins remain valid historical evidence and are not rewritten.',
    whole_binding_closures_added=0,
    native_additions=0,
    formal_additions=0,
    source_theorem_admissions=0,
    base_seals_verified=base_checks)
write('observer-noise-qualification-v3.json',qualification)

effort = json.loads((D/'effort-v2.json').read_text())
effort['schema'] = 'Theory419AnalyticEffort-v3'
effort['supersedes_estimate'] = 'effort-v2.json'
effort['rows'].append(dict(
    task='Independent-review correction: actual inverse covariance, hostile original boxes, center-specific Gaussian event and smaller-noise receiver',
    substantive_agent_minutes=2.5,
    protected_paper_implementation_agent_minutes=0))
effort['total_substantive_agent_minutes'] = 21.65
effort['protected_paper_implementation_agent_minutes'] = 9.7
effort['increment_provenance'] = 'Retrospective estimate of actual mathematical derivation, implementation and changed receiver checks; independent reviewer effort is not counted here. Packet construction, duplicate consumer propagation and waits are excluded.'
write('effort-v3.json',effort)

new_names = [
    'observer_precondition_probe_v1.py','observer-precondition-probe-output-v1.json',
    'observer_fisher_guard_v3.py','observer-fisher-guard-output-v3.json',
    'observer-fisher-run-v3.txt','observer-noise-derivation-v3.md',
    'observer-noise-qualification-v3.json','effort-v3.json',
    'build_observer_correction_v3.py']
packet = dict(
    schema='Theory419AnalyticAdvisoryPacket-v3',
    status='COMPLETE-ADVISORY-INDEPENDENT-CORRECTION-CHECKED-ROOT-ADJUDICATION-REQUIRED',
    base_packet=pin(D/'advisory-packet-v2.json'),
    base_seals_verified=base_checks,
    correction_qualification=pin(D/'observer-noise-qualification-v3.json'),
    exact_correction_output=correction,
    independent_correction_check=review,
    operative_effort=pin(D/'effort-v3.json'),
    extra_artifacts=[pin(D/n) for n in new_names],
    all_original25_tests_and_consumers_retained=True,
    affected_test_ordinals=affected,
    rejected_claim='Original raw-coordinate and anisotropic coordinate boxes imply the certified nonlinear image condition',
    operative_claim='At theta0, the same covariance has a distinct preconditioned Gaussian event inside the certified image; a separately changed smaller-noise receiver also admits the common raw-coordinate event',
    automatic_promotions=0,
    native_additions=0,
    formal_additions=0,
    whole_binding_closures_added=0,
    service_registry_admission=False)
write('advisory-packet-v3.json',packet)
write('seal-v3.json',dict(
    schema='Theory419AnalyticCorrectionSeal-v3',
    base_packet=pin(D/'advisory-packet-v2.json'),
    base_seals_verified=base_checks,
    files=[pin(D/n) for n in new_names+['advisory-packet-v3.json']],
    independent_check=review,
    historical_v1_v2_files_unchanged=True,
    automatic_promotions=0))
print(json.dumps(dict(packet=pin(D/'advisory-packet-v3.json'),seal=pin(D/'seal-v3.json'),qualification=pin(D/'observer-noise-qualification-v3.json'),qualified_rows={x['manifest']['path']:x['qualified_consumer_rows'] for x in joins}),indent=2))
