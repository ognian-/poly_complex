"""Freeze this advisory review; verify input pins without changing root authority."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
SRC=Path('campaign-code/theory385/root/prismatic')
PREFIX=Path('campaign-code/theory385/review-prismatic')
def pin(path):
    path=Path(path)
    data=(ROOT/path).read_bytes()
    return dict(path=str(path),bytes=len(data),sha256=sha256(data).hexdigest())
def put(name,data):
    (OUT/name).write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
checked={}
def verify_tree(obj):
    if isinstance(obj,dict):
        if {'path','sha256','bytes'} <= set(obj):
            actual=pin(obj['path'])
            assert all(actual[k]==obj[k] for k in actual),(obj,actual)
            checked[obj['path']]=actual
        for value in obj.values():verify_tree(value)
    elif isinstance(obj,list):
        for value in obj:verify_tree(value)

seal=pin(SRC/'complete-candidate-seal-v1.json')
assert seal['sha256']=='edd1e89f1a6648dea946f143ee1684f58d6f95adc9d53aca78c9a088dcd1e44f'
for name in ['complete-candidate-seal-v1.json','primary-seal-v1.json',
             'transport-supplement-seal-v1.json','sources/source-read-manifest-v1.json',
             'candidate-service-v2.json']:
    verify_tree(json.loads((ROOT/SRC/name).read_text()))
record_path=Path('campaign-code/theory385/root/candidate-records-v1.json')
inputs=json.loads((ROOT/record_path).read_text())
verify_tree(inputs)
put('input-pin-verification-v1.json',dict(schema='Theory385PrismaticReviewInputPins-v1',
    status='PASS',baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    complete_seal=seal,verified_files=list(checked.values()),automatic_promotions=0))

sources=dict(schema='Theory385PrismaticReviewSourceInspection-v1',automatic_promotions=0,
    pinned_official_sources=[dict(**pin(SRC/'sources/scholze-condensed-2026.pdf'),
       url='https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf',
       inspected=['Theorem 2.2 and exact evaluation proof','Proposition 5.7','Theorem 5.8','Theorem 6.2 and relative solid tensor boundary']),
       dict(**pin('campaign-code/theory373/geometry/milne-JVs-2021.pdf'),
       url='https://www.jmilne.org/math/xnotes/JVs.pdf',
       inspected=['Theorem 6.6','Lemmas 6.7-6.8','Remark 6.10(d): W^r and W^(g-r)','Summary 6.11'])],
    pinned_source_excerpts=dict(**pin(SRC/'sources/primary-web-excerpts-v1.txt'),
        inspected=['Milne Tate Theorem 2.1 and Corollary 2.3', 'Local-field/Lubin-Tate conventions']),
    official_urls_reopened=['https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf',
       'https://www.jmilne.org/math/xnotes/JVs.pdf','https://www.jmilne.org/math/articles/2007e.pdf',
       'https://kskedlaya.org/cft/sec_lubin-tate.html'],
    incidental_non_evidence_fetches=['https://www.jmilne.org/math/articles/2007c.pdf',
       'https://kskedlaya.org/cft/sec_local_galois.html (not found)'],
    mirror_read_only=dict(**pin('../poly-assist/sources/arxiv/2609.36089v1/source/inverse_limits_note.tex'),
       inspected_lines=['63-75','131-170'],conclusion='Different index shapes and transition hypotheses; no solid tensor theorem transferred.'),
    source_proximity_promotion=False,mirror_modified=False)
put('source-inspection-v1.json',sources)

records=[dict(id='t385-CM-full-GQ3-normalizer-descent',decision='QUALIFY',admissible=True,
    authority='Independently reconstructed written arithmetic descent using the retained actual CM geometric model and its comparison; finite trace-dual controls separately checked.',
    qualification='Retain the actual cyclotomic-fixed coset lift, Tate basis and period. Replace any reading of faithful extension as faithfully flat by injectivity on finite-free matrix entries and etale spanning. Continuity comes from actual geometric descent.',
    reviewed_statement='For full G_Q3, the actual Tate normalizer can be normalized so a_tau=r+i, r^2=-2, r=1 mod 3, Norm(a_tau)=-1 and rho_T(tau)^2=-Id. Cohomological h_g=conjugate(a_g)^-1 gives G_g=diag((g(t)/t)h_g,phi((g(t)/t)h_g))g, the actual integral semilinear descent, with f_r G_g=q_g^r G_g f_r.',
    retained_residual='Numerical periods and arbitrary Galois-element execution; full filtered/solid Witt comparison; original CM11 receiver bridge. No finite-order Galois lift or H1 arrow inferred.',
    currentguards=['C=C3 with actual continuous G_Q3 action','Coefficient conjugation occurs once','Cohomology is the inverse trace-dual character','Divided target transport retains q_g^r','W(Cflat) is not faithfully flat over Ainf']),
dict(id='t385-CM-reduced-solid-Roos-comparison',decision='QUALIFY',admissible=True,
    authority='Independently reconstructed written mathematics in solid modules over actual valuation-topology R; infinite nonvanishing uses inherited separability and new retained recursion, not finite extrapolation.',
    qualification='Underline(m) annihilates Q_top as a sheaf by a uniform compact-family bound. Its filtered principal-ideal resolution is genuinely solid; derived colimit supplies an alternative tensor proof. The receiver is reduced R, not an unspecified analytic Ainf ring.',
    reviewed_statement='The actual reduced CM inclusion tower has a solid Roos source K_top with H0=principal rank-two R module and H1=Q_top. Solid residue tensor has H0=k^2,H1=Q_top and no other cohomology; Q_top(*) is nonzero in each row for C3. The derived limit of finitely residue-specialized stages is zero. A retained dense-enumeration exclusion recursion constructs an infinite defect class.',
    retained_residual='Construct full Witt layers, analytic Ainf module and compatible Galois action, and compare with the full geometric/original compiler receiver. Determine defect dimensions/topology if required; no discrete-Q identification is made.',
    currentguards=['Valuation topology on R and ideals','Module and derived tensor category explicitly Solid_R','Uniform compact-family bound, not only point values','Finite attained alpha and cofinally strict thresholds','Infinite witness retains enumeration and exact valuation choices','Finite monomial service is separately callable only']),
dict(id='t385-CM11-higher-cycle-projector-and-specialization-jump',decision='QUALIFY',admissible=True,
    authority='Independently reconstructed rational Frobenius/exterior and cyclotomic arithmetic, actual cycle cup-pairing argument, and exact-source Tate divisor interpretation.',
    qualification='Retain the corrected Milne W^(g-r) reference. Rational Tate/divisor classes use l different from 3; crystalline slopes use rational crystalline coefficients. Rational companion arithmetic does not provide an integral geometric marking.',
    reviewed_statement='For actual CM11 at 3, exterior-square characteristic polynomial is (X^5-243)^5(X^10-90X^5+59049)^2. NS ranks are 5 over F3 and 25 over F243. The liftable rank-five characteristic-zero NS span has sigma3 fixed rank one, so the special quotient has four new F3 directions and twenty F243 directions. Actual Abel-Jacobi curve/elliptic-point and E/theta correspondences satisfy N^2=5N; N/5 is a rank-one H2 polarization projector with sharp denominator five and Z3-integral action.',
    retained_residual='Explicit individual special-divisor equations, integral saturation and lifting tests; integral geometric markings and compiler interfaces; higher correspondences beyond the polarization line. H1 and primitive Hodge producer debt persist.',
    currentguards=['The two rank-five divisor spaces differ','Fixed characteristic-zero variety; changing the lift is not excluded','Tate theorem provides algebraicity but no equations','Denominator-five sharpness is for the retained projector','No theta^4/24 division in Chow groups','H2 polarization line only'],
    new_review_deductions=['The quotient fixed rank over F_(3^n) is 4 if 5 does not divide n and 20 if it does, by its four regular C5 summands.'])]
for record in records:
    record.update(formal_verification=False,native_composable=False,native_ports=0,
                  broader_parent_closed=False,automatic_promotions=0,
                  watched_facets=['t369-nonsplit-finite-filtered-minor-specialization','t371-finite-DVR-to-actual-prismatic-tower'])

effort=dict(schema='Theory385PrismaticReviewEffort-v1',
    unit='Retrospective relative substantive effort estimates, not measured wall time',
    substantive_units=8.0,protected_paper_to_execution_units=3.0,protected_fraction=0.375,
    substantive_breakdown={'solid_category_and_derived_tensor_reconstruction':2.25,
        'arithmetic_and_geometric_written_reconstruction':1.5,'exact_source_inspection':1.25,
        'independent_trace_dual_and_CM_arithmetic_implementation':1.75,
        'independent_finite_coset_service_reconstruction_and_guard_execution':1.25},
    protected_breakdown={'trace_dual_and_CM_arithmetic_implementation':1.75,
        'finite_coset_receiver_implementation_and_execution':1.25},
    implementation_classes={'native_composition':0,'separately_callable_finite_checker_reviewed':1,
        'written_mathematical_families_reviewed':3},
    excluded=['Packaging','Seal hashing','Publication','Bookkeeping'],automatic_promotions=0)
put('effort-v1.json',effort)
contract=json.loads((ROOT/SRC/'candidate-service-v2.json').read_text())
review=dict(schema='Theory385PrismaticIndependentReview-v1',automatic_promotions=0,
    records=records,mathematical_family_count=3,extra_independent_families_from_receipts=0,
    input_complete_seal=seal,input_records=pin(record_path),
    primary_files_modified=False,root_authority_mutated=False,root_adjudication_required=True,
    new_review_corollaries_require_root_adjudication=True,
    service_review=dict(id=contract['id'],decision='ADMIT-AS-CHECKED-INSTANCE',
        contract=contract,contract_pin=pin(SRC/'candidate-service-v2.json'),native_ports=0,
        independent_parameter_cases=48,direct_adapter_cli_calls=12,
        candidate_dispatcher_execution_tested=True,public_dispatcher_admission_tested=False,
        public_unadmitted_cli_guard_tested=True,
        qualification='Finite characteristic-three monomial prefix only. Full public CLI correctly rejects the candidate under predecessor config; root must test the admitted public CLI after admission. No forged admission was created.'),
    watched_crossline_residual_updates=[dict(facet=x,
        producer_changes=['Actual full G_Q3 descent after retained choices','Actual reduced Solid_R Roos defect','Actual polarization H2 cycle bridge and rational special-divisor quotient'],
        retained=['Full filtered Witt/analytic Ainf comparison','Original receiver operand and compiler interface','H1 obstruction and primitive higher-cycle supply'],full_parent_closed=False)
        for x in ['t369-nonsplit-finite-filtered-minor-specialization','t371-finite-DVR-to-actual-prismatic-tower']],
    coverage_scope='Exactly three new root producers; not the full campaign commitment corpus.',
    proof=pin(PREFIX/'fullmathreview.md'),
    independent_checks=[pin(PREFIX/'independent-arithmetic-v1.json'),pin(PREFIX/'service-checks-v1.json'),pin(PREFIX/'input-pin-verification-v1.json')],
    source_inspection=pin(PREFIX/'source-inspection-v1.json'),effort=pin(PREFIX/'effort-v1.json'))
put('review-v1.json',review)
files=[pin(p.relative_to(ROOT)) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v1.json']
put('seal-v1.json',dict(schema='Theory385PrismaticIndependentReviewSeal-v1',
    authority='Advisory independent reconstruction; root adjudication remains required',
    automatic_promotions=0,input_complete_seal=seal,files=files))
print(json.dumps(dict(status='PASS',verified_input_files=len(checked),sealed_review_files=len(files),
    review=pin(PREFIX/'review-v1.json'),seal=pin(PREFIX/'seal-v1.json')),sort_keys=True))
