#!/usr/bin/env python3
"""In-memory tests of the actual v2 admission's blind/rebase branch only."""
import copy
import json
import opening_v2 as h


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
        original_exposure_commit=earlier, artifacts=[])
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
    rows = []
    saved = h.scope_inputs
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
    return dict(schema='CampaignOpeningConditionedRebaseImplementerChecks-v1', status='PASS',
        implementation=h.pin(h.SELF), checker=h.pin(h.OWN+'rebase_controls_v1.py'),
        scope='Actual v2 blind admission branch with explicitly synthetic in-memory non-blind dependencies; never an admission.',
        cases=rows, actual_root_opening_test=False, independent_review=False,
        mathematical_execution_credit=0, paper_to_execution_credit=0, automatic_promotions=0)


if __name__ == '__main__':
    print(json.dumps(h.write(h.OWN+'rebase-controls-v1.json', run()), indent=2))
