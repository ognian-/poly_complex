"""Bounded read-only final-preparation checks, never a closure execution.

Pure in-memory successor materialization checks conservation.  Only the
qualification function is extracted from the real helper AST and tested with
test-only evidence pins; final helpers, ledger append, Source and Git are not
executed.  Inputs still awaiting completion are reported as pending.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from hashlib import sha256
import ast,copy,json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
PREP=ROOT/'campaign-code/theory367/continuity-prep'
sys.path.insert(0,str(ROOT/'campaign-code/theory367/recurrent'))
from common_v1 import canonical,digest,read,pointer
sys.path.insert(0,str(PREP))
from successor_recipe_v1 import build_recipe,conservation_check,materialize,METADATA_OVERRIDES

def pin(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p
    b=p.read_bytes()
    name=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p)
    return dict(path=name,bytes=len(b),sha256=sha256(b).hexdigest())

def check_pin(r):
    actual=pin(r['path'])
    assert actual['sha256']==r['sha256'],r['path']
    if 'bytes'in r:assert actual['bytes']==r['bytes'],r['path']

def main():
    output=HERE/'final-preparation-review-v1.json';assert not output.exists()
    helper=PREP/'root_final_adjudication_v1.py';close=PREP/'root_close_continuity_v1.py'
    tree=ast.parse(helper.read_text());ast.parse(close.read_text())
    catalog_path='campaign-code/theory367/continuity-prep/root-selected-successor-facets-v5.json'
    assert catalog_path in helper.read_text()
    catalog=read(catalog_path);facets=catalog['facets']
    assert len(facets)==42 and sum(len(f['parents'])for f in facets)==100
    assert facets[:38]==read('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v2.json')['facets']
    assert facets[:40]==read('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v3.json')['facets']
    assert len({f['facet_id']for f in facets})==42
    for f in facets:
        assert f['full_parent_closed']is False and f['automatic_promotions']==0
        assert f['question']and f['remaining_operand']and f['guards']and f['evidence']
        for r in f['evidence']:check_pin(r)
    for f in facets[38:]:
        assert f['status']=='pending'and f['semantic_executable']is False
    source=read('theory367-source-context-manifest-v1.json')
    assert len(source['selected_sources'])==source['current_selected_source_entries']==97
    assert len(source['selected_source_documents'])==18
    for r in source['selected_sources']:check_pin(r)
    science=read('theory367-scientific-admissions-v1.json')
    assert science['count']==len(science['components'])==32
    assert science['adjudicated_by']=='root'and science['authoritative']is True
    assert science['automatic_promotions']==0
    spec=read('theory367-publication-spec.json');publication=read('theory367-publication.json')
    assert len(spec['components'])==99 and len(spec['coordinates'])==18 and len(spec['schemas'])==36
    assert sum(c['slug'].startswith('question-')for c in spec['components'])==63
    assert sum(c['slug'].startswith('native-')for c in spec['components'])==4
    assert {c['slug']for c in science['components']}=={c['slug']for c in spec['components']if not c['slug'].startswith(('question-','native-'))}
    assert sum(bool(x.get('executor'))for x in spec['schemas'])==4
    contracts=read('theory367-mechanism-contracts-v1.json')['contracts']
    assert len(contracts)==32 and all(c['semantic_executable']is False and c['native_input_inferred']is False for c in contracts)
    cards=read('theory367-external-sourcecards-v1.json')
    assert cards['card_count']==len(cards['cards'])==15 and cards['source_card_cast']is False
    manifest=read(publication['current']['atlas'])
    counts={}
    for k,r in manifest['deltas'].items():
        assert sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['file_sha256']
        n=len((ROOT/r['path']).read_bytes().splitlines())
        assert n==r['record_count']==publication['new_counts'][k]
        counts[k]=n
    assert counts==dict(nodes=118,edges=215,higher_cells=0,proof_routes=99,residual_signatures=99)
    assert counts['nodes']==99+18+1
    grammar=read(publication['current']['grammar'])
    assert grammar['delta_length']==publication['grammar_added']==36
    assert grammar['target_length']==publication['grammar_total']==45925
    assert publication['coordinates_added']==18 and publication['coordinate_total']==1509
    assert publication['work_addresses']==31
    # Test the actual helper's pure qualification function without making its
    # not-yet-completed current policy an actual authority or calling execute.
    func=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='current_application')
    ns=dict(copy=copy,POLICY='test-only-pending-policy',pin=lambda p:dict(path=p,sha256='test-only-placeholder'))
    exec(compile(ast.Module(body=[func],type_ignores=[]),str(helper),'exec'),ns)
    qualify=ns['current_application']
    packet=read('campaign-code/theory367/orthogonal/root-receiver-applications-v1.json')
    applications=[a for a in packet['receiver_facet_applications']if a['parent']=='search-prospective-cross-lineage']
    assert len(applications)==5
    altered=[]
    for a in applications:
        before=copy.deepcopy(a);after=qualify(a)
        assert a==before,'qualification mutated historical source application'
        if a['facet_id']=='t362-prospective-query-operand-intent-feedback':
            assert after['guard_rejection_or_residual']!=a['guard_rejection_or_residual']
            assert 'Actual current ranking completed.'in after['guard_rejection_or_residual']
            altered.append(a['facet_id'])
        else:assert after==a,'another mathematical residual was lost'
    # Freeze all actual canonical old row/app references using a local cache.
    frozen=read('theory367-commitment-adjudication-v1.json')
    assignment=read('campaign-code/theory367/scope-design/assignment-view-v1.json');cache={}
    def resolve(r):
        p=r['manifest']['path']if'manifest'in r else assignment['scopes'][r['scope_key']]['path']
        if p not in cache:cache[p]=read(p)
        value=pointer(cache[p],r['json_pointer']);assert digest(value)==r['canonical_sha256']
        return value
    assert len(frozen['rows'])==63
    incidence_count=0
    for row in frozen['rows']:
        resolve(row['actual_new_parent_pass'])
        for a in row['receiver_facet_applications']:
            resolve(a['root_reviewed_application']);incidence_count+=1
    assert incidence_count==704
    recipe=build_recipe();recipe['new_discovered_facets']=copy.deepcopy(facets)
    manual=read('campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json')['manual_rows']
    assert len(manual)==6 and len({r['parent']for r in manual})==6
    for p in recipe['parents']:
        p['append_fields']['accepted_current_search_actions_from_theory367']=[copy.deepcopy(r)for r in manual if r['parent']==p['commitment_id']]
    conservation=conservation_check(recipe);assert conservation['status']=='PASS'and not conservation['old_fields_lost']
    successor=materialize(recipe)
    assert len(successor['questions'])==63
    assert sum(len(q.get('accepted_actual_math_facets_from_theory367',[]))for q in successor['questions'])==100
    attached=sum(len(q['accepted_current_search_actions_from_theory367'])for q in successor['questions'])
    assert attached==6
    # Public helpers call exact record checker APIs with an append-only ledger;
    # actual future closures cannot be claimed before their output exists.
    close_text=close.read_text()
    assert "new_persistent_facets=len(additions['new_discovered_facets'])"in close_text
    assert 'new_facet_attachments=sum('in close_text
    assert "open('ab')"in close_text and 'official checker'in close_text
    assert "advisory-packet-v2.json"in close_text
    pending=[]
    for p in ['campaign-code/theory367/postchange/continuation-v1/receipt.json',
              'campaign-code/theory367/recurrent/actual-current-pool-comparison-v1.json',
              'campaign-code/theory367/recurrent/canonical-current-export-v1.json',
              'campaign-code/theory367/recurrent/advisory-packet-v2.json']:
        q=ROOT/p
        if not q.exists()or q.stat().st_size==0:pending.append(p)
    ring='campaign-code/theory367/continuity-prep/ring-retraction-review-v1/'
    bundle=read(ring+'final-review-bundle-v1.json')
    for key in ['advisory','exact_algebra_and_module_check','unguarded_claim_hostiles','written_proof']:check_pin(bundle[key])
    assert bundle['root_adoption_pending']is True and bundle['activated_32_scientific_admissions_changed']is False
    receipt=dict(schema='Theory367IndependentFinalPreparationReview-v1',status='PASS_PREPARATION',
        helper_execution=False,Source_initialized=False,Git_used=False,global_files_mutated=False,
        actual_final_installed_closure_verified=False,pending_current_completion_inputs=pending,
        root_source_science_count=32,selected_source_pins=97,selected_source_document_entries=18,external_sourcecards=15,
        publication_counts=counts,grammar_added=36,coordinate_added=18,work_addresses=31,
        final_selected_facets=42,final_selected_parent_attachments=100,
        all_original_63_parent_fields_conserved_in_materialized_preparation=True,
        old_receiver_canonical_refs_checked=704,old_parent_pass_refs_checked=63,
        six_exact_source_actions_attached=attached,
        exact_ranking_only_current_qualification_control=altered,
        other_four_root_search_mathematical_residuals_preserved=True,
        ring_review='Specific factorized injection has the stated ungraded principal-ideal obstruction; module fibres80/569 and declared transitive action only; conditional Q_CW producer remains pending; counterexamples to stronger universal claims retained.',
        resource_review='Observed scheduling costs are carried as a pending profiling/reuse question; neither causal attribution nor a speedup is claimed.',
        resolved_defects=['Current debt no longer inherits stale pending-ranking text.','Exact ranking facet condition preserves four other mathematical search residuals.','Final facet catalog v5 is the helper input and closure counts are dynamic.'],
        execution_conditions=['All live Source owners must close before global helper mutations.','Final watch/policy/export/advisory completion evidence must exist and pass the helpers exact assertions.','Check all facet evidence pins at final execution, including the scheduling observation log, before freezing authoritative discoveries.','Run official installed ledger/successor coverage checker after root append.'],
        automatic_promotions=0,pins=[pin(p)for p in [helper,close,ROOT/catalog_path,
            ROOT/'theory367-publication.json',ROOT/'theory367-scientific-admissions-v1.json',ROOT/'theory367-source-context-manifest-v1.json',
            ROOT/(ring+'final-review-bundle-v1.json'),ROOT/(ring+'unguarded-hostiles-receipt-v1.json'),Path(__file__)]] )
    output.write_text(json.dumps(receipt,indent=2)+'\n')
    print('PASS preparation: 42 facets/100 attachments; all63 original parent fields, 704 canonical applications and six source actions preserved; actual closure pending')

if __name__=='__main__':main()
