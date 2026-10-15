#!/usr/bin/env python3
"""Independent bounded aggregate audit; no mathematical replay or global writes.

Requires actual final campaign outputs. Each invocation writes a new numbered
receipt. The final clean observation necessarily precedes this audit's own
uncommitted artifacts; root must commit/push the audit and observe clean state.
"""
from pathlib import Path
from fractions import Fraction
import argparse
import collections
import datetime
import gzip
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[2]
D = Path(__file__).resolve().parent
PINS, REFS, CHECKS = {}, {}, []


def pin(path):
    path = str(path)
    p = ROOT / path
    if path not in PINS:
        b = p.read_bytes()
        PINS[path] = dict(path=path, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
    return PINS[path]


def read(path):
    pin(path)
    with (gzip.open if str(path).endswith('.gz') else open)(ROOT / path, 'rt') as f:
        return json.load(f)


def references(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and 'sha256' in value:
            REFS[(value['path'], value['sha256'], value.get('bytes'))] = value
        for v in value.values(): references(v)
    elif isinstance(value, list):
        for v in value: references(v)


def check(name, value, detail=None):
    CHECKS.append(dict(name=name, passed=bool(value), detail=detail))


def git(*args):
    p = subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True)
    return dict(exit_code=p.returncode, stdout=p.stdout.strip(), stderr=p.stderr.strip())


def pairs(v): return {tuple(x) for x in v}
def discovery_pairs(v): return {(x['id'], t) for x in v for t in x['tests']}
def source_pairs(v): return {(x['source_kind'], str(x['source_id']), x['consumer_test_ordinal']) for x in v}
def binding_map(v): return {(x['commitment_id'], x['facet_id']): x for x in v}


parser = argparse.ArgumentParser()
parser.add_argument('--version', type=int, required=True)
args = parser.parse_args()
out = D / f'aggregate-evidence-v{args.version}.json'
if out.exists(): raise SystemExit('Never overwrite frozen audit evidence.')

result = dict(schema='Theory414To417IndependentFinalAggregateAudit-v1',
              observed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
              authority='bounded independent documentary, continuity and mathematical synthesis review',
              automatic_promotions=0, mathematical_tests_replayed=False,
              source_mirror_accessed=False, four_campaign_goal_closed_by_auditor=False,
              root_final_clean_commit_push_required=True, campaigns={},
              head=git('rev-parse', 'HEAD'),
              live_remote=git('ls-remote', 'origin', 'refs/heads/audit-4-continuation'))
for p in ('AGENTS.md', 'research-continuity-protocol.md', 'benchmark-halo-protocol.md',
          'corpus-observatory.md', 'atlas-trajectory-synthesis-protocol.md',
          'mechanism-discovery-protocol.md',
          'campaign-code/batch414-417-audit/interim-evidence-v1.json',
          'campaign-code/batch414-417-audit/interim-advisory-v1.md'):
    pin(p)

previous = None
for n, version in ((413, 1), (414, 3), (415, 3), (416, 2), (417, 3)):
    base = f'campaign-code/theory{n}/root'
    a = read(f'campaign-code/theory{n}/review-continuity/advisory-packet-v{version}.json')
    questions = read(a['new_discovery_handoff']['path'])['questions']
    sources = read(a['source_followups']['path'])
    sr = read(a['source_consumer_probes']['path'])['rows']
    br = binding_map(read(a['complete_binding_supplement']['path'])['rows'])
    op = read(f'{base}/operative-successor-view-v1.json')
    state = dict(questions=questions, sources=sources, source_rows=sr, bindings=br, operative=op)
    if n == 413:
        previous = state
        continue
    inputs = read(f'{base}/input-versions-v1.json')
    opening = read(f'{base}/execution-scope-v1.json')
    successor = read(f'planning/after-theory{n}/scope-v1.json')
    selected = read(inputs['inputs']['selected_records']['path'])['records']
    effort = read(f'{base}/paper-execution-effort-v1.json')
    conservation = read(f'{base}/continuity-conservation-v1.json')
    validation = read(f'theory{n}-validation-v1.json')
    closure = read(f'theory{n}-closure-v1.json')
    clean = read(f'campaign-code/theory{n}/actual-clean-closure-v1.json')
    public = read(f'{base}/public-validation/review-v1.json')
    halo = read(f'{base}/conditioned-halo-v1.json')
    oc = read(f'{base}/official-closure-check-v1.json')
    os = read(f'{base}/official-successor-check-v1.json')
    oldop = previous['operative']
    oldpending, nowpending = pairs(oldop['operative_pairs']), pairs(op['operative_pairs'])
    oldcomplete, nowcomplete = pairs(oldop['completed_local_pairs']), pairs(op['completed_local_pairs'])
    oldids = {x['id'] for x in previous['questions']}
    nowids = {x['id'] for x in questions}
    changes = []
    for key in sorted(set(previous['bindings']) & set(br)):
        for field in ('original_question','original_completion_test','original_parent_question',
                      'original_parent_completion_test','all_context_indices'):
            if previous['bindings'][key].get(field) != br[key].get(field):
                changes.append(dict(binding=list(key), field=field))
    inherited_literal = sources['source_actions'] == previous['sources']['source_actions']
    oldsupp = previous['sources']['additional_source_followups']
    inherited_supp = sources['additional_source_followups'][:len(oldsupp)] == oldsupp
    lost_discovery = discovery_pairs(previous['questions']) - discovery_pairs(questions)
    lost_source = source_pairs(previous['source_rows']) - source_pairs(sr)
    total = sum(Fraction(str(x['total'])) for x in effort['rows'])
    protected = sum(Fraction(str(x['protected'])) for x in effort['rows'])
    operative_unit = effort['unit']
    if n == 417:
        unit_q = read(f'{base}/paper-execution-effort-unit-qualification-v1.json')
        references(unit_q)
        operative_unit = unit_q['operative_unit']
        check('417: operative effort unit qualification preserves arithmetic',
              Fraction(unit_q['total_substantive_minutes']) == total
              and Fraction(unit_q['protected_implementation_minutes']) == protected
              and unit_q['mathematics_and_arithmetic_unchanged'] is True)
        fresh = sources['additional_source_followups'][len(oldsupp):]
        check('417: seven exact followups include both surprise sources without new-body credit',
              len(fresh) == 7 and {'2111.12985v3','2603.26321v2'} <= {x['id'] for x in fresh}
              and all(x['new_paper_body_credit']==0 for x in fresh))
    subsequent_equal = None
    if n < 417:
        nxt = read(f'campaign-code/theory{n+1}/root/execution-scope-v1.json')
        subsequent_equal = successor['complete_current_inputs'] == nxt['complete_current_inputs']
        check(f'{n}: exact successor current inputs consumed by next opening', subsequent_equal)
    check(f'{n}: historical binding pairs preserved', pairs(oldop['all_historical_pairs']) == pairs(op['all_historical_pairs']))
    check(f'{n}: completions monotone and no silent pending loss', oldcomplete <= nowcomplete and oldpending-nowpending == nowcomplete-oldcomplete)
    check(f'{n}: inherited literal questions and context indices unchanged', not changes, changes)
    check(f'{n}: all discovery identities and consumer pairs preserved', oldids <= nowids and not lost_discovery)
    check(f'{n}: source literal/prefix and consumer pairs preserved', inherited_literal and inherited_supp and not lost_source)
    check(f'{n}: 89 written rows remain nonnative', len(selected)==89 and not any(x['native_composable'] for x in selected))
    check(f'{n}: no selected automatic promotion', {x['automatic_promotions'] for x in selected}=={0})
    check(f'{n}: protected effort arithmetic and quarter threshold', protected/total==Fraction(effort['protected_fraction']) and protected*4>=total)
    check(f'{n}: actual validation and public checks pass', validation['status'].startswith('PASS') and public['status']=='PASS')
    check(f'{n}: official closure/successor checks pass', oc['status']=='PASS' and os['status']=='PASS')
    check(f'{n}: actual clean observation exists', clean['clean_tree'] is True and clean['status_porcelain']=='')
    check(f'{n}: synthesis commit is ancestor of current head', git('merge-base','--is-ancestor',clean['synthesis_commit'],'HEAD')['exit_code']==0)
    remote_tip = result['live_remote']['stdout'].split()[0]
    phase_commits = closure['semantic_phase_commits']
    check(f'{n}: every declared phase commit is in live remote ancestry',
          all(git('merge-base','--is-ancestor',c,remote_tip)['exit_code']==0 for c in phase_commits))
    documentary = git('log','-1','--diff-filter=A','--format=%H','--',f'campaign-code/theory{n}/actual-clean-closure-v1.json')['stdout'].splitlines()
    check(f'{n}: documentary clean receipt committed after synthesis and present remotely',
          len(documentary)==1 and git('merge-base','--is-ancestor',clean['synthesis_commit'],documentary[0])['exit_code']==0
          and git('merge-base','--is-ancestor',documentary[0],remote_tip)['exit_code']==0)
    clients = list(halo['clients']) if isinstance(halo['clients'], dict) else [x['client_id'] for x in halo['clients']]
    check(f'{n}: four clients with all broad gates open', len(clients)==4 and halo['hard_gates']==15 and halo['hard_gates_closed']==0)
    check(f'{n}: trajectory training ESS is zero', validation['training_ESS']==0)
    for doc in (a, inputs, effort, conservation, validation, closure, clean, public,
                opening['complete_current_inputs'], successor['complete_current_inputs']):
        references(doc)
    for path in (f'theory{n}-synthesis-v1.md', f'{base}/mathematical-adjudication-v'+('3' if n==415 else '1')+'.md',
                 f'next-campaign-after-theory{n}-v1.md'):
        pin(path)
    result['campaigns'][str(n)] = dict(
        baseline=opening['actual_clean_baseline_commit'],
        literal_counts=dict(pending=len(nowpending),completed=len(nowcomplete),historical=len(pairs(op['all_historical_pairs']))),
        new_completed_pairs=sorted(nowcomplete-oldcomplete), literal_field_changes=changes,
        discovery_counts=dict(identities=len(nowids),consumers=len(discovery_pairs(questions))),
        source_counts=dict(identities=len(sources['source_actions'])+len(sources['additional_source_followups']),consumers=len(source_pairs(sr))),
        no_lost_discovery_consumers=not lost_discovery, no_lost_source_consumers=not lost_source,
        exact_source_literal_array=inherited_literal,exact_source_supplemental_prefix=inherited_supp,
        successor_current_inputs_equal_next_opening=subsequent_equal,
        successor_counts=successor[f'actual_theory{n}_successor_freeze'],
        selected_authorities=dict(collections.Counter(x['authority_class'] for x in selected)),
        effort=dict(protected=str(protected),total=str(total),fraction=str(protected/total),
                    historical_receipt_unit=effort['unit'], operative_unit=operative_unit, cross_campaign_units_not_added=True,
                    measured_time_claimed=False),
        public_counts={k:validation.get(k) for k in ('current_library','current_scoped','current_pending','checked_services_total',
             'new_checked_services','new_native_rules','new_native_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union',
             'symbolic_trajectory_traces','canonical_trajectory_states','actual_policy_checker_calls','training_ESS')},
        public_check_counts={k:(len(public[k]) if isinstance(public.get(k),list) else public.get(k)) for k in ('literal_fenced_commands','manual_commands','checked_invocations','native_invocations')},
        phase_commits=phase_commits, documentary_clean_receipt_commit=documentary,
        clients=clients, hard_gates_closed=halo['hard_gates_closed'], clean_observation=pin(f'campaign-code/theory{n}/actual-clean-closure-v1.json'))
    previous = state

# Failure-triggered normalization repair is essential current authority, not
# an unchanged replay. Inspect exact selected endpoints and qualification rows.
npt = read('campaign-code/theory417/review-analytic/historical-normalized-npt-receipt-v1.json')
npt417 = read('campaign-code/theory417/review-analytic/independent-quantum-receipt-v2.json')
q = read('campaign-code/theory417/review-runtime/historical-npt-qualification-proposals-v2.json')
expected_ids = {f't{n}-analytic-{i}' for n in (414,415,416) for i in (9,45)}
check('six historical NPT qualification rows name exact 414-416 IDs', {r['record_id'] for r in q['qualifications']}==expected_ids)
check('retained normalized historical endpoints positive trace one', all(r['trace_one_exact'] and r['positive_blocks_exact'] and r['raw_mass']=='7200061/7200000' for r in npt['endpoints']))
check('417 all three normalized fixed directions retained', len(npt417['NPT_independent_quotient_checks'])==3 and all(r['normalized_trace_one_exact'] and r['negative_partial_transpose'] for r in npt417['NPT_independent_quotient_checks']))
references(q)
result['normalization_correction'] = dict(
    raw_trace='7200061/7200000', historical_endpoint_count=len(npt['endpoints']),
    historical_qualification_ids=sorted(expected_ids),
    final_normalized_quotient=npt417['NPT_independent_quotient_checks'][-1]['quotient'],
    exact_scope='Selected retained414--416 endpoints and three417 fixed-direction steps only.',
    open='Normalized-objective full1457 gradient, stationarity/global optimality, unreviewed411--413 and exploratory paths.',
    current_public_qualification_verification='See actual417 public validation and its pinned six old-ID query outputs.')
for p in ('campaign-code/theory417/root/marking/mathematical-derivations-v1.md',
          'campaign-code/theory417/root/marking/product312-proof-addendum-v1.md',
          'campaign-code/theory417/review-analytic/independent_quantum_v2.py',
          'campaign-code/theory417/review-analytic/trace-origin-receipt-v1.json',
          'campaign-code/theory417/root/binding-completion-admission-v1.json',
          'campaign-code/theory417/review-continuity/literal-final-semantic-review-v1.json',
          'campaign-code/theory417/root/native-composition-admission-v1.json',
          'campaign-code/theory417/root/paper-execution-effort-unit-qualification-v1.json',
          'campaign-code/theory417/root/native-composition/component_v1.py'):
    pin(p)

successor = read('planning/after-theory417/scope-v1.json')
check('418 remains unopened', successor['successor_opened'] is False)
check('all 63 broad parents remain in successor', len(successor['carried_commitment_ids'])==63)
result['successor'] = dict(campaign=successor.get('campaign'),successor_campaign=successor.get('successor_campaign'),
    successor_opened=successor['successor_opened'],execution_status=successor.get('execution_status'),
    carried_parents=len(successor['carried_commitment_ids']),complete_current_inputs=successor['complete_current_inputs'])

reference_results=[]
for (path,sha,size),ref in sorted(REFS.items(),key=lambda x:repr(x[0])):
    if path.startswith('/') or '..' in Path(path).parts:
        reference_results.append(dict(path=path,status='not-read-outside-canonical-repository',expected_sha256=sha))
        continue
    try:
        p=pin(path); valid=p['sha256']==sha and (size is None or p['bytes']==size)
    except FileNotFoundError:
        valid=False
    reference_results.append(dict(path=path,expected_sha256=sha,expected_bytes=size,status='match' if valid else 'mismatch-or-missing'))
check('all enumerated canonical repository pin references match', all(r['status']!='mismatch-or-missing' for r in reference_results),
      [r for r in reference_results if r['status']=='mismatch-or-missing'])
result['reference_checks']=reference_results
result['reference_status_counts']=dict(collections.Counter(r['status'] for r in reference_results))
result['checks']=CHECKS
result['failed_checks']=[r for r in CHECKS if not r['passed']]
result['status']='PASS_WITH_STATED_AUDIT_LIMITS' if not result['failed_checks'] else 'ISSUES_REQUIRE_REVIEW'
result['pins']=[PINS[k] for k in sorted(PINS)]
result['head_at_end']=git('rev-parse','HEAD')
out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(dict(output=str(out.relative_to(ROOT)),status=result['status'],
    checks=len(CHECKS),failed=result['failed_checks'],reference_status_counts=result['reference_status_counts']),indent=2))
