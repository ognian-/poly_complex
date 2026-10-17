#!/usr/bin/env python3
"""In-memory tests of the actual v3 admission's blind/rebase branch only."""
import copy
import json
import opening_v3 as h


def run():
    commit, earlier = '1' * 40, '2' * 40
    p = lambda name: dict(path=name, bytes=0, sha256='0' * 64)
    old = dict(counts=h.CFG['expected_counts'])
    a = dict(schema='CampaignOpeningAdmission-v1', root_adjudicated=True,
        adjudicated_by='root', automatic_promotions=0, implementation=h.pin(h.SELF),
        configuration=h.pin(h.CONFIG), successor=p(h.CFG['source_scope']),
        all_complete_successor_obligations_admitted=True, mandatory_addenda_complete=True,
        predecessor_clean_push_verified=True, goal_complete=False,
        authorized_campaigns=h.CFG['authorized_campaigns'], completed_campaigns=[428],
        complete_counts=old['counts'], completed_scoped_operands=110,
        predecessor_pointer=p('SYNTHETIC-frozen-pointer'), dependency_epoch='frozen-preopening-predecessor-pointer',
        baseline_commit=commit)
    for key in ['clean_closure', 'baseline_observation', 'blind_admission', 'prospective_contract',
                'helper_review', 'active_goal', 'projection_coverage']:
        a[key] = p(key)
    original = dict(repository_commit=earlier, client_count=4, corpus_read_before_freeze=False,
                    automatic_promotions=0, artifacts=[])
    rebase = dict(freeze_kind='conditioned-dependency-rebase', root_adjudicated=True,
        adjudicated_by='root', this_is_not_a_new_blind_pass=True, original_blind_history_preserved=True,
        corpus_read_before_rebase=False, repository_commit=commit, client_count=4, automatic_promotions=0,
        original_blind_manifest=p('original'), original_blind_advisory=p('advisory'),
        original_exposure_commit=earlier, dependency_comparison=p('comparison'), artifacts=[p('comparison')])
    objects = dict(admission=a, baseline_observation=dict(baseline_commit=commit,
        complete_scope=a['successor'], clean_before_campaign_opening=True, HEAD_upstream_live_remote_equal=True),
        active_goal=dict(root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
            authorized_campaigns=h.CFG['authorized_campaigns'], tool_goal=dict(status='active'), completed_campaigns=[428]),
        blind_admission=dict(root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
            campaign=429, four_clients=True, corpus_may_now_be_read=True, manifest=p('manifest'), advisory=p('advisory')),
        manifest=rebase, original=original)
    class ReachedReview(Exception):
        pass
    class Fixture:
        def __init__(self, values): self.values = values
        def read(self, path): return copy.deepcopy(self.values[path])
        def checked(self, pin):
            if pin['path'] == 'helper_review': raise ReachedReview()
            return self.read(pin['path'])
        def observe(self, pin): pass
        def finish(self): pass
    rows = []
    saved = h.scope_inputs
    saved_pointer = h.validate_frozen_pointer
    h.validate_frozen_pointer = lambda admission: None
    h.scope_inputs = lambda store, pin: (old, {}, [])
    try:
        cases = [
            ('honest rebase from earlier commit', {}, {}, True),
            ('original commit mismatch', dict(original_exposure_commit='3' * 40), {}, False),
            ('claims new blind pass', dict(this_is_not_a_new_blind_pass=False), {}, False),
            ('unadmitted envelope', dict(root_adjudicated=False), {}, False),
            ('corpus read before rebase', dict(corpus_read_before_rebase=True), {}, False),
            ('corpus read before original freeze', {}, dict(corpus_read_before_freeze=True), False),
            ('wrong final baseline', dict(repository_commit=earlier), {}, False),
            ('changed original advisory', dict(original_blind_advisory=p('other')), {}, False),
            ('empty rebase artifacts', dict(artifacts=[]), {}, False),
            ('missing dependency comparison', dict(dependency_comparison=None), {}, False),
            ('unlisted dependency comparison', dict(dependency_comparison=p('other')), {}, False),
        ]
        for label, delta, original_delta, expected in cases:
            values = copy.deepcopy(objects)
            values['manifest'].update(delta); values['original'].update(original_delta)
            try:
                h.admission(Fixture(values), 'admission')
            except ReachedReview:
                passed, reason = True, 'Passed actual blind branch; stopped before independent review.'
            except ValueError as exc:
                passed, reason = False, str(exc)
            else:
                raise AssertionError('Synthetic fixture escaped its bounded branch')
            h.require(passed == expected, 'Wrong branch result: ' + label)
            rows.append(dict(case=label, accepted_blind_branch=passed, expected=expected, reason=reason))
    finally:
        h.scope_inputs = saved
        h.validate_frozen_pointer = saved_pointer
    pointer_rows = []
    # Existing428 frozen bytes let the same configured predicate exercise a real
    # regular-file positive without creating429 root-owned opening evidence.
    campaign = h.CFG['campaign']
    try:
        h.CFG['campaign'] = 428
        good = dict(predecessor_pointer=h.pin('campaign-code/theory428/root/preopening-frontier-pointer-v1.json'),
                    dependency_epoch='frozen-preopening-predecessor-pointer')
        h.validate_frozen_pointer(good)
        pointer_rows.append(dict(case='existing canonical regular frozen pointer under configured428 fixture', accepted=True))
    finally:
        h.CFG['campaign'] = campaign
    for label, path in [('literal live alias', 'research-frontier-current.json'),
                        ('absolute live alias', str(h.ROOT/'research-frontier-current.json')),
                        ('wrong root-owned regular file', 'campaign-code/theory429/root/campaign-plan-v1.md')]:
        try:
            h.validate_frozen_pointer(dict(predecessor_pointer=p(path), dependency_epoch='frozen-preopening-predecessor-pointer'))
        except ValueError as exc:
            pointer_rows.append(dict(case=label, accepted=False, reason=str(exc)))
        else:
            raise AssertionError('Invalid frozen pointer accepted: '+label)
    saved_store = h.Store
    try:
        h.Store = lambda: Fixture(objects)
        event = h.opening_event(a, dict(opening_event_count=4835, carried_commitment_ids=['example']),
                               dict(example=dict(lines=['example'])))
        h.require('conditioned dependency rebasing' in event['reason'] and 'fresh blind freeze' not in event['reason'],
                  'Conditioned rebase event claims fresh blindness')
        reason_rebased = event['reason']
        direct_objects = copy.deepcopy(objects)
        direct_objects['manifest'] = dict(original, repository_commit=commit)
        h.Store = lambda: Fixture(direct_objects)
        direct_event = h.opening_event(a, dict(opening_event_count=4835, carried_commitment_ids=['example']),
                                      dict(example=dict(lines=['example'])))
        h.require('fresh blind freeze' in direct_event['reason'] and 'conditioned dependency rebasing' not in direct_event['reason'],
                  'Direct blind event incorrectly labeled rebase')
    finally:
        h.Store = saved_store
    return dict(schema='CampaignOpeningConditionedRebaseImplementerChecks-v1', status='PASS',
        implementation=h.pin(h.SELF), checker=h.pin(h.OWN+'targeted_controls_v3.py'),
        scope='Actual v2 blind admission branch with explicitly synthetic in-memory non-blind dependencies; never an admission.',
        cases=rows, pointer_controls=pointer_rows, event_chronology=dict(conditioned=reason_rebased,direct=direct_event['reason']),
        actual_root_opening_test=False, independent_review=False,
        mathematical_execution_credit=0, paper_to_execution_credit=0, automatic_promotions=0)


if __name__ == '__main__':
    print(json.dumps(h.write(h.OWN+'targeted-controls-v3.json', run()), indent=2))
