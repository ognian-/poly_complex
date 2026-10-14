"""Preserve legacy residual fields while adding explicit current operands."""
from pathlib import Path
import importlib.util
import copy

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('tv_history_proposal_v1', HERE / 'prepare_proposal_v1.py')
v1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)


def main():
    v2path = v1.REL + '/historical-TV-qualification-adoption-proposal-v2.json'
    v2 = v1.read(v2path)
    prior = v1.read(v1.OLD)
    by_id = {q['record_id']: q for q in prior['qualifications']}
    extra_pin = v1.pin(v1.REL + '/semantic-review-v3-serialization-addendum.md')
    rows = []
    for q in v2['qualifications']:
        if q['record_id'] in v2['replacement_record_ids']:
            old = by_id[q['record_id']]
            replacement = copy.deepcopy(old)
            replacement.update(
                current_statement=q['current_statement'],
                current_guards=copy.deepcopy(q['current_guards']),
                evidence=copy.deepcopy(q['evidence']) + [extra_pin],
                current_remaining_operand=q['retained_residual'],
                current_next_exact_test=q['current_next_exact_test'],
                current_qualification_precedence=q['qualification_precedence'],
                current_qualification_revision_reason=q['qualification_revision_reason'],
                previous_qualification=copy.deepcopy(old),
                previous_qualification_sha256=v1.digest(old),
                prior_qualification_ref=copy.deepcopy(q['previous_qualification_ref']),
                literal_residual_replacement=copy.deepcopy(q['literal_residual_replacement']),
                new_proof_credit=0,
                root_adjudicated=False, adjudicated_by=None,
                advisory_root_adoption_required=True,
                historical_authority_and_completion_flags_unchanged=True,
                next_exact_test_projection_requires_backend_support=True,
                current_remaining_operand_projection_requires_backend_support=True,
            )
            assert replacement['retained_residual'] == old['retained_residual']
            for key, value in old.items():
                if key not in ['current_statement', 'current_guards', 'evidence',
                               'previous_qualification', 'previous_qualification_sha256',
                               'root_adjudicated', 'adjudicated_by']:
                    assert replacement[key] == value, key
            rows.append(replacement)
        else:
            addition = copy.deepcopy(q)
            addition['evidence'].append(extra_pin)
            rows.append(addition)
    result = copy.deepcopy(v2)
    result.update(
        schema='Theory410HistoricalTVQualificationAdoptionProposal-v3',
        frozen_v2_proposal=v1.pin(v2path),
        qualifications=rows,
        source_and_independent_review=v2['source_and_independent_review'] + [extra_pin],
        implementation=v1.pin(v1.REL + '/prepare_proposal_v3.py'),
        backend_requirement='Validate current_remaining_operand and current_next_exact_test as nonempty strings. Explicit current_remaining_operand takes priority over legacy retained_residual. Preserve historical_remaining_operand and historical_next_exact_test and all authority/status/completion fields.',
        current_remaining_operand_record_ids=list(v2['replacement_record_ids']),
        serializer_linkage_requirement='Preserve all legacy mathematical fields; recognize previous_qualification and previous_qualification_sha256 as immediate-predecessor version links. Existing prefix/identity/authority checks remain mandatory after root admission.',
        advisory_flag_note='Top-level root_adjudicated=false and adjudicated_by=null are pending. Nested old root decisions are immutable historical evidence, not admission of this proposal.')
    v1.write('historical-TV-qualification-adoption-proposal-v3.json', result)
    print('Advisory v3: legacy residuals exact; six explicit current_remaining_operand fields; 18 changes and 38 prospective IDs.')


if __name__ == '__main__':
    main()
