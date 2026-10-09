"""Publish final synthesis/pointers only after actual installed coverage passes."""
import json
import subprocess
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,read,pin,canonical

BASE='campaign-code/theory367/continuity-prep/'
SUCCESSOR='planning/after-theory367/scope-v1.json'
WATCH='campaign-code/theory367/postchange/continuation-v1/receipt.json'
COVERAGE=BASE+'coverage-final-v1.json'
OFFICIAL=BASE+'official-installed-closure-v1.json'
VALIDATE=BASE+'official-successor-validation-v1.json'

def save(path,value):
    with (ROOT/path).open('xb')as out:out.write(canonical(value)+b'\n')
    return pin(path)

def text_save(path,value):
    with (ROOT/path).open('x')as out:out.write(value)
    return pin(path)

def guide(scope,discoveries):
    rows=['# Complete successor after Theory367','',
        'The searchable typed atlas remains the primary deliverable. This guide sequences the complete [machine scope](planning/after-theory367/scope-v1.json); it does not select a smaller replacement. All63 original parents and all42 new facets are mandatory. Local results are inputs, while actual cochain, geometry, forcing, state and target maps remain open.','',
        'Open from a clean committed Theory367 baseline. Pin the actual configuration/manual/atlas/grammar and whole successor before research; create the requested goal. Freeze fresh blind four-client sentinels before source suggestions, then assign fresh exact-source, adapter, orthogonal and skeptical roles. Use the mirrored corpus read-only. Every carried parent/facet receives a substantive new pass, prospective search precedes choices, and later current watches record feedback rather than first-origin discovery.','',
        'The strongest connected producer frontier is the full95 original ring receiver: build the actual punctured-torus three-skeleton cellular/cochain map, compare the rational dlog/Cartier receiver, and distinguish additive return choices from the proved failure of a ring retraction. Couple these questions to projective finite Nygaard and the geometric compiler without converting field, differential, cohomological and cycle receivers into one another.','',
        'Run in parallel with original-clock certified services and normal-state/metric transport; all-sign/global Work2 and faithful enriched Heisenberg maps; initialized history/native-chain/forcing/observer composition; weighted CM7 degeneration and genuine Hodge target producers. CP1–9, P1–9, all five projector actions, six candidates, old/new routes, seven topology tests and three ranking tests remain compulsory. Benchmark depth requires typed triggers.','',
        'Search has two additional concrete obligations: bind residual/contract histories with reviewed literal families while preserving every guard, and profile the verifier/resource bottleneck before testing guarded reuse. The six historical actions recovered by manual search are listed under their original parents below. Preserve them when another lineage changes a watched producer.','',
        'For each parent, consume its complete inherited full record and new receiver interpretation, not just this prose. The full scope retains179 inherited facet IDs,629 historical variants and704 original operative incidences plus100 new facet attachments. The 39 auxiliary obligations and all original sources, tests, actions, dependencies and reopening conditions survive.','',
        '## All carried parent questions','']
    for q in scope['questions']:
        rows += ['### '+q['commitment_id'],'',q['question'],'',
            '**Original completion test:** '+str(q['completion_test']),'',
            '**Original action:** '+str(q['original_registered_next_action']),'',
            '**Current action:** '+str(q['current_next_action_from_theory367']),'']
        for a in q.get('accepted_current_search_actions_from_theory367',[]):
            rows += ['**Manually adjudicated source action '+a['source_record']['id']+':** '+a['next_action'],
                a['receiver_local_argument'],'']
        facets=q.get('accepted_actual_math_facets_from_theory367',[])
        if facets:rows += ['New pending facets: '+', '.join('`'+f['facet_id']+'`'for f in facets)+'.','']
    rows+=['## All new pending facets','']
    for f in discoveries['facets']:
        rows+=['### '+f['facet_id'],'',
            'Parents: '+', '.join('`'+x+'`'for x in f['parents'])+'.','',
            f['question'],'',
            '**Integrated local input:** '+f.get('local_result','See the full typed evidence record.'),'',
            '**Remaining operand:** '+f['remaining_operand'],'',
            '**Authority:** '+f.get('authority','Pending research question; root adjudication retained.'),'',
            '**Guards:** '+ ' '.join(f['guards']),'']
        rows+=['Evidence: '+', '.join('['+Path(e['path']).name+']('+e['path']+')'for e in f['evidence'])+'.','']
    rows += ['## Closure discipline','',
        'Keep complete derivations and alternate routes. Distinguish source-scoped, computational, independently reconstructed, proved and formally verified authority. Only root-local mathematical review promotes. Publish typed append-only work/evidence/atlas/grammar/coordinates/benchmark/roadmap deltas; preserve every broader parent until its own completion test is met. Run the complete commitment/facet coverage check and official closure checker before closing. Commit validated mathematical phases and finish with actual clean-tree verification.','',
        'Every substantial successor runs the blind/conditioned halo, corpus-observatory and verifier-constrained trajectory lane. Current training ESS is0; learned training/readiness remains closed until a new explicit gate is justified. No-path or failed bounded searches retain exact visible-slice/budget bounds and reopening conditions.','']
    return '\n'.join(rows)

def execute():
    coverage=read(COVERAGE);official=read(OFFICIAL);validate=read(VALIDATE)
    independent=read(BASE+'final-independent-review-v1/independent-installed-continuity-v1.json')
    assert independent['status']=='PASS' and independent['original_parent_fields_lost']==[] and independent['full_new_facets_retained']==42
    assert coverage['status']=='PASS'and official['status']=='PASS'and validate['status']=='PASS'
    watch=read(WATCH);assert watch['status']=='PASS'and watch['actual_instance_closed']is True and watch['captured_branches']==277
    d=read('theory367-discovery-candidates-v1.json');scope=read(SUCCESSOR)
    assert len(d['facets'])==42 and sum(len(f['parents'])for f in d['facets'])==100 and len(scope['questions'])==63
    current=read('theory367-search-current-v2.json');pub=read('theory367-publication.json')
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory367-search-current-v2.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory367-search-manual-v2.md').read_bytes()
    text_save('theory367-synthesis.md',(ROOT/(BASE+'synthesis-draft-v4.md')).read_text())
    text_save('next-campaign-after-theory367.md',guide(scope,d))
    documentation=save('theory367-documentation-activation-v1.json',dict(schema='Theory367DocumentationActivation-v1',status='PASS',automatic_promotions=0,
        current_configuration=pin('search-current.json'),immutable_configuration=pin('theory367-search-current-v2.json'),
        current_manual=pin('search-manual.md'),immutable_manual=pin('theory367-search-manual-v2.md'),
        initial_readiness_retained=pin('theory367-current-ready-v2.json'),
        actual_recipe_checks=[pin(BASE+'manual-semantics-audit-v1.json'),pin('campaign-code/theory367/postchange/manual-recipes-v1/receipt.json'),
            pin('campaign-code/theory367/runtime-prep/operator-v1/native-manual-recipe-equivalence-v1.json')],
        actual_current_suite=pin(WATCH),all_eleven_documented_recipes_checked=True,
        qualification='Initial readiness testedFalse was frozen before actual execution. Later receipts establish actual runtime without rewriting it. Source/guarded planning and supplied finite native execution remain distinct.'))
    receipts=[BASE+'final-independent-review-v1/independent-installed-continuity-v1.json',COVERAGE,OFFICIAL,VALIDATE,BASE+'successor-conservation-v1.json',WATCH,
        'campaign-code/theory367/scope-design/runs/prospective-v1/receipt.json',
        'campaign-code/theory367/runtime-prep/operator-v1/final-evidence-bundle-v1.json',
        'campaign-code/theory367/runtime-prep/operator-v1/execution-refinement-receipt-v1.json',
        'campaign-code/theory367/review/runtime-fresh/owner-seal-v1/receipt.json',
        BASE+'final-independent-review-v1/operator-output-review-v1.json',
        BASE+'manual-semantics-audit-v1.json',
        'campaign-code/theory367/recurrent/advisory-packet-v2.json',
        'campaign-code/theory367/recurrent/actual-current-pool-comparison-v1.json',
        'campaign-code/theory367/recurrent/canonical-current-export-v1.json',
        'campaign-code/theory367/orthogonal/selective-Lean-receipt-v1.json',
        'campaign-code/theory367/review/math-higher-clock/advisory-packet-v2.json',
        'campaign-code/theory367/review/math-geometry-root/advisory-packet-v2.json',
        BASE+'punctured-skeleton-chain-shadow-v1/final-review-bundle-v1.json',
        BASE+'ring-retraction-review-v1/final-review-bundle-v1.json',
        BASE+'final-independent-review-v1/chain-shadow-review-v1.json',
        'theory367-cross-author-pin-and-reference-refinement-v1.json',
        'theory367-documentation-activation-v1.json']
    validation=save('theory367-validation.json',dict(schema='Theory367FinalValidation-v1',status='PASS',automatic_promotions=0,
        baseline=pin('theory367-baseline.json'),publication=pin('theory367-publication.json'),new_counts=pub['new_counts'],
        global_counts=pub['global_counts'],grammar_added=36,coordinates_added=18,work_records=31,
        written_scientific_admissions=32,new_supplied_input_native_interfaces=4,native_rules=427,native_interfaces=439,
        original_parents_attempted=63,inherited_operative_incidences=704,inherited_facet_ids=179,inherited_historical_variants=629,
        inherited_candidates=6,auxiliary_requests=39,new_persistent_facets=42,new_facet_attachments=100,broader_parent_closures=0,
        prospective_full_requests=245,actual_current_full_requests=277,actual_native_positives=14,actual_native_hostiles=24,
        original_operator_behaviors_actually_ran=42,actual_positive_CLI_invocations=8,distinct_new_CLI_interfaces=4,
        manual_recipes_checked=11,service_memory_controls=11,actual_owner_seal_controls=8,
        independent_training_ESS=0,learned_training_or_RL=False,standing_hard_residuals_unchanged=15,
        authority='Coverage, exact reconstruction, supplied finite execution and selective arithmetic Lean are distinct; no standing-target or analytic/geometric formal proof inferred.',
        receipts=[pin(x)for x in receipts],
        retained_failures=[pin(BASE+'coverage-root-preliminary-v1.json'),pin('campaign-code/theory367/postchange/current-v1/receipt.json')],
        commands=dict(coverage='python3 -B '+BASE+'audit_coverage_v1.py --root-packet '+BASE+'root-receiver-applications-v2.json --verify-evidence --qualification theory367-cross-author-pin-and-reference-refinement-v1.json --new-discoveries theory367-discovery-candidates-v1.json --successor '+SUCCESSOR,
            closure='python3 apoly/research_commitments.py closure --scope campaign-code/theory367/executed-scope-v1.json',
            validate='python3 apoly/research_commitments.py validate --scope '+SUCCESSOR),
        whole_successor=pin(SUCCESSOR)))
    commits=subprocess.check_output(['git','rev-list','--reverse','f6c172ddf59afee0c76f26f56192ca279e084904..HEAD'],cwd=ROOT,text=True).splitlines()
    closure=save('theory367-closure-v1.json',dict(schema='Theory367SingleCampaignClosure-v1',campaign=367,requested_campaigns=1,
        baseline=pin('theory367-baseline.json'),automatic_promotions=0,all_original_questions_attempted=63,
        full_parent_closures=0,new_persistent_facets=42,new_facet_attachments=100,
        semantic_phase_commits=commits,synthesis=pin('theory367-synthesis.md'),validation=validation,successor=pin(SUCCESSOR),
        complete_by_enclosing_synthesis_commit=True,enclosing_commit_and_clean_tree_require_actual_verification=True))
    manifest=save('discovery-frontier/manifest-v16.json',dict(schema='ResearchFrontierManifest-v16',campaign='Theory367',
        automatic_promotions=0,questions=78,closed=15,pending=63,event_count=835,event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),
        parent_manifest=pin('discovery-frontier/manifest-v15.json'),publication=[pin('theory367-publication.json')],
        root_adjudication=pin('theory367-commitment-adjudication-v2.json'),new_discoveries=pin('theory367-discovery-candidates-v1.json'),
        scope=pin(SUCCESSOR),successor=pin('next-campaign-after-theory367.md')))
    pointer=read('research-frontier-current.json')
    if 'opening_qualification' in pointer:
        pointer['historical_opening_qualification_from_theory366']=pointer.pop('opening_qualification')
    pointer.update(schema='ResearchFrontierCurrent-v13',status='Theory367 complete by enclosing synthesis commit and actual clean-tree verification; complete63-parent successor and42 new facets preserved.',
        active_campaign=367,active_publication=pin('theory367-publication.json'),campaign_closure=closure,
        frontier_manifest=manifest,scope=pin('next-campaign-after-theory367.md'),commitment_scope=pin(SUCCESSOR),
        closure='python3 apoly/research_commitments.py closure --scope campaign-code/theory367/executed-scope-v1.json',
        validate='python3 apoly/research_commitments.py validate --scope '+SUCCESSOR,
        operational_search=pin('theory367-search-current-v2.json'),native_execution_added=True,all_source_questions_native=False,
        current_documentation_qualification=documentation,operator_documentation_qualification=pin('campaign-code/theory367/runtime-prep/operator-v1/final-evidence-bundle-v1.json'),
        final_root_adjudication=pin('theory367-commitment-adjudication-v2.json'),complete_new_discovery_frontier=pin('theory367-discovery-candidates-v1.json'))
    (ROOT/'research-frontier-current.json').write_bytes(canonical(pointer)+b'\n')
    with (ROOT/'global-relation-complex-roadmap.md').open('a')as out:
        out.write('\n\n## Theory367: full95 receivers, geometric corrections and supplied execution\n\nThe original marked complex has an actual full95 integral truncated-Milnor ring injection, while actual moment comparisons retain the complete lost-lattice/splitting fibre. Weighted CM7 resolutions, all-characteristic cubic parity/Hermitian numerical saturation, actual genus-two cycles and a larger bounded cubic329 chart obstruction advance the compiler. Original-clock cut/Mellin/quantile/normal-state, signed higher fillers, derived Heisenberg, mixed Work2 and initialized full-tail/inverse-EML inputs strengthen the cross-line atlas. Four supplied finite interfaces and literal family-aware search are actually checked. All63 parent questions,704 inherited operative incidences, six candidates,39 auxiliary obligations and42 new facets survive. Differential/Cartier, punctured-skeleton, ring-return/normalization and verifier-performance discoveries are mandatory pending questions. All15 standing client hard residuals are unchanged; automatic_promotions=0. See [synthesis](theory367-synthesis.md), [validation](theory367-validation.json), and [complete successor](planning/after-theory367/scope-v1.json).\n')
    print({'status':'PASS','synthesis':'theory367-synthesis.md','successor_guide_bytes':(ROOT/'next-campaign-after-theory367.md').stat().st_size,
        'ledger_events':835,'new_facets':42,'attachments':100,'final_commit_and_clean_check':'Still required'})

if __name__=='__main__':execute()
