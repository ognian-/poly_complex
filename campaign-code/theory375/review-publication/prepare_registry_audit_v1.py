"""Prepare, but do not execute, an independent current-publication auditor.

The proven generic append-only walkers are reused from the predecessor audit;
all current counts, paths, halo schemas and residual reuse are checked anew.
"""
from pathlib import Path
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
source=(R/'campaign-code/theory374/review-publication/registry_audit_v2.py').read_text()
body=source[:source.index('def reviewed_library():')]
body=body.replace('Theory374','Theory375').replace('theory374','theory375')
body=body.replace("registry-audit-v2.json", "registry-audit-v1.json")
body=body.replace("read('theory373-search-current-v2.json')", "read('theory374-search-current-v1.json')")
body=body.replace("'campaign-code/theory375/geometry/advisory-packet-v2.json'", "'campaign-code/theory375/geometry/advisory-v1.json'")
body=body.replace("Geometry corpus path is not actual v2 packet", "Geometry corpus path is not actual sealed375 packet")
body=body.replace("require(len(new) == 33 and", "require(len(new) == read('theory375-scoped-math-publication-v1.json')['scoped_mathematical_records'] and")
body=body.replace("new_written=33", "new_written=len(new)")
body=body.replace("and len(rows) == 1628", "and len(rows) == latest['target_count']")
body=body.replace("PINS = {}\n", "PINS = {}\nSIGNATURES = {}\n")
body=body.replace("def raw(p):\n    f = literal_path(p)\n    b = f.read_bytes()", "def raw(p, force=False):\n    f = literal_path(p)\n    st=f.stat(); sig=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)\n    k=str(f.relative_to(R))\n    if not force and SIGNATURES.get(k)==sig:return f.read_bytes()\n    b = f.read_bytes()")
body=body.replace("PINS[key] = ref\n", "PINS[key] = ref\n    SIGNATURES[key] = sig\n")
body+=r'''
def reviewed_library():
    pub=read('theory375-scoped-math-publication-v1.json')
    manifest=read(pub['search_library']['path']); all_rows=[]
    require(manifest['libraries'][-1]['campaign']=='Theory375','Current library tip')
    predecessor=read('atlas-deltas/theory374/reviewed-frontier-manifest-v1.json')
    require(manifest['libraries'][:-1]==predecessor['libraries'],'Historical library prefix')
    for lib in manifest['libraries']:
        checked(lib['records'],True);checked(lib['admission'],True)
        cat=read(lib['records']['path']);admission=read(lib['admission']['path'])
        require(admission['adjudicated_by']=='root' and admission['status']=='ADMITTED-SCOPED-WITH-GUARDS' and admission['automatic_promotions']==0,'Admission authority')
        decisions={d['id']:d for d in admission['decisions']}
        require(len(decisions)==len(admission['decisions']) and set(decisions)=={r['id']for r in cat['records']},'Admission address set')
        if 'root_mathematics'in admission:checked(admission['root_mathematics'],True)
        for r in cat['records']:
            require(sha256(canonical(r,False)).hexdigest()==decisions[r['id']]['record_sha256'],'Record admission digest: '+r['id'])
            require(r['authority_class']==decisions[r['id']]['authority_class'] and r['automatic_promotions']==0 and r['semantic_executable'] is False and r['native_ports']==0 and r['full_parent_closed'] is False,'Record authority boundary: '+r['id'])
            for p in r['evidence']:checked(p,True)
        require(cat['mathematical_results']==sum(r['record_kind']=='scoped-result'for r in cat['records']),'Scoped catalog count')
        require(cat['pending_questions']==sum(r['record_kind']=='pending-question'for r in cat['records']),'Pending catalog count')
        all_rows.extend(cat['records'])
    require(len({r['id']for r in all_rows})==len(all_rows)==pub['cumulative_reviewed_records'],'Cumulative unique addresses')
    require(sum(r['record_kind']=='scoped-result'for r in all_rows)==pub['cumulative_scoped'] and sum(r['record_kind']=='pending-question'for r in all_rows)==pub['cumulative_pending'],'Cumulative authority counts')
    records=read('atlas-deltas/theory375/reviewed-records-v1.json')['records']
    require(records==read('campaign-code/theory375/root/selected-records-input-v1.json')['records'],'Explicit selected/published equality')
    scoped={r['id']:r for r in records if r['record_kind']=='scoped-result'}
    pending={r['id']:r for r in records if r['record_kind']=='pending-question'}
    whitelist=read('campaign-code/theory375/root/explicit-root-whitelist-v1.json')
    require(len(scoped)==pub['scoped_mathematical_records'] and len(pending)==pub['pending_new_questions'],'Current mathematical counts')
    require(set(scoped)==set(whitelist['authority_by_id']),'Explicit scoped authority whitelist')
    for i,r in scoped.items():require(r['authority_class']==whitelist['authority_by_id'][i],'Root authority class: '+i)
    parents={q['commitment_id']for q in read('campaign-code/theory375/execution-scope-v1.json')['questions']}
    require(len(parents)==63 and all(r['parents'] and set(r['parents'])<=parents for r in records),'Original registered parent scope')
    handoff=read('campaign-code/theory375/root/residual-handoff-v1.json')
    links={r['scoped_record']:r for r in handoff['rows']}
    require(set(links)==set(scoped) and len(links)==len(handoff['rows']),'Every scoped result has exact residual')
    generated=set()
    for i,r in scoped.items():
        link=links[i];q=pending[link['pending_record']]
        require(link['literal_remaining_operand']==q['remaining_operand']==r['remaining_operand'],'Literal remaining-operand equality: '+i)
        require(q['parents']==r['parents'] and q['authority_class']=='accepted-research-question','Residual receiver/authority: '+i)
        if 'parent_scoped_record'in q:
            require(q['parent_scoped_record']==i and q['statement']==r['remaining_operand'] and q['guards']==r['guards'] and q['evidence']==r['evidence'],'Generated exact residual: '+i)
            generated.add(q['id'])
        else:
            require(q['original_advisory_record'].get('local_input')==i,'Existing distinct residual reuse: '+i)
    require(set(r['id']for r in records)-generated==set(whitelist['accepted_record_ids']),'Explicit accepted set plus generated exact residuals')
    require(set(handoff['standalone_pending'])==set(pending)-{l['pending_record']for l in links.values()},'Standalone new leads persisted')
    freeze=read('campaign-code/theory375/root/reviewed-mathematics-freeze-v1.json')
    require(freeze['root_adjudicated'] is True and freeze['unresolved_blocking_issues']==[] and freeze['automatic_promotions']==0,'Root mathematics freeze')
    for p in freeze['reviews']+freeze['review_seals']+freeze['corrective_evidence']+freeze['lane_advisories']+[freeze['root_mathematical_adjudication']]:checked(p,True)
    return dict(status='PASS',cumulative_records=len(all_rows),cumulative_scoped=pub['cumulative_scoped'],cumulative_pending=pub['cumulative_pending'],new_records=len(records),new_scoped=len(scoped),new_pending=len(pending),literal_residuals=len(links),new_generated_residuals=len(generated),existing_distinct_residuals_reused=len(links)-len(generated),registered_parents=63,mathematical_authority_reassessed=False)

def works_trajectory():
    w=read('theory375-work-evidence-manifest-v1.json')
    require(w['parent']['path']=='theory374-work-evidence-manifest-v1.json','Current work parent tip')
    checked(w['parent'],True);checked(w['publication'],True)
    require({p['path']for p in w['works']}=={f'work-{n}.md'for n in range(41929,41933)},'Fresh work IDs')
    union=[]
    for p in w['works']:
        checked(p,True);n=Path(p['path']).stem.split('-')[1]
        ev=read(f'evidence/Theory375-work-{n}-v1.json');union.extend(ev['records'])
        for q in ev['evidence']+ev['reviews']+[ev['admission']]:checked(q,True)
    expected={r['id']for r in read('atlas-deltas/theory375/reviewed-records-v1.json')['records']}
    require(len(union)==len(set(union)) and set(union)==expected,'Fine-grain work family coverage')
    t=read('campaign-code/theory375/trajectory/manifest-v1.json')
    require(t['parent']['path']=='campaign-code/theory374/trajectory/manifest-v1.json','Trajectory parent tip')
    for p in [t['parent'],t['dataset'],t['model_card']]:checked(p,True)
    data=read(t['dataset']['path']);require(data['parent']==t['parent'],'Trajectory data parent')
    require(len(data['rows'])==len(expected) and {r['record_id']for r in data['rows']}==expected,'All current canonical references')
    require(all(r['evaluation_only'] is True and r['independent_training_episode'] is False and r['native_transition_inferred'] is False for r in data['rows']),'Trajectory authority')
    card=read(t['model_card']['path']);checked(card['current_evaluation'],True)
    require(t['ESS']==0 and t['prototype_ESS']==1 and t['readiness_gate'] is False and card['training'] is False and card['learned_inference'] is False and card['RL'] is False and card['return_conditioning'] is False,'Readiness/training boundary')
    return dict(status='PASS',work_ids=list(range(41929,41933)),work_parent='Theory374-v1',trajectory_parent='Theory374-v1',trajectory_references=len(data['rows']),training_ESS=0,prototype_ESS=1,readiness_gate=False)

def halo_chronology():
    h=read('halo-deltas/theory375/manifest.json')
    require(len(h['conditioned'])==1 and h['conditioned'][0]['path']=='campaign-code/theory375/review-geometry/conditioned-halo-v1.json','Actual fresh conditioned packet path')
    for p in [h['blind'],h['blind_adjudication'],h['inhouse_lineage_conditioned_comparison']]+h['conditioned']+h['reviews']:checked(p,True)
    c=read(h['conditioned'][0]['path']);checked(c['blind_packet']);checked(c['blind_seal'])
    blind=read(c['blind_packet']['path']);seal=read(c['blind_seal']['path'])
    require(datetime.fromisoformat(c['utc'])>datetime.fromisoformat(seal['sealed_utc']),'Blind then conditioned chronology')
    bs={r['client_id']:r for r in blind['clients']};cs={r['client_id']:r for r in c['clients']}
    expected={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
    require(set(bs)==set(cs)==set(h['clients'])==expected,'Four actual standing clients')
    total=0
    for name,row in cs.items():
        actual=checked(row['baseline_spec']);old=checked(bs[name]['client_spec_pin'])
        require(PINS[actual]==PINS[old],'Standing byte pin changed from blind: '+name)
        spec=read(actual)
        require(row['baseline_digest']==bs[name]['declared_client_digest']==spec['digest'],'Client semantic digest: '+name)
        require(row['residual_before']==row['residual_after'] and row['unchanged_client_digest_verified'] is True,'Client hard residual boundary: '+name)
        hard={r['id']:r for r in row['all_hard_obligations']}
        require(set(hard)=={r['id']for r in spec['hard_obligations']},'Full client hard gates: '+name)
        require(all(v['status']=='OPEN' and not v['discharge_certificates']for v in hard.values()),'No discharge: '+name)
        require(all(v['status']=='open'for v in spec['hard_obligations']),'Original hard statuses: '+name)
        require(row['native_checker_calls']==row['native_actions']==row['Source_boots']==0,'No imaginary native execution: '+name)
        total+=len(hard)
    require(total==c['hard_gates_open']==15 and c['hard_discharges']==h['hard_gates_closed']==0,'Total hard gates remain open')
    s=read('theory375-source-context-manifest-v1.json')
    for p in s['phase_separated_lane_advisories']+s['fresh_reviews']+s['receiver_and_action_corrections']+[s['current_fullpool_metadata'],s['mathematical_adjudication']]:checked(p,True)
    require([p['path']for p in s['phase_separated_lane_advisories']]==['campaign-code/theory375/'+l+'/advisory-v1.json'for l in ['analytic','geometry','integral-history']],'Actual source author packets')
    require('source_before_constructor'not in s and 'Full bulk searches may finish afterwards'in s['source_before_constructor_qualification'],'Source phase qualification')
    for path in ['campaign-code/theory375/analytic/phase-and-source-authority-v1.json','campaign-code/theory375/analytic/afterfeedback-v1-timing-qualification.json','campaign-code/theory375/geometry/before-constructor-seal-v1.json','campaign-code/theory375/integral-history/source-first-receipt-v1.json']:raw(path)
    return dict(status='PASS',standing_clients=sorted(cs),hard_gates_open=15,standing_specs_byte_identical_to_blind=True,source_phase_qualification_present=True,full_bulk_before_choice_inferred=False)

for name,fn in [('configuration_publication',config_publication),('atlas',atlas),('grammar',grammar),('coordinates',coordinates),('reviewed_library_authority',reviewed_library),('work_trajectory_conservation',works_trajectory),('halo_source_chronology',halo_chronology)]:run(name,fn)
raw(str(Path(__file__).relative_to(R)))
for p in list(PINS):raw(p,force=True)
receipt=dict(schema='Theory375IndependentRegistryPinAuthorityAudit-v1',status='PASS'if not BLOCKERS else'FAIL',role='Fresh independent engineering registry and authority-boundary auditor',repository_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),checks=RESULTS,blocking_issues=BLOCKERS,exact_input_pins=[PINS[k]for k in sorted(PINS)],pin_count=len(PINS),inputs_reverified_before_freeze=True,runtime_manual_recipes_run=False,mathematical_coverage_promoted=False,authoritative_writes=0,permitted_advisory_outputs_only=True,commits=0,mirror_writes=0,automatic_promotions=0)
b=json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False).encode()+b'\n';require(len(b)<100_000_000,'Receipt size')
require(not OUT.exists(),'Append-only output already exists');OUT.write_bytes(b)
print(json.dumps(dict(status=receipt['status'],checks=list(RESULTS),blockers=BLOCKERS,pins=len(PINS),receipt=str(OUT.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest()),sort_keys=True),flush=True)
'''
out=D/'registry_audit_v1.py';assert not out.exists();out.write_text(body)
print(str(out.relative_to(R)))
