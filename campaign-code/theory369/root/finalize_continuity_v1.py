"""Append root-reviewed attempts and freeze the complete successor."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]


def read(p):
    return json.loads((R/p).read_bytes())


def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())


def freeze(p,x,compact=False):
    opts=dict(ensure_ascii=False,sort_keys=True,allow_nan=False)
    opts.update(dict(separators=(',',':')) if compact else dict(indent=2))
    b=(json.dumps(x,**opts)+'\n').encode()
    f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
    if f.exists():assert f.read_bytes()==b,p
    else:f.write_bytes(b)
    return pin(p)


scope=read('campaign-code/theory369/execution-scope-v1.json')
coverage_path='campaign-code/theory369/root/complete-receiver-coverage-v1.json'
coverage=read(coverage_path)
ledger=R/'discovery-frontier/commitments-v1.jsonl'
raw=ledger.read_bytes()
events=[json.loads(line) for line in raw.splitlines()]
assert len(events)==899, 'Run once against the preserved opening ledger'
assert sha256(raw[:scope['opening_prefix']['bytes']]).hexdigest()==scope['opening_prefix']['sha256']
library=read('atlas-deltas/theory369/reviewed-frontier-manifest-v3.json')
records=[r for entry in library['libraries'] for r in read(entry['records']['path'])['records']]
assert len(records)==62
byparent={q['commitment_id']:[] for q in scope['questions']}
for i,r in enumerate(coverage['rows']):byparent[r['commitment_id']].append((i,r))
new=[dict(schema='ResearchCommitmentEvent-v1',automatic_promotions=0,
    sequence=900,event='change',scope_id=scope['scope_id'],
    reason='Actual full-group and signed finite UCP Gamma producers, normal-state entropy interfaces, CM11/Grassmann corrections, real-DAG retained metrics, integral power/bar/Lie and source-specific hostiles change watched receiver inputs.',
    evidence=[pin(coverage_path),pin('theory369-scoped-math-publication-v3.json')],
    changes=dict(lines=sorted({line for q in scope['questions'] for line in q['lines']}),
                 inputs=['Theory369-root-adjudicated-receiver-results'],
                 commitment_ids=sorted(byparent)))]
adjudication=[]
for q in scope['questions']:
    cid=q['commitment_id'];passes=byparent[cid]
    assert passes,cid
    local=[r for r in records if cid in r['parents']]
    evidence=[dict(**pin(coverage_path),json_pointer=f'/rows/{i}') for i,_ in passes]
    # Check_ref validates artifact bytes; JSON pointers identify the mathematical pass.
    evidence.append(pin('campaign-code/theory369/review/continuity/advisory-v1.json'))
    next_action=dict(original_next_action_retained=q['next_action'],
        individual_next_probes=[dict(facet_id=r['facet_id'],probe=r['next_probe']) for _,r in passes],
        new_local_producers_and_missing_operands=[dict(id=r['id'],completed_local=r['statement'],
            pending_native_or_target=r['remaining_operand'],guards=r['guards']) for r in local],
        continuation_rule='Every unfinished original facet remains mandatory; use completed local results as inputs and retain the three append-only corrections.')
    result=dict(original_question_still_pending=q['question'],
        individual_substantive_passes=len(passes),
        receiver_feedback=[dict(facet_id=r['facet_id'],result=r['receiver_local_result']) for _,r in passes],
        local_admitted_ids=[r['id'] for r in local],
        all_native_and_original_completion_claims_bounded=True)
    event=dict(schema='ResearchCommitmentEvent-v1',sequence=900+len(new),event='attempt',commitment_id=cid,
        scope_id=scope['scope_id'],question_addressed=q['question'],outcome='partial',
        result=result,evidence=evidence,next_action=next_action,
        atlas_disposition=dict(status='published' if local else 'candidate',
            records=[r['id'] for r in local],complete_guarded_feedback=pin(coverage_path)),
        changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',
        revisit_triggers=dict(watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],
            additional='A supplied original target map, changed guard or cross-line producer reopens the exact pending facet.'),
        original_completion_test=q['completion_test'],full_parent_closed=False,
        automatic_promotions=0)
    new.append(event)
    adjudication.append(dict(commitment_id=cid,question=q['question'],
        completion_test=q['completion_test'],result=result,next_action=next_action,
        evidence=evidence,status='pending',full_original_parent_closed=False))
assert len(new)==64 and new[-1]['sequence']==963
append=b''.join((json.dumps(e,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode() for e in new)
freeze('campaign-code/theory369/root/ledger-append-proposal-v1.json',dict(
    original_prefix=pin('discovery-frontier/commitments-v1.jsonl'),events=new))
ledger.write_bytes(raw+append)
assert ledger.read_bytes().startswith(raw)
freeze('theory369-commitment-adjudication-v1.json',dict(
    schema='Theory369CommitmentAdjudication-v1',adjudicated_by='root',
    rows=adjudication,all63_original_parents_pending=True,broad_parent_closures=0,
    scientific_records=44,pending_question_records=18,new_native_ports=0,
    complete_coverage=pin(coverage_path),automatic_promotions=0))

draft=read('campaign-code/theory369/review/continuity/successor-draft-v1.json')
draft.update(scope_id='after-theory369-complete-scope-v1',opening_event_count=963,
    opening_prefix=dict(bytes=len(raw+append),sha256=sha256(raw+append).hexdigest()),
    parent_scope=pin('campaign-code/theory369/execution-scope-v1.json'),
    current_manual=pin('theory369-search-manual-v6.md'),
    current_search_configuration=pin('theory369-search-current-v6.json'),
    root_finalization_pending=False,successor_opened=False,
    campaign_index=370,execution_status='complete successor frozen; execute after actual clean Theory369 closure',
    actual_theory369_complete_receiver_review=pin(coverage_path),
    actual_theory369_root_commitment_adjudication=pin('theory369-commitment-adjudication-v1.json'),
    current_accepted_discovery_backlog=pin('theory369-discovery-backlog-v3.json'))
draft['clean_campaign_baseline']='Requires actual committed clean Theory369 synthesis; supplied by Theory370 opening evidence.'
draft['clean_successor_baseline_commit']=None
draft['complete_successor_freeze_pending']=False
draft['actual_theory369_successor_freeze']=dict(adjudicated_by='root',
    draft_origin=pin('campaign-code/theory369/review/continuity/successor-draft-v1.json'),
    draft_fields_retained_as_historical=True,root_finalization_pending=False,
    actual_ledger_count=963,actual_ledger_prefix=draft['opening_prefix'],
    independent_draft_conservation=pin('campaign-code/theory369/review/continuity/successor-conservation-receipt-v1.json'))
draft['historical_theory369_primary_frontier']=draft['primary_frontier']
draft['historical_theory369_priority_order']=draft['priority_order']
draft['primary_frontier']='Extend the actual Theory369 producers: CM11 Hodge-group and all-power divisor compilation; all seven full-chart cubic Hensel trees; signed rank7 normal CP/state correspondence; presentation-aware real derivative-DAG metric/law/RDIC; quantitative normal-state entropy and Gamma/Mellin interfaces. Full95 naturality, higher integral relations, Fold/EML histories, Work2, and every original parent/facet remain compulsory connected research.'
draft['priority_order']=[
    'Compute the CM11 translated-sign rank and actual Hodge torus, build divisor kernels spanning all-power Hodge invariants, then test saturated good-prime stabilizers; no standing-target inference.',
    'Continue ALL seven outside-directrix seeds in full nine-variable Grassmann charts through higher and ramified lifting, retaining the exact old fixed-cell bounds.',
    'Build actual normal CP comparison maps for the signed rank7 twirl and original/fullG Gamma receivers; reject finite-group quotient as a normal von Neumann map without proof.',
    'Turn real derivative-DAG graphs and presentation metrics into actual measures, states and response comparisons; preserve branch, retained-choice and normalizer guards.',
    'Develop unbounded entropy uniform-integrability/error interfaces, Gamma density/score/Mellin and event laws; finite sums and products have distinct transforms.',
    'Advance full95 path/pinch/naturality/higher-integral/group and initialized Fold/EML observers, sharp nonuniform Work2 and every carried facet using the new producers; all290 receive substantive passes.']
for q in draft['questions']:
    row=next(r for r in adjudication if r['commitment_id']==q['commitment_id'])
    q['root_theory369_next_action']=row['next_action']
    q['root_theory369_result']=row['result']
    q['actual_theory369_receiver_passes']=row['evidence']
successor=freeze('planning/after-theory369/scope-v1.json',draft,compact=True)
executed=dict(scope)
executed['execution_status']='executed complete original scope; local written results and prospective target probes distinguished'
executed['closure_evidence']=dict(
    prospective_search=[pin('campaign-code/theory369/root/metadata/receipt.json'),
        pin('campaign-code/theory369/root/installed-qualification-v5/receipt.json'),
        pin('campaign-code/theory369/root/installed-manual-v6/receipt.json')],
    source_mechanisms=[pin('campaign-code/theory369/analytic/coverage-addendum/individual-source-action-feedback-v1.json'),
        pin('campaign-code/theory369/integral-history/coverage-addendum/accepted-source-action-addendum-v1.json'),
        pin('campaign-code/theory369/geometry/coverage-addendum/individual-coverage-feedback-v1.json'),
        pin('campaign-code/theory369/review/continuity/advisory-v1.json')],
    atlas_publication=[pin('theory369-scoped-math-publication-v3.json'),
        pin(coverage_path),pin('campaign-code/theory369/root/installed-qualification-v5/receipt.json')],
    successor_scope=[successor])
freeze('campaign-code/theory369/executed-scope-v1.json',executed,compact=True)
freeze('campaign-code/theory369/root/continuity-conservation-v1.json',dict(
    status='PASS',original_ledger_prefix_preserved=True,opening_events=899,
    actual_appended_change=1,actual_appended_attempts=63,closing_events=963,
    operative_original_bindings=1035,original_facets=228,
    successor=successor,broader_parents_pending=63,automatic_promotions=0))
print(json.dumps(dict(status='APPENDED',events=963,successor=successor)))
