"""Install tested append-only events and one lossless complete successor."""
import copy
import json
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,canonical,digest,pin,read
from ledger_closure_draft_v1 import build_events,check_draft,latest_ledger
from successor_recipe_v1 import build_recipe,conservation_check,materialize

WATCH='campaign-code/theory367/postchange/continuation-v1/receipt.json'
FINAL='theory367-commitment-adjudication-v2.json'
ADDITIONS='campaign-code/theory367/continuity-prep/root-successor-additions-v1.json'
RECIPE='campaign-code/theory367/continuity-prep/complete-successor-recipe-v1.json'
SUCCESSOR='planning/after-theory367/scope-v1.json'
EXECUTED='campaign-code/theory367/executed-scope-v1.json'
DRAFT='campaign-code/theory367/continuity-prep/ledger-append-draft-v1.json'

def save(path,value):
    target=ROOT/path;target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('xb')as f:f.write(canonical(value)+b'\n')
    return pin(path)

def execute():
    raw,events=latest_ledger();assert len(events)==771
    draft=build_events(FINAL,WATCH,'theory367-publication.json',
        ['atlas','compiler','poly','object-per-dimension','Gamma','Fox-H','RDIC','Work2','fold','EML','integral-fillings','coefficient-filtration'],
        ['theory367-scientific-admissions-v1.json','theory367-source-context-manifest-v1.json',
         'theory367-operational-contract-v2.json','theory367-metadata-family-map-v1.json','theory367-discovery-candidates-v1.json'])
    assert len(draft['append_events'])==64 and draft['future_event_count']==835
    save(DRAFT,draft)
    additions=read(ADDITIONS)
    additions['scope_metadata_overrides'].update(opening_event_count=draft['future_event_count'],opening_prefix=draft['future_prefix'])
    final_additions='campaign-code/theory367/continuity-prep/root-successor-additions-ledger-pinned-v2.json'
    save(final_additions,additions)
    recipe=build_recipe(final_additions);save(RECIPE,recipe)
    conservation=conservation_check(recipe);assert conservation['status']=='PASS'and not conservation['old_fields_lost']
    successor=materialize(recipe);save(SUCCESSOR,successor)
    conservation.update(recipe=pin(RECIPE),materialized_successor=pin(SUCCESSOR))
    save('campaign-code/theory367/continuity-prep/successor-conservation-v1.json',conservation)
    closure_evidence=dict(
        prospective_search=[pin('campaign-code/theory367/scope-design/runs/prospective-v1/receipt.json'),pin(WATCH),
            pin('campaign-code/theory367/recurrent/actual-current-pool-comparison-v1.json')],
        source_mechanisms=[pin('theory367-source-context-manifest-v1.json'),pin('theory367-mechanism-contracts-v1.json'),
            pin('theory367-main-integration.md'),pin('theory367-scientific-admissions-v1.json')],
        atlas_publication=[pin('theory367-publication.json'),pin(FINAL),pin('theory367-discovery-candidates-v1.json'),
            pin('campaign-code/theory367/runtime-prep/operator-v1/final-evidence-bundle-v1.json')],
        successor_scope=[pin(SUCCESSOR)])
    recurrent=dict(
        benchmark_halo=dict(status='ran',reason='Fresh blind four-client sentinels frozen before sources; later receiver-local review and four no-change receipts retain all15 hard residuals.',
            evidence=[pin('campaign-code/theory367/blind/freeze-manifest-v1.json'),pin('halo-deltas/theory367/manifest.json')]),
        corpus_observatory=dict(status='ran',reason='Fresh source/adapter readers consumed pinned mirrored material read-only;97 selected source pins and explicit primary foundation guards. No mirror administration or automatic promotion.',
            evidence=[pin('theory367-source-context-manifest-v1.json'),pin('theory367-external-sourcecards-v1.json')]),
        trajectory_policy=dict(status='ran',reason='Actual245 prospective and277 current trajectories, written forests, deterministic hostile/partial controls and equal budgets; visibility labels separate, ESS0 and training/return/RL gates closed, holdouts unscored without independent labels.',
            evidence=[pin('campaign-code/theory367/recurrent/advisory-packet-v2.json'),
                pin('campaign-code/theory367/recurrent/actual-current-pool-comparison-v1.json'),
                pin('campaign-code/theory367/recurrent/canonical-current-export-v1.json')]),
        orthogonal=dict(status='ran',reason='Actual integral95-class Milnor receiver and independent flags; sign/finite-field/Nygaard reopening; two additional dlog and punctured-skeleton proposals retained pending with distinct guards.',
            evidence=[pin('campaign-code/theory367/orthogonal/native-Milnor-full-integral-adapter-proof-v1.md'),
                pin('campaign-code/theory367/continuity-prep/dlog-orthogonal-v1/advisory-packet-v1.json'),
                pin('campaign-code/theory367/continuity-prep/punctured-skeleton-chain-shadow-v1/final-review-bundle-v1.json'),
                pin('campaign-code/theory367/continuity-prep/ring-retraction-review-v1/final-review-bundle-v1.json')]))
    prospective=check_draft(draft,SUCCESSOR,closure_evidence,recurrent)
    save('campaign-code/theory367/continuity-prep/prospective-closure-record-check-v1.json',prospective)
    opening=read('campaign-code/theory367/execution-scope-v1.json')
    # The mathematical execution view remains immutable and fully pinned. The
    # closure shell uses full canonical parent references instead of duplicating
    # another37MB historical scope. The successor above is fully materialized.
    shell={key:copy.deepcopy(opening[key])for key in ['schema','scope_id','automatic_promotions','opening_event_count','opening_prefix',
        'carried_commitment_ids','must_attempt_commitment_ids','execution_batches','primary_deliverable']}
    whole=pin('campaign-code/theory367/execution-scope-v1.json')
    shell.update(schema='ResearchCommitmentScope-v1',complete_immutable_execution_view=whole,
        authority='Compact closure shell references every complete original parent; it does not replace or narrow the immutable mathematical execution view.',
        questions=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],
            original_registered_next_action=q['original_registered_next_action'],
            complete_original_parent=dict(manifest=whole,json_pointer='/questions/'+str(i),canonical_sha256=digest(q),full_record_preserved=True))
            for i,q in enumerate(opening['questions'])],closure_evidence=closure_evidence,recurrent_lanes=recurrent,
        complete_successor=pin(SUCCESSOR),final_root_adjudication=pin(FINAL),full_parent_closures=0,
        actual_complete_receiver_coverage=dict(original_parents=63,inherited_facet_incidences=704,candidates=6,auxiliary_requests=39,
            new_persistent_facets=len(additions['new_discovered_facets']),new_facet_attachments=sum(len(f['parents'])for f in additions['new_discovered_facets']),exact_original_current_watches=63,total_current_queries=277))
    save(EXECUTED,shell)
    # Validate the actual opening prefix before the sole append; never rewrite it.
    latest_raw,latest_events=latest_ledger();assert latest_raw==raw and len(latest_events)==771
    from hashlib import sha256
    future_raw=raw+b''.join(canonical(e)+b'\n'for e in draft['append_events'])
    assert sha256(future_raw).hexdigest()==draft['future_prefix']['sha256']
    with (ROOT/'discovery-frontier/commitments-v1.jsonl').open('ab')as f:
        f.write(future_raw[len(raw):]);f.flush()
    assert (ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()==future_raw
    print({'installed_ledger_events':835,'appended_partial_attempts':63,'original_parent_closures':0,
        'successor_full_bytes':(ROOT/SUCCESSOR).stat().st_size,'compact_closure_bytes':(ROOT/EXECUTED).stat().st_size,
        'official_installed_closure':'Root must now run the official checker; no fake completion receipt emitted.'})

if __name__=='__main__':execute()
