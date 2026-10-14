"""Build bounded advisory TV qualifications; write only this review directory."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REL = str(HERE.relative_to(ROOT))
CANDIDATES = 'campaign-code/theory410/root/TV-history-audit-candidates-v1.json'
OLD = 'campaign-code/theory409/root/reviewed-record-receiver-qualifications-v1.json'


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def digest(value):
    return sha256(canonical(value)).hexdigest()


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(name, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2,
                      allow_nan=False) + '\n').encode()
    target = HERE / name
    if target.exists():
        assert target.read_bytes() == raw, 'Append-only output changed: ' + name
    else:
        target.write_bytes(raw)


TV_STATEMENT = (
    'Recovered completed Theory365 input, with no new proof credit: for the '
    'original k=1,r=2 law, alpha=u/2>0 and any 0<p<1/2, its actual GEM '
    'Gamma-mixture truncations Z_n=G M_n satisfy dTV(law Z,law Z_n)<=epsilon_n, '
    'where epsilon_n=min(1,B_(alpha,p)[alpha/(alpha+p)]^(n-1)), '
    'c_alpha=alpha^alpha exp(-alpha)/Gamma(alpha), and '
    'B_(alpha,p)=(c_alpha alpha/p)Gamma(p)Gamma(1-p)Gamma(1-2p)Gamma(1+2p). '
    'For every selection shape a>0, the actual incomplete-Gamma weight '
    'w_a(z)=P(Gamma(a,1)<=z) has normalization A=E w_a(Z)>0 and selected TV '
    'at most min(1,2epsilon_n/A), without a p<a restriction. For the actual '
    'normal-UCP heat with its verified predual norm-continuity, the cb and '
    'arbitrary-normal-ancilla normal-state norm bounds are 2epsilon_n, or '
    '4epsilon_n/A after selection. These completed written predicates do '
    'not require rediscovery.'
)

TV_GUARDS = [
    'The completed bound applies exactly to the original k=1,r=2 clock and '
    'the Theory365 original GEM truncations: independent V_j~Beta(1,alpha), '
    'X_j~Exp(1), Y_j=3/(4X_j^2), P_j=V_j product_(i<j)(1-V_i), '
    'M_n=sum_(j<=n)P_jY_j and independent G~Gamma(alpha,1), with Z_n=G M_n. '
    'Retain u>0, alpha=u/2 and 0<p<1/2. The remainder is R_n M_prime, '
    'not a false independent Beta(n,alpha) tail.',
    'Selection means the same actual bounded incomplete-Gamma weight, for '
    'every a>0, divided by its actual positive A. No p<a restriction is '
    'needed for this TV argument. A finite effective error certificate '
    'still requires a certified positive ell_n<=A_n<=A and evaluated '
    'constants; positivity alone does not provide that certificate.',
    'Normal-UCP/cb and arbitrary normal spatial ancillary bounds require '
    'the actual heat, receiver and verified predual norm-continuity of '
    'Theory365. No new geometric, state, generator, killed-process or '
    'physical-clock identification is supplied.',
    'No transfer of this TV bound to arbitrary finite independent Gamma '
    'SUMS, changed Thorin/cusp approximants, unidentified finite Poisson '
    'perpetuity truncations, or finite digital output. Countable finite-string '
    'output still has TV distance one from a diffuse target.',
    'No W1, uniform infinite-receiver entropy approximation, exact finite '
    'native law sampler, or semigroup identity for finite approximants '
    'follows. General(k,r), effective normalization, requested density/score/'
    'Mellin domains, actual retained finite/native arithmetic and every '
    'other original receiver guard remain separate.',
    'Written theorem recovery is not a new theorem, a native realization, '
    'formal proof, compound parent closure or automatic promotion.',
]

REPLACEMENTS = {
    408: (
        'Full supplied-complex-w two-tail Mellin evaluation, density/score/TV, '
        'useful native DAG/random sampling and broader infinite/multivariate '
        'representations remain.',
        'Full supplied-complex-w two-tail Mellin evaluation, requested '
        'density/score domains and error bounds, effective selected-law '
        'normalization, useful native DAG/random sampling and broader '
        'infinite/multivariate representations remain. Geometric TV for the '
        'original GEM truncations and their bounded incomplete-Gamma '
        'selection is completed Theory365 input under the exact guards '
        'of this current qualification.'
    ),
    409: (
        'Selected incomplete-Gamma law, inverse Mellin/density/score/TV and '
        'general(k,r)/infinite-multivariate Fox-H extensions remain.',
        'Selected-law effective incomplete-Gamma normalization and '
        'requested inverse Mellin/density/score domains and error bounds, '
        'plus general(k,r)/infinite-multivariate Fox-H extensions, remain. '
        'Geometric TV for the original GEM truncations and their bounded '
        'incomplete-Gamma selection is completed Theory365 input under '
        'the exact guards of this current qualification.'
    ),
}

EXTRA_RESIDUAL = (
    'For arbitrary selection shape a>0, certify a usable positive '
    'normalization lower bound and the requested density/score/Mellin '
    'domains and error bounds. Actual retained finite/native arithmetic, '
    'random-primitive and completion semantics, same-path physical-clock '
    'maps and all broader general(k,r) receiver obligations remain. A '
    'different finite approximant still needs its own TV comparison.'
)

PRECEDENCE = (
    'This appended current qualification supersedes only historical '
    'shorthand listing generic original-GEM or bounded selected-GEM TV '
    'existence as pending. It applies to statement, guards, remaining_operand '
    'and next_exact_test when those fields name that same predicate. The '
    'literal historical wording is preserved. All effective, density/score/'
    'Mellin, general(k,r), other-approximant, state/receiver, physical-clock '
    'and native obligations retain their original scope; no parent closes.'
)

NEXT = (
    'For the original GEM truncation receiver and a requested a>0, provide '
    'a certified positive ell_n<=E[w_a(Z_n)], evaluate the Theory365 '
    'epsilon_n constants with explicit error control, and propagate the '
    'selected bound 2epsilon_n/ell_n. Bind any requested density, score or '
    'Mellin evaluator to its actual domains and retained finite/native '
    'arithmetic. Preserve every other retained_residual clause and test '
    'actual random primitives and same-path physical-clock maps separately; '
    'do not treat a changed Gamma-SUM or finite digital law as Z_n.'
)

UNCHANGED = {
    0: ('different-Thorin-Gamma-SUM-approximant', 'The positive atomic Thorin approximation is an independent Gamma SUM with its own compact transform error; it is not the original GEM truncation.'),
    1: ('transform-only-insufficiency', 'Compact Laplace control alone still does not give TV or unbounded moment error; the separate GEM smoothing proof adds hypotheses unavailable to this contamination example.'),
    2: ('finite-Gamma-SUM-factorization', 'The stated Dirichlet factorization concerns a finite independent Gamma SUM; original GEM TV cannot identify that sum with the original law.'),
    3: ('different-Thorin-Gamma-SUM-approximant', 'Two negative-Mellin tails of an independent Gamma SUM do not provide the separate GEM TV receiver.'),
    4: ('different-Thorin-Gamma-SUM-approximant', 'Uniform atom-shape/tail inverse-moment control has its own original-versus-Gamma-SUM receiver and does not gain TV from GEM smoothing.'),
    5: ('different-Thorin-Gamma-SUM-approximant', 'The unmaterialized rational Gamma-SUM schedule establishes inverse-moment error only, not a GEM truncation comparison.'),
    6: ('different-Thorin-Gamma-SUM-approximant', 'The explicit 512-Gamma SUM has a whole inverse-half-moment certificate; its original-law density/TV comparison is not established by the distinct GEM theorem.'),
    7: ('different-Thorin-Gamma-SUM-approximant', 'Euler/damped-observer controls of the actual 512-Gamma law do not identify it with the GEM truncation or establish its density/TV error.'),
    8: ('different-cusp-law', 'The low-Thorin continuum plus 512 atoms is an explicitly changed law; matching a cusp and compact derivative control do not give its original-law TV comparison.'),
    9: ('different-cusp-law', 'The exact Gamma-plus-finite-Poisson construction is for the changed continuous-low-plus-512-atom law; original-versus-changed TV remains a separate obligation.'),
    10: ('different-contact-label-receiver', 'Binned contact labels and weak copy/n limits are different discrete/continuous receivers; the GEM theorem does not upgrade their convergence mode.'),
    11: ('finite-output-versus-diffuse', 'TV to a rounded pushforward is distinct from TV to the diffuse clock, which remains one for a countable finite-string output.'),
    12: ('different-cusp-law-coupling', 'The coupled original-versus-changed cusp increment has a fractional transport bound; it is not a GEM truncation and supplies no TV or continuation error.'),
    13: ('finite-output-versus-diffuse', 'The executed clipped rounded cusp output has a bound only against its specified rounded pushforward; its TV receiver cannot be replaced by the original diffuse clock.'),
    14: ('different-cusp-law-coupling', 'The 768-cell changed law and half-Holder coupling cost remain a different receiver; no TV or density implication follows.'),
    15: ('finite-Gamma-primitive-and-effectivity', 'Rational-shape Gamma primitive enclosures and success/precision budgets do not supply original GEM stochastic/native semantics or an unconditional original-law TV certificate.'),
    16: ('different-cusp-law-and-effectivity', 'Execution of 512 changed-cusp atoms with a fractional cost does not supply original-GEM TV, physical random interfaces or conditional-success normalization.'),
}


def main():
    candidates = read(CANDIDATES)['rows']
    prior = read(OLD)
    assert len(candidates) == 44 and len(prior['qualifications']) == 26
    cache = {}
    dispositions = []
    rows = []
    source_paths = [
        'campaign-code/theory365/clock-object/tv-sampling-channel-proof-v1.md',
        'campaign-code/theory365/review/math/frozen-reviewed-proofs-v1/tv-sampling-channel-proof-v1.md',
        'campaign-code/theory365/review/math/independent-reconstruction-v1.md',
        'campaign-code/theory365/review/math/advisory-packet-v2.json',
        'theory365-main-integration.md',
        'campaign-code/theory365/clock-object/selected-compact-Stein-proof-v1.md',
        'campaign-code/theory410/analytic/historical-TV-qualification-v1.json',
        'campaign-code/theory410/review-breadth/historical-TV-current-qualification-v1.json',
        REL + '/semantic-review-v1.md',
    ]
    evidence = [pin(p) for p in source_paths]
    for i, candidate in enumerate(candidates):
        manifest = candidate['manifest']
        if manifest not in cache:
            cache[manifest] = {r['id']: r for r in read(manifest)['records']}
        row = cache[manifest][candidate['id']]
        assert candidate['remaining'] == row.get('remaining_operand')
        assert candidate['next'] == row.get('next_exact_test')
        assert candidate['guards'] == row['guards']
        disposition = dict(record_id=row['id'], historical_record_manifest=pin(manifest),
                           historical_record_sha256=digest(row), root_adjudicated=False,
                           automatic_promotions=0)
        if i < 32:
            if i in UNCHANGED:
                category, reason = UNCHANGED[i]
            else:
                category = 'finite-output-versus-diffuse-and-native-arithmetic'
                reason = ('The actual finite retained-output/native arithmetic receiver '
                          'still needs its source, stream, initialization and physical-clock '
                          'maps. Countable finite output has TV distance one from a diffuse '
                          'target; diffuse GEM truncation TV cannot remove that guard.')
            disposition.update(disposition='unchanged', category=category, reason=reason)
        else:
            campaign = int(row['id'][1:4])
            assert campaign in REPLACEMENTS
            old, new = REPLACEMENTS[campaign]
            assert row['remaining_operand'].count(old) == 1
            assert row['next_exact_test'].count(old) == 1
            assert any(old in g for g in row['guards'])
            current_guards = [g.replace(old, new) for g in row['guards']]
            current_guards += TV_GUARDS + [PRECEDENCE]
            proposed = dict(
                record_id=row['id'], historical_record_manifest=pin(manifest),
                historical_record_sha256=digest(row),
                historical_statement=row['statement'], historical_guards=row['guards'],
                historical_remaining_operand=row['remaining_operand'],
                historical_next_exact_test=row['next_exact_test'],
                current_statement=row['statement'] + ' ' + TV_STATEMENT,
                current_guards=current_guards,
                retained_residual=row['remaining_operand'].replace(old, new) + ' ' + EXTRA_RESIDUAL,
                current_next_exact_test=NEXT,
                qualification_precedence=PRECEDENCE,
                evidence=evidence,
                root_adjudicated=False, adjudicated_by=None,
                automatic_promotions=0, native_execution=False,
                new_proof_credit=0,
                authority='advisory current-view proposal using a completed root-reviewed written Theory365 theorem',
                historical_authority_and_completion_flags_unchanged=True,
                changed_current_fields=['statement', 'guards', 'remaining_operand', 'next_exact_test'],
                next_exact_test_projection_requires_backend_support=True,
                literal_residual_replacement=dict(old=old, new=new),
            )
            rows.append(proposed)
            disposition.update(disposition='propose-current-qualification',
                               category='generic-original-GEM-TV-shorthand',
                               reason='The original-law residual lists generic TV as pending; the completed GEM/selection theorem applies only with its exact approximant and receiver guards. All other residual clauses persist.')
        dispositions.append(disposition)

    prior_hashes = {q['record_id']: digest(q) for q in prior['qualifications']}
    assert len(rows) == 12 and not set(prior_hashes) & {r['record_id'] for r in rows}
    inherited_stale = [q['record_id'] for q in prior['qualifications']
                       if q['record_id'].startswith('t407-analytic-') and
                       'density/score/TV' in q.get('retained_residual', '')]
    assert len(inherited_stale) == 6
    write('candidate-dispositions-v1.json', dict(
        schema='Theory410HistoricalTV44CandidateDispositions-v1',
        input=pin(CANDIDATES), status='ADVISORY-COMPLETE',
        proposed_count=12, unchanged_count=32, dispositions=dispositions,
        root_adjudicated=False, automatic_promotions=0))
    write('historical-TV-qualification-proposal-v1.json', dict(
        schema='Theory410HistoricalTVQualificationProposal-v1',
        status='ADVISORY-ROOT-ADJUDICATION-PENDING',
        baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
        prior_qualifications=pin(OLD), prior_qualification_hashes=prior_hashes,
        prior_qualification_count=26, new_qualified_record_count=12,
        prospective_total_qualified_ids=38,
        prior_qualifications_modified=False,
        historical_files_modified=False,
        frozen_candidate_packet=pin(CANDIDATES),
        dispositions=pin(REL + '/candidate-dispositions-v1.json'),
        reviewed_frontier_manifest=pin('atlas-deltas/theory409/reviewed-frontier-manifest-v1.json'),
        source_and_independent_review=evidence,
        implementation=pin(REL + '/prepare_proposal_v1.py'),
        qualifications=rows,
        inherited_stale_TV_residuals_outside_frozen_packet=inherited_stale,
        inherited_stale_residual_action='Separate append-only revision or explicitly applicable precedence required; these 26 entries remain exactly preserved by this proposal.',
        backend_next_exact_test_status='Current backend does not project current_next_exact_test; root publication must add a guarded read-only projection or retain an explicit limitation.',
        new_proof_credit=0, root_adjudicated=False, adjudicated_by=None,
        automatic_promotions=0, native_execution=False))
    print('Advisory proposal: 12 new IDs, 32 unchanged candidates, 26 prior IDs preserved; prospective total 38.')


if __name__ == '__main__':
    main()
