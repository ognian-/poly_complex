"""Bounded hostile tests of the completion audit, without claiming 402 closure.

All repository interactions are mocked except path confinement checks and a
read-only check of already closed historical campaigns. Fixtures never supply
fake current 402 publication files. Run with -B to suppress bytecode writes.
"""
import copy
import importlib.util
import json
from pathlib import Path
import sys
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent / 'audit_four_campaign_completion_v1.py'
if len(sys.argv) > 1:
    TARGET = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location('audit_target', TARGET)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
observations = []


def check(name, action, expected_reject):
    try:
        action()
        rejected, detail = False, 'accepted'
    except (ValueError, KeyError, TypeError, OSError) as e:
        rejected, detail = True, str(e)
    observations.append(dict(name=name, expected_reject=expected_reject,
                             rejected=rejected, passed=rejected == expected_reject,
                             detail=detail))


rows = [dict(campaign=c, records=75, library=l, scoped_library=l-245,
             services=s, new_services=n, local_closures=closures,
             parents=63, contexts=5307, tests=75,
             native_rules=427, native_interfaces=439,
             union_rules=430, union_interfaces=440,
             new_native_rules=0, new_native_interfaces=0,
             training_ESS=0, paper_effort='1/4')
        for c,l,s,n,closures in zip([399,400,401,402],
                                    [1729,1804,1879,1954],
                                    [205,210,212,213], [5,5,2,1], [0,0,29,3])]
continuity = dict(new_whole_binding_closures=3, independent_binding_experiment_claims=0)
portfolio = dict(active_contexts=5125, bindings=2256, completed_contexts=182,
                 completed_inputs=128, facets=549, historical_contexts=5307,
                 parents=63, total_tests=75, literal_source_actions=46,
                 supplemental_sources=40)
discovery = dict(groups=305, consumer_pairs=1663)
source = dict(literal=46, supplemental=40, consumer_pairs=255)


def counts(changed=None):
    rr, cc, pp, dd, ss = map(copy.deepcopy, (rows, continuity, portfolio, discovery, source))
    if changed:
        changed(rr, cc, pp, dd, ss)
    return audit.assert_counts(rr, cc, pp, dd, ss)


check('pure expected numerical fixture, no campaign-completion claim', counts, False)
for name, mutation in [
    ('drop campaign', lambda r,c,p,d,s: r.pop()),
    ('out-of-order campaigns', lambda r,c,p,d,s: r.reverse()),
    ('wrong source consumer total', lambda r,c,p,d,s: s.update(consumer_pairs=252)),
    ('wrong discovery consumer total', lambda r,c,p,d,s: d.update(consumer_pairs=1662)),
    ('lost pending binding', lambda r,c,p,d,s: p.update(bindings=2255)),
    ('wrong completed contexts', lambda r,c,p,d,s: p.update(completed_contexts=183)),
    ('native promotion', lambda r,c,p,d,s: r[3].update(new_native_rules=1)),
    ('training authority', lambda r,c,p,d,s: r[3].update(training_ESS=1)),
    ('paper budget too small', lambda r,c,p,d,s: r[3].update(paper_effort='249/1000')),
    ('boolean masquerades as zero native count', lambda r,c,p,d,s: r[3].update(new_native_rules=False)),
]:
    check(name, lambda m=mutation: counts(m), True)

repo = audit.Repo()
for name in ('../outside.json', '/tmp/outside.json', 'safe/../../outside.json', ''):
    check('unsafe path ' + repr(name), lambda p=name: repo.path(p), True)
check('contained evidence path', lambda: repo.path('theory401-validation-v1.json'), False)
check('integer promotion zero required', lambda: audit.zero({'automatic_promotions':False}, 'fixture'), True)

before, after = '1'*40, '2'*40
receipt = audit.HERE + 'hypothetical-prior-observation.json'
current = dict(schema='Theory399402CompletionAudit-v1',
               status='PASS-CLEAN-COMPLETION-OBSERVED',
               campaigns=[dict(campaign=c, documentary_commit=before if c==402 else '3'*40,
                               evidence={'dummy':c}) for c in [399,400,401,402]],
               totals={'dummy':1}, evidence={'dummy':2},
               observed_clean_commit=after,
               remote=dict(head=after, upstream_head=after, remote_head=after),
               current_campaign_readiness=dict(head=after, upstream_head=after,
                                                remote_head=after, status='PASS',
                                                campaign=402, clean_tree=True,
                                                campaign_scope_achieved=True,
                                                goal_complete=False,
                                                eligible_for_tool_goal_completion=False),
               successor_campaign=403, successor_opened=False,
               goal_scope_achieved=True, goal_complete=False,
               eligible_for_tool_goal_completion=False,
               root_must_check_live_goal_before_completion=True,
               automatic_promotions=0, repository_writes=0,
               tool_goal_mutations=0, mathematical_replays=0)
original = copy.deepcopy(current)
original['observed_clean_commit'] = before
original['remote'] = dict(head=before, upstream_head=before, remote_head=before)
original['current_campaign_readiness'].update(head=before, upstream_head=before,
                                              remote_head=before)


class DocumentaryMock:
    def __init__(self, old, changes=None, present_before=False):
        self.old, self.changes, self.present_before = old, changes or [receipt], present_before
    def pin(self, p):
        return dict(path=p, bytes=1, sha256='0'*64)
    def read(self, p):
        return self.old
    def ancestor(self, a, b):
        return a == before and b == after
    def git(self, *args, **kwargs):
        if args[:2] == ('diff', '--name-only'):
            return '\n'.join(self.changes)
        if args[:2] == ('diff', '--name-status'):
            result = ''.join(('M' if self.present_before else 'A') + '\0' + p + '\0'
                             for p in self.changes)
            return result.encode() if kwargs.get('raw') else result
        if args[0] == 'ls-tree':
            result = (receipt + '\0') if self.present_before else ''
            return result.encode() if kwargs.get('raw') else result
        if args[0] == 'cat-file':
            if self.present_before:
                return 'exists'
            raise ValueError('absent at old observation')
        raise AssertionError('Unexpected mocked git command: ' + repr(args))


def documentary(mutate=None, changes=None, present_before=False):
    old = copy.deepcopy(original)
    if mutate:
        mutate(old)
    with patch.object(audit, 'collect', return_value=copy.deepcopy(current)):
        return audit.verify_documentary(DocumentaryMock(old, changes, present_before), receipt)


check('documentary protocol positive mock, no real closure claim', documentary, False)
for name, mutate in [
    ('prior has no campaigns', lambda o:o.update(campaigns=[])),
    ('prior has only three campaigns', lambda o:o.update(campaigns=o['campaigns'][:3])),
    ('prior goal scope unachieved', lambda o:o.update(goal_scope_achieved=False)),
    ('prior remote did not equal head', lambda o:o['remote'].update(remote_head='4'*40)),
    ('prior readiness names another head', lambda o:o['current_campaign_readiness'].update(head='4'*40)),
    ('prior authorizes automatic promotions', lambda o:o.update(automatic_promotions=1)),
    ('prior reports tool mutations', lambda o:o.update(tool_goal_mutations=1)),
    ('prior writes is boolean false', lambda o:o.update(repository_writes=False)),
    ('prior already eligible for goal completion', lambda o:o.update(eligible_for_tool_goal_completion=True)),
]:
    check(name, lambda m=mutate: documentary(m), True)
check('unrelated later change', lambda:documentary(changes=[receipt,'unrelated.json']), True)
check('same observed commit', lambda:documentary(lambda o:o.update(observed_clean_commit=after)), True)
check('receipt existed at prior commit', lambda:documentary(present_before=True), True)

historical=[]
goal=repo.read(audit.GOAL)
head=repo.git('rev-parse','HEAD')
for c in [399,400,401]:
    out=audit.campaign(repo,c,goal['objective'],head)
    historical.append({k:out[k]for k in ['campaign','baseline','synthesis_commit','documentary_commit','records','library','services','local_closures']})

print(json.dumps(dict(schema='Theory399402CompletionHelperHostileReview-v1',
                     target=str(TARGET.relative_to(repo.root)),
                     observations=observations,
                     accepted_hostile_fixtures=[x['name']for x in observations if not x['passed']],
                     historical_schema_checks=historical,
                     current_402_completion_tested=False,
                     full_audit_success_claimed=False,
                     root_mutations=0, automatic_promotions=0),indent=2,sort_keys=True))
