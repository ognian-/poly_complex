"""Prepare exact, reviewable421 closure inputs; only root may install them.

Default execution writes proposals solely below publication-engineering. It
never invents official/public receipts, closes the campaign, changes pointers,
commits, pushes, or opens Theory422. --apply --root-adjudicated adopts the exact
staged output bytes after checking every source pin and destination.
"""
from pathlib import Path
from hashlib import sha256
import argparse, copy, gzip, json, sys

R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
E=Path(__file__).parent
D='campaign-code/theory421/root/'
P='campaign-code/theory421/publication-engineering/'
sys.path.insert(0,str(R/'campaign-code/theory421/publication-prep'))
sys.path.insert(0,str(E))
from compact_questions_v1 import context_inventory
from successor_frontier_input_v1 import successor_frontier_path
from derive_context_counts_v1 import derive_counts
from finish_campaign_v8 import qualified_coverage_counts, public_review_counts, checked_pin_tree

def raw(p):return (R/p).read_bytes()
def read(p):
    b=raw(p);return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
    b=raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,why):
    if not ok:raise ValueError(why)
def encoded(value,path):
    b=value.encode() if isinstance(value,str) else (json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
    return gzip.compress(b,mtime=0) if path.endswith('.gz') else b
def proposed_pin(path,value):
    b=encoded(value,path);return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def write_owned(path,b):
    p=R/path;need(p.is_relative_to(E),'Proposal escaped owner')
    p.parent.mkdir(parents=True,exist_ok=True)
    need(not p.exists() or p.read_bytes()==b,'Immutable proposal differs: '+path)
    if not p.exists():p.write_bytes(b)

def counts():
    scope=read(D+'execution-scope-v1.json');cov=read(D+'complete-receiver-coverage-v1.json.gz')
    contract=read(D+'publication-contract-v1.json');decision_ref=contract['root_publication_decisions']
    need(pin(decision_ref['path'])==decision_ref,'Current root decision changed')
    decisions=read(decision_ref['path']);roles=read(D+'input-versions-v1.json')['inputs']
    life_ref=roles['local_debt_lifecycle'];need(pin(life_ref['path'])==life_ref,'Lifecycle changed')
    life=read(life_ref['path']);admission_ref=decisions['binding_completion_admission']
    admission=None if admission_ref is None else read(admission_ref['path'])
    if admission_ref is not None:need(pin(admission_ref['path'])==admission_ref,'Binding admission changed')
    hist=context_inventory(scope);opening=read(scope['operative_binding_view']['path'])
    c=derive_counts(hist,cov,opening,admission,life)
    need(c==dict(historical_bindings=2430,historical_contexts=5353,opening_investigated_bindings=2272,opening_investigated_contexts=5067,inherited_completed_bindings=158,inherited_completed_contexts=286,new_completed_bindings=0,new_completed_contexts=0,successor_pending_bindings=2272,successor_pending_facets=557,successor_active_contexts=5067,successor_completed_bindings=158,successor_completed_contexts=286),'Actual421 exact context partition differs')
    old={k:cov.get(k) for k in ('active_contexts','completed_input_contexts')}
    corrected=dict(active_contexts=c['opening_investigated_contexts'],completed_input_contexts=c['inherited_completed_contexts'])
    qc=dict(cov,**corrected)
    qc.update(root_adoption_required=False,original_coverage=pin(D+'complete-receiver-coverage-v1.json.gz'),count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',inherited_completed_contexts=c['inherited_completed_contexts'],newly_completed_contexts=c['new_completed_contexts'],opening_investigation_bindings=c['opening_investigated_bindings'],opening_investigation_contexts=c['opening_investigated_contexts'],completed_local_bindings=c['successor_completed_bindings'],successor_completed_contexts=c['successor_completed_contexts'],successor_pending_bindings=c['successor_pending_bindings'],successor_pending_contexts=c['successor_active_contexts'])
    qp=D+'complete-receiver-coverage-v2.json.gz'
    q=dict(schema='Theory421CoverageCountSemanticsQualification-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='PASS',all_rows_and_mathematical_claims_unchanged=True,root_adoption_status_qualified=True,coverage=pin(D+'complete-receiver-coverage-v1.json.gz'),qualified_coverage=proposed_pin(qp,qc),historical_context_inventory=scope['complete_inputs']['historical_contexts'],discussion_context_addendum=hist['discussion_context_addendum'],opening_operative_view=scope['operative_binding_view'],local_debt_lifecycle=life_ref,binding_completion_admission=admission_ref,original_investigation_header=old,qualified_investigation_header=corrected,header_correction_required=old!=corrected,derived_counts=c,qualified_helper=pin(P+'finish_campaign_v8.py'))
    mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts','completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts','newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts','opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts','successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
    q.update({k:c[v] for k,v in mapping.items()})
    need(qualified_coverage_counts(q,cov,qc,hist,opening,life,admission)==c,'Operational count qualification rejected')
    for field in ('historical_contexts','successor_pending_bindings','newly_completed_binding_count'):
        attack=copy.deepcopy(q);attack[field]+=1
        try:qualified_coverage_counts(attack,cov,qc,hist,opening,life,admission)
        except ValueError:pass
        else:raise ValueError('Count validator accepted hostile '+field)
    inputs=[pin(D+'execution-scope-v1.json'),pin(D+'complete-receiver-coverage-v1.json.gz'),pin(D+'publication-contract-v1.json'),decision_ref,pin(D+'input-versions-v1.json'),life_ref,pin(P+'finish_campaign_v8.py'),pin(P+'derive_context_counts_v1.py')]
    return {qp:qc,D+'count-semantics-qualification-v1.json':q},inputs,dict(actual_counts=c,operational_validator='PASS',hostile_count_changes_rejected=3,mathematical_rows_unchanged=qc['rows']==cov['rows'])

def public():
    selected_path=read(D+'input-versions-v1.json')['inputs']['selected_records']['path']
    path='campaign-code/theory421/review-publication-final/review-v1.json'
    need((R/path).is_file(),'Fresh actual public receipt is not yet available; no adoption proposal produced')
    review=read(path);pub=read('theory421-scoped-math-publication-v1.json')
    cfgpath='theory421-search-current-v1.json';manualpath='theory421-search-manual-v1.md'
    need(review['current_configuration']==pin(cfgpath) and review['current_manual']==pin(manualpath),'Fresh public review pins differ')
    need(raw('search-current.json')==raw(cfgpath) and raw('search-manual.md')==raw(manualpath),'Current aliases are not activated421')
    current=read('atlas-deltas/theory421/checked-source-services-v1.json')['services'];old=read('atlas-deltas/theory420/checked-source-services-v1.json')['services']
    need(current[:len(old)]==old,'Inherited service prefix differs')
    result=public_review_counts(review,{r['id'] for r in current[len(old):]},pub)
    checked_pin_tree(review)
    need({'positive','changed','partial','hostile'}<={r['case_class'] for r in review['native_invocations']},'Fresh native case coverage missing')
    need(all(r['passed'] is True for r in review['native_invocations']),'Fresh native check failed')
    q=dict(schema='Theory421RootPublicExecutionAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='ADMITTED-EXACT-CURRENT-PUBLIC-EXECUTION',review=pin(path),root_selected=pin(selected_path),publication=pin('theory421-scoped-math-publication-v1.json'),current_configuration=pin(cfgpath),current_manual=pin(manualpath),current_alias_activated=True,final_atlas_publication_performed=True,new_native_rules=0,new_native_interfaces=0,current_entrypoint='apoly/current_atlas_search_417.py',scope='Actual postactivation421 configuration through the retained417 frontend, exact selected retrieval, literal manual commands, all current newly admitted separately callable services and bounded inherited native positive/changed/partial/hostile execution.',authority_boundary='This adopts only the named public execution receipt; it does not establish new mathematical theorems, full-binding closure or completion of the five-campaign goal.',remaining='Official conservation, independent closure-schema review, final validation, clean synthesis commit, documentary receipt and ordinary push are separately required.')
    return {D+'public-execution-adoption-v1.json':q},[pin(path),pin(selected_path),pin('theory421-scoped-math-publication-v1.json'),pin(cfgpath),pin(manualpath)],result

def documents():
    decision_ref=read(D+'publication-contract-v1.json')['root_publication_decisions'];decision=read(decision_ref['path']);effort=decision['effort_audit'];need(pin(effort['path'])==effort,'Exact current effort audit changed')
    selected_path=read(D+'input-versions-v1.json')['inputs']['selected_records']['path']
    need(pin(decision['continuity_independent_validation']['path'])==decision['continuity_independent_validation'],'Current independent continuity validation changed')
    paths=['theory421-scoped-math-publication-v1.json','theory421-work-evidence-manifest-v1.json','planning/after-theory421/scope-v1.json',D+'successor-test-portfolio-v1.json',D+'record-assembly-input-v1.json',selected_path,decision['mathematical_adjudication']['path'],successor_frontier_path(),decision['current_producer_precedence']['path'],effort['path'],decision['continuity_independent_validation']['path']]
    need(all((R/p).is_file() for p in paths),'Actual publication/successor missing; no documentary proposal produced')
    pub=read(paths[0]);successor=read(paths[2]);portfolio=read(paths[3]);assembly=read(paths[4]);selected=read(paths[5])
    need(successor['successor_campaign']==422 and successor['successor_opened'] is False and successor['goal_complete'] is False,'Successor is not unopened422')
    need(len(selected['records'])==pub['scoped_mathematical_records']==89 and len(portfolio['tests'])==89,'Actual421 record/test count differs')
    need(len(assembly['work_groups'])>0,'Actual421 fine-grain work grouping differs')
    text=(E/'synthesis-narrative-advisory-v1.md').read_text()
    lines=[text.rstrip(),'','The installed written library contains '+str(pub['cumulative_reviewed_records'])+' records ('+str(pub['cumulative_scoped'])+' scoped results and '+str(pub['cumulative_pending'])+' pending questions). The exact89 additions are preserved in '+str(len(assembly['work_groups']))+' fine-grain work records:','']
    for g in assembly['work_groups']:lines.append('- [work-'+str(g['number'])+'.md](work-'+str(g['number'])+'.md): '+g['title']+'.')
    lines += ['','The [complete unopened422 scope](planning/after-theory421/scope-v1.json) and its [89-test portfolio](campaign-code/theory421/root/successor-test-portfolio-v1.json) preserve the full commitment view. The synthesis is mathematical documentation; actual public execution, official closure checks, final validation, clean state and remote equality retain separate receipts. This document grants none of those statuses.','']
    nexttext=(E/'successor-narrative-advisory-v1.md').read_text().rstrip()+'\n\n'+(R/paths[7]).read_text().strip()+'\n'
    return {'theory421-synthesis-v1.md':'\n'.join(lines),'next-campaign-after-theory421-v1.md':nexttext},[pin(p) for p in paths]+[pin(P+'synthesis-narrative-advisory-v1.md'),pin(P+'successor-narrative-advisory-v1.md')],dict(selected_records=89,work_records=len(assembly['work_groups']),successor_tests=89,successor_opened=False,goal_complete=False,public_or_official_success_inferred=False)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('stage',choices=['counts','public','documents']);ap.add_argument('--apply',action='store_true');ap.add_argument('--root-adjudicated',action='store_true');a=ap.parse_args()
    need(not a.apply or a.root_adjudicated,'Root review/adoption is required to install staged output bytes')
    dests,inputs,checks={'counts':counts,'public':public,'documents':documents}[a.stage]()
    outputs=[]
    for dest,value in dests.items():
        b=encoded(value,dest);need(len(b)<100_000_000,'Proposal exceeds100MB')
        stage=P+'closure-input-proposals-v2/'+dest
        write_owned(stage,b)
        outputs.append(dict(staged=pin(stage),destination=dest,expected=proposed_pin(dest,value)))
    manifest=dict(schema='Theory421ClosureInputProposal-v1',stage=a.stage,status='PREPARED-ADVISORY',root_adjudicated=False,automatic_promotions=0,inputs=inputs,outputs=outputs,checks=checks,root_installation_required=True,public_or_official_status_fabricated=False,current_pointer_policy='Use finish_campaign_v7 prepare-closure only after successful validation; no parallel pointer mutation is supplied.')
    mp=P+'closure-input-'+a.stage+'-proposal-v1.json';write_owned(mp,encoded(manifest,mp))
    for ref in inputs:need(pin(ref['path'])==ref,'Input changed during preparation: '+ref['path'])
    for row in outputs:
        f=R/row['destination'];need(not f.is_symlink(),'Destination is symlinked')
        need(not f.exists() or f.read_bytes()==raw(row['staged']['path']),'Existing immutable destination differs: '+row['destination'])
    if a.apply:
        for row in outputs:
            f=R/row['destination'];f.parent.mkdir(parents=True,exist_ok=True)
            if not f.exists():
                with f.open('xb') as out:out.write(raw(row['staged']['path']))
            need(pin(row['destination'])==row['expected'],'Installed bytes differ')
    print(json.dumps(dict(status='ROOT-INSTALLED' if a.apply else 'PREPARED-ADVISORY',proposal=pin(mp),outputs=[row['expected'] for row in outputs],checks=checks,root_adjudicated=a.apply,automatic_promotions=0),indent=2))

if __name__=='__main__':main()
