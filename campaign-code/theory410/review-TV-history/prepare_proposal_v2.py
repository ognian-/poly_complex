"""Append six versioned prior-qualification replacements to the advisory proposal."""
from pathlib import Path
import importlib.util
import copy
import json

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('tv_history_proposal_v1', HERE / 'prepare_proposal_v1.py')
v1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)


def main():
    prior = v1.read(v1.OLD)
    first_path = v1.REL + '/historical-TV-qualification-proposal-v1.json'
    first = v1.read(first_path)
    selected = set(first['inherited_stale_TV_residuals_outside_frozen_packet'])
    revisions = []
    dispositions = []
    addendum = v1.pin(v1.REL + '/semantic-review-v2-addendum.md')
    for q in prior['qualifications']:
        if q['record_id'] not in selected:
            continue
        manifest = q['historical_record_manifest']['path']
        historical = next(r for r in v1.read(manifest)['records'] if r['id'] == q['record_id'])
        assert v1.digest(historical) == q['historical_record_sha256']
        old_text, new_text = v1.REPLACEMENTS[408]
        assert q['retained_residual'].count(old_text) == 1
        assert not any('density/score/TV' in g for g in q['current_guards'])
        previous_ref = dict(manifest=v1.pin(v1.OLD), record_id=q['record_id'],
                            qualification_sha256=v1.digest(q))
        revised = dict(
            record_id=q['record_id'],
            historical_record_manifest=copy.deepcopy(q['historical_record_manifest']),
            historical_record_sha256=q['historical_record_sha256'],
            historical_statement=q['historical_statement'],
            historical_guards=copy.deepcopy(q['historical_guards']),
            historical_remaining_operand=historical.get('remaining_operand'),
            historical_next_exact_test=historical.get('next_exact_test'),
            previous_qualification_ref=previous_ref,
            previous_qualification_sha256=v1.digest(q),
            previous_current_statement=q['current_statement'],
            previous_current_guards=copy.deepcopy(q['current_guards']),
            previous_retained_residual=q['retained_residual'],
            current_statement=q['current_statement'] + ' ' + v1.TV_STATEMENT,
            current_guards=copy.deepcopy(q['current_guards']) + v1.TV_GUARDS + [v1.PRECEDENCE],
            retained_residual=q['retained_residual'].replace(old_text, new_text) + ' ' + v1.EXTRA_RESIDUAL,
            current_next_exact_test=v1.NEXT,
            qualification_precedence=q['qualification_precedence'] + ' ' + v1.PRECEDENCE,
            qualification_revision_reason='Recover completed original-GEM and bounded selected-GEM TV while preserving the prior compact-observer quantifier, fixed-window instability, finite-Fox-H and all other receiver qualifications.',
            evidence=copy.deepcopy(q['evidence']) + copy.deepcopy(first['source_and_independent_review']) + [v1.pin(v1.OLD), addendum],
            root_adjudicated=False, adjudicated_by=None, automatic_promotions=0,
            native_execution=False, new_proof_credit=0,
            authority='Advisory versioned current qualification; old written theorem and old root decisions retain their own provenance.',
            historical_authority_and_completion_flags_unchanged=True,
            literal_residual_replacement=dict(old=old_text, new=new_text),
            changed_current_fields=['statement', 'guards', 'remaining_operand', 'next_exact_test'],
            next_exact_test_projection_requires_backend_support=True,
        )
        revisions.append(revised)
        dispositions.append(dict(
            record_id=q['record_id'], previous_qualification_ref=previous_ref,
            historical_record_manifest=q['historical_record_manifest'],
            historical_record_sha256=q['historical_record_sha256'],
            disposition='propose-versioned-current-qualification-replacement',
            proof_scope='Original k=1,r=2 GEM Gamma-mixture truncations and their actual incomplete-Gamma selection for every a>0, with original normal heat hypotheses if channel transport is requested.',
            replaced_predicate=old_text,
            retained_scope='All prior compact-observer K-and-epsilon, fixed-window, original Fox-H, general(k,r), selected effectivity, density/score/Mellin, physical/state/clock and retained native arithmetic qualifications.',
            reason='The prior current residual names generic original-law TV as pending even though Theory365 proves that exact scoped predicate. This is separate from any changed Gamma-SUM or finite digital-output comparison.',
            root_adjudicated=False, automatic_promotions=0))
    assert len(revisions) == 6
    v1.write('supplemental-six-dispositions-v2.json', dict(
        schema='Theory410HistoricalTVSixPriorQualificationDispositions-v2',
        frozen_44_dispositions=v1.pin(v1.REL + '/candidate-dispositions-v1.json'),
        previous_qualifications=v1.pin(v1.OLD), dispositions=dispositions,
        root_adjudicated=False, automatic_promotions=0))
    additions = copy.deepcopy(first['qualifications'])
    for q in additions:
        q['evidence'].append(addendum)
    proposal = dict(
        schema='Theory410HistoricalTVQualificationAdoptionProposal-v2',
        status='ADVISORY-ROOT-ADJUDICATION-PENDING',
        baseline_commit=first['baseline_commit'],
        prior_qualifications=v1.pin(v1.OLD),
        prior_qualification_hashes=copy.deepcopy(first['prior_qualification_hashes']),
        frozen_v1_proposal=v1.pin(first_path),
        frozen_44_dispositions=v1.pin(v1.REL + '/candidate-dispositions-v1.json'),
        supplemental_six_dispositions=v1.pin(v1.REL + '/supplemental-six-dispositions-v2.json'),
        prior_qualification_count=26, revised_qualified_record_count=6,
        new_qualified_record_count=12, unchanged_prior_current_count=20,
        prospective_total_qualified_ids=38, proposed_current_changes=18,
        qualifications=revisions + additions,
        replacement_record_ids=[q['record_id'] for q in revisions],
        new_record_ids=[q['record_id'] for q in additions],
        adoption_rule='Root reviews all 18 rows, replaces the six old current entries by record_id, retains the other 20 exact current rows, and appends the 12 new IDs. Never append duplicate IDs. Preserve the prior 26-row manifest unchanged.',
        backend_requirement='Validate explicit current_next_exact_test as a nonempty string; project it while preserving historical_next_exact_test and all authority/status/completion fields.',
        source_and_independent_review=copy.deepcopy(first['source_and_independent_review']) + [addendum],
        implementation=v1.pin(v1.REL + '/prepare_proposal_v2.py'),
        historical_files_modified=False, prior_qualification_file_modified=False,
        root_adjudicated=False, adjudicated_by=None, automatic_promotions=0,
        native_execution=False, new_proof_credit=0)
    assert len({q['record_id'] for q in proposal['qualifications']}) == 18
    v1.write('historical-TV-qualification-adoption-proposal-v2.json', proposal)
    print('Advisory v2: 6 versioned replacements + 12 new IDs; 20 prior current rows exact; 38 prospective current IDs.')


if __name__ == '__main__':
    main()
