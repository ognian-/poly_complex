"""Read-only aggregate audit; writes only advisory files in review-batch."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess

R=Path(__file__).resolve().parents[3]
O=R/'campaign-code/theory413/review-batch'
pins={}
def read(p):
    b=(R/p).read_bytes()
    pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
    return json.loads(b)
def checked(ref):
    data=read(ref['path'])
    assert pins[ref['path']]=={k:ref[k]for k in ('path','bytes','sha256')},ref['path']
    return data
def textpin(p):
    b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
    return b.decode()
def freeze(name,j):
    b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    p=O/name
    assert not p.exists()or p.read_bytes()==b
    p.write_bytes(b)

publications={c:read(f'theory{c}-scoped-math-publication-v1.json')for c in range(409,414)}
snapshots=[]
for c,p in publications.items():
    manifest=checked(p['search_library'])
    totals=[]
    for entry in manifest['libraries']:
        library=checked(entry['records'])
        totals.extend(library['records'])
    assert len(totals)==len({r['id']for r in totals})==p['cumulative_reviewed_records']
    registry=checked(p['checked_service_registry'])
    assert len(registry['services'])==p['total_checked_services']
    portfolio=read(f'campaign-code/theory{c}/root/successor-test-portfolio-v1.json')
    discovery=checked(portfolio['new_discovery_handoff'])
    sources=checked(portfolio['source_followups'])
    consumers=checked(portfolio['source_consumer_probes'])
    questions=discovery['questions']
    pairs=sum(len(q['tests'])for q in questions)
    assert len({q['id']for q in questions})==len(questions)
    source_count=len(sources['source_actions'])+len(sources['additional_source_followups'])
    counts=portfolio['counts']
    snapshots.append(dict(after_campaign=c,reviewed_records=len(totals),scoped=p['cumulative_scoped'],
        historical_question_records=p['cumulative_pending'],checked_services=len(registry['services']),
        source_identities=source_count,source_consumer_pairs=len(consumers['rows']),
        discovery_groups=len(questions),discovery_consumer_pairs=pairs,
        pending_bindings=counts['bindings'],completed_inputs=counts['completed_inputs'],
        pending_facets=counts['facets'],open_parents=counts['parents'],
        active_contexts=counts['active_contexts'],completed_contexts=counts['completed_contexts'],
        historical_contexts=counts['historical_contexts'],successor_test_count=counts['total_tests'],
        successor_campaign=portfolio['successor_campaign'],successor_opened=portfolio['successor_opened'],
        publication=pins[f'theory{c}-scoped-math-publication-v1.json'],
        successor_portfolio=pins[f'campaign-code/theory{c}/root/successor-test-portfolio-v1.json']))

expected=[(2575,241,123,432,568,2920),(2664,244,129,489,607,3164),
          (2753,248,132,539,647,3340),(2842,251,135,599,690,3559),
          (2931,255,140,647,731,3798)]
for s,e in zip(snapshots,expected):
    assert tuple(s[k]for k in ('reviewed_records','checked_services','source_identities','source_consumer_pairs','discovery_groups','discovery_consumer_pairs'))==e

campaigns=[]
transitions=[]
previous_baseline=None
for c in range(410,414):
    D=f'campaign-code/theory{c}/'
    capture=read(D+'publication-engineering/opening-capture-advisory-v1.json')
    contract=read(D+'root/publication-contract-v1.json')
    effort=read(D+'root/paper-execution-effort-v1.json')
    checked(contract['mathematical_adjudication']) if contract['mathematical_adjudication']['path'].endswith('.json') else textpin(contract['mathematical_adjudication']['path'])
    assert pins[contract['mathematical_adjudication']['path']]==contract['mathematical_adjudication']
    works=read(f'theory{c}-work-evidence-manifest-v1.json')
    assert len(works['works'])==contract['work_count']==20
    for ref in works['works']:
        textpin(ref['path'])
        assert pins[ref['path']]=={k:ref[k]for k in ('path','bytes','sha256')}
    protected,total=Fraction(effort['protected_implementation_units']),Fraction(effort['total_substantive_units'])
    assert protected/total==Fraction(effort['protected_fraction'])>=Fraction(1,4)
    halo=read(f'halo-deltas/theory{c}/manifest.json')
    assert halo['hard_gates']==15 and halo['hard_gates_closed']==0
    assert contract['record_count']==89 and contract['new_native_rules']==contract['new_native_interfaces']==0
    assert publications[c]['cumulative_reviewed_records']-publications[c-1]['cumulative_reviewed_records']==89
    p=dict(campaign=c,baseline_commit=capture['repository_commit'],record_count=89,work_count=20,
           checked_service_additions=contract['new_checked_services'],protected_effort=str(protected),
           substantive_effort=str(total),protected_fraction=str(protected/total),
           native_additions=0,automatic_promotions=0,benchmark_hard_gates=15,benchmark_gate_closures=0,
           requested_campaign_count=capture['requested_campaign_count'],publication=pins[f'theory{c}-scoped-math-publication-v1.json'],
           contract=pins[D+'root/publication-contract-v1.json'],paper_effort=pins[D+'root/paper-execution-effort-v1.json'])
    assert capture['requested_campaign_count']==4 and capture['campaign_index']==c-409
    if c<413:
        actual=read(D+'actual-clean-closure-v1.json')
        validation=checked(actual['validation']);checked(actual['closure'])
        assert validation['status']=='PASS-WITH-EXPLICIT-GUARDS' and actual['clean_tree']is True
        assert validation['baseline_commit']==capture['repository_commit']
        assert validation['all_individual_artifacts_under100MB']is True
        assert validation['requested_campaign_count']==4 and validation['training_ESS']==0
        successor_capture=read(f'campaign-code/theory{c+1}/publication-engineering/opening-capture-advisory-v1.json')
        observation=checked(successor_capture['predecessor_clean_baseline_observation'])
        assert observation['clean_at_campaign_baseline_inspection']is True
        assert observation['repository_commit']==observation['upstream_head']==observation['live_remote_head']==successor_capture['repository_commit']
        assert successor_capture['actual_predecessor_closure']==pins[D+'actual-clean-closure-v1.json']
        p.update(status='CLOSED-AND-PUSHED-AS-OBSERVED-BY-SUCCESSOR',validation=actual['validation'],
                 actual_clean_observation=pins[D+'actual-clean-closure-v1.json'],
                 completed_documentary_commit=successor_capture['repository_commit'],
                 documentary_clean_remote_observation=successor_capture['predecessor_clean_baseline_observation'])
        textpin(f'theory{c}-synthesis-v1.md')
    else:
        p.update(status='PUBLISHED-RESEARCH-FINAL-CLOSURE-PENDING',validation=None,actual_clean_observation=None,
                 final_commit=None,final_upstream_head=None,final_live_remote_head=None)
    if previous_baseline:
        test=subprocess.run(['git','merge-base','--is-ancestor',previous_baseline,capture['repository_commit']],cwd=R,capture_output=True,text=True)
        assert test.returncode==0,test.stderr
        transitions.append(dict(from_baseline=previous_baseline,to_baseline=capture['repository_commit'],
                                git_ancestry_checked=True,successor=c))
    previous_baseline=capture['repository_commit']
    campaigns.append(p)

admission=read('campaign-code/theory413/root/binding-completion-admission-v1.json')
assert len(admission['completed_bindings'])==12 and admission['new_mathematical_proof_credit']==admission['new_execution_credit']==0
assert admission['full_parent_closed']is False
checked(admission['independent_review'])
read('campaign-code/theory413/root/recovered-input-consumer-associations-v1.json')
read('campaign-code/theory413/review-continuity/seal-v1.json')
read('campaign-code/theory413/review-assembly/no-write-preview-v1.json')
read('campaign-code/theory413/root/publication-decisions-v1.json')
new=sum(c['record_count']for c in campaigns);services=sum(c['checked_service_additions']for c in campaigns)
protected=sum(Fraction(c['protected_effort'])for c in campaigns);total=sum(Fraction(c['substantive_effort'])for c in campaigns)
assert(new,services,sum(c['work_count']for c in campaigns),protected,total)==(356,14,80,620,2002)
assert snapshots[-1]['pending_bindings']==2287 and snapshots[-1]['completed_inputs']==143 and snapshots[-1]['pending_facets']==560
assert all(s['open_parents']==63 and s['historical_contexts']==5353 for s in snapshots)
assert snapshots[-1]['successor_campaign']==414 and snapshots[-1]['successor_opened']is False
out=dict(schema='Theory410Through413BatchReviewAdvisory-v1',status='PASS-PUBLISHED-EVIDENCE-AGGREGATE-FINAL-CLOSURE-PENDING',
    root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,goal_marked_complete=False,
    requested_campaigns=[410,411,412,413],baseline_commit=campaigns[0]['baseline_commit'],
    campaigns=campaigns,baseline_transitions=transitions,snapshots=snapshots,
    aggregate=dict(new_reviewed_scoped_records=356,new_checked_services=14,new_work_records=80,
        atlas_from=2575,atlas_to=2931,services_from=241,services_to=255,
        source_identities_from=123,source_identities_to=140,source_consumer_pairs_from=432,source_consumer_pairs_to=647,
        discovery_groups_from=568,discovery_groups_to=731,discovery_consumer_pairs_from=2920,discovery_consumer_pairs_to=3798,
        recovered_historical_literal_bindings=12,new_proof_or_execution_credit_for_recovery=0,
        open_broad_parents=63,open_benchmark_hard_gates=15,total_protected_effort=str(protected),
        total_substantive_effort=str(total),protected_fraction=str(protected/total)),
    interpretation_guards=['Records, work files and consumer pairs are not independent mathematical discoveries or experiments.',
        'The17 source identity increase distinguishes new identities from additional uses of old papers; aggregate discovery growth also contains historical identity recovery.',
        'Fixed-target Hodge and cycle constructions do not imply general algebraicity or a solution of the Hodge conjecture.',
        'Checked services are separately callable, with declared receiver/domain guards. Native composition additions and automatic promotions remain zero.',
        'The12 exact predicate recoveries restore Theory365 proofs as completed inputs; all broader parents remain open.',
        'Fresh trajectory evaluation supplied deterministic checks and bounded holdouts, not training evidence or learned gain; ESS remains zero.',
        'This audit reads frozen manifests and receipts, never pins live search-current.json or mutable global frontier pointers.'],
    final_linkage_required=dict(status='UNRESOLVED-ROOT-FINALIZER-ONLY',expected_paths=['theory413-validation-v1.json','theory413-closure-v1.json','campaign-code/theory413/actual-clean-closure-v1.json'],
        required_observations=['Final413 public and official closure/successor checks pass.','Final enclosing synthesis/documentary commits are pushed.','Final HEAD, upstream and live remote commit agree with clean worktree.','Every individual artifact is below100000000bytes.','Complete89-test414 successor remains unopened.'],
        final_commit=None,final_clean_receipt=None,no_fifth_campaign_authorized=True),
    verified_inputs=[pins[k]for k in sorted(pins)],substantive_new_research_credit=0,administrative_effort_not_added=True)
freeze('batch-audit-advisory-v1.json',out)
print(json.dumps(dict(status=out['status'],verified_inputs=len(pins),aggregate=out['aggregate']),indent=2))
