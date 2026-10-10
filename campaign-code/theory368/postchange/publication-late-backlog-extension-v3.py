"""Inactive pure late-question extension of the unpublished 78-output plan.

No installer, CLI, Source/index import, global write or scientific promotion.
Root alone supplies closed-owner evidence and the exact execution seal.
"""
from __future__ import annotations
import copy
import hashlib
import json
import re

COLS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
FINAL = 'atlas-deltas/theory368/atlas/manifest.json'
HISTORY = 'atlas-deltas/theory368/atlas/source-reopening-manifest-v2.json'
CONTEXT = 'theory368-question-context-v1.json'
HISTORY_CONTEXT = 'theory368-question-context-source-reopening-v2.json'
PUBLICATION = 'theory368-publication.json'
HISTORY_PUBLICATION = 'theory368-publication-source-reopening-v2.json'
ORIGINAL_PUBLICATION = 'campaign-code/theory368/postchange/publication-late-backlog-original-combined-publication-v1.json'
QUALIFICATION = 'theory368-late-discovery-history-routing-qualification-v1.json'
BACKLOG = 'theory368-late-discovery-backlog-v1.json'
SUCCESSOR = 'theory368-late-discovery-successor-extension-v1.json'
GUARDS = {'coefficient', 'domain', 'branch', 'orientation', 'grading', 'variance',
          'effectivity', 'functoriality', 'native_realization'}
EXPECTED_IDS = [
 't368-later-Nielsen-marked-connection-fullmetric-Gamma-intertwiner',
 't368-later-actual-ruled-surface-nonlinear-third-jet-quotient',
 't368-later-completed-Heisenberg-class3-augmentation-section-obstruction']
OLD_COUNTS = dict(nodes=136, edges=276, higher_cells=0, proof_routes=115, residual_signatures=115)
LATE_COUNTS = dict(nodes=3, edges=16, higher_cells=0, proof_routes=3, residual_signatures=3)

#Exact already frozen prepublication Source inputs; no success is inferred.
SOURCE293_INPUT_PINS = {
    "freeze": {
        "bytes": 1736,
        "path": "campaign-code/theory368/scope-design/runs/full-source-v1/freeze.json",
        "sha256": "a7b4767cc2e95e33c4d1d2b531c8849f8fe0e8dc1c64d169b586e67e4b60c628"
    },
    "portfolio": {
        "bytes": 951507,
        "path": "campaign-code/theory368/scope-design/prospective-portfolio-v2.json",
        "sha256": "2c3dac7cebbe319ddfc064aa2e3c0d9683cfd36083744b034686cb04a30cc96d"
    },
    "ready": {
        "bytes": 4200,
        "path": "campaign-code/theory368/scope-design/source-ready-v2.json",
        "sha256": "cffb9768372eb198d8c525c03be0e936efb77f194ffe413fabbfd6a2ba3e9e09"
    },
    "runtime_configuration": {
        "bytes": 12241,
        "path": "theory368-prepublication-search-configuration-v1.json",
        "sha256": "57ac7ce8499b4df341d846a9855d6ff9c4a67689e015223269127f0b672ea5fd"
    },
    "runtime_review": {
        "bytes": 5051,
        "path": "campaign-code/theory368/root/runtime-review-v1.json",
        "sha256": "d11a4f739be30c8f1730b8edf186c6d6c7c204766fc8da022ad9423044c4b3a5"
    }
}

def require(value, message):
    if not value: raise ValueError(message)

def canonical(obj, ascii=True):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=ascii, allow_nan=False).encode()

def digest(obj, ascii=True): return hashlib.sha256(canonical(obj, ascii)).hexdigest()
def data(obj): return (json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=True, allow_nan=False)+'\n').encode()
def pin(path, raw): return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def verified(ref, read_bytes):
    require(isinstance(ref, dict) and isinstance(ref.get('path'), str) and
            re.fullmatch('[0-9a-f]{64}', ref.get('sha256', '')), 'Exact physical pin required')
    raw = read_bytes(ref['path'])
    require(isinstance(raw, bytes) and pin(ref['path'], raw) == ref, 'Changed physical pin: '+ref['path'])
    return raw

def pinned_object(obj, ref, read_bytes):
    require(json.loads(verified(ref, read_bytes)) == obj, 'Supplied object differs from pin')

def physical_refs(obj, address=''):
    if isinstance(obj, dict):
        if isinstance(obj.get('path'), str) and isinstance(obj.get('sha256'), str):
            yield address, obj
        if isinstance(obj.get('path'), str) and isinstance(obj.get('file_sha256'), str):
            yield address, dict(path=obj['path'], sha256=obj['file_sha256'])
        if isinstance(obj.get('parent_manifest'), str) and isinstance(obj.get('parent_manifest_sha256'), str):
            yield address, dict(path=obj['parent_manifest'], sha256=obj['parent_manifest_sha256'])
        for key, child in obj.items():
            yield from physical_refs(child, address+'/'+key.replace('~','~0').replace('/','~1'))
    elif isinstance(obj, list):
        for i, child in enumerate(obj): yield from physical_refs(child, address+'/'+str(i))

def object_pointer(obj, address):
    for key in address.split('/')[1:]:
        key = key.replace('~1','/').replace('~0','~')
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj

def full_ref(container, address, obj):
    return dict(manifest=copy.deepcopy(container), json_pointer=address,
                canonical_sha256=digest(obj, False), full_record_preserved=True)

def validate_admission(descriptor, descriptor_pin, admission, admission_pin, read_bytes):
    require(descriptor.get('schema') == 'Theory368RootLateDiscoveryBacklog-v1' and
            descriptor.get('adjudicated_by') == 'root' and descriptor.get('automatic_promotions') == 0,
            'Exact root pending backlog required')
    require(admission.get('schema') == 'Theory368RootLateDiscoveryQuestionAdmission-v1' and
            admission.get('adjudicated_by') == 'root' and admission.get('automatic_promotions') == 0 and
            admission.get('admission_kind') == 'persistent-pending-questions-only', 'Root question-only admission required')
    require(admission.get('descriptor') == descriptor_pin and
            admission.get('source_packet') == descriptor.get('source_packet'), 'Admission does not bind exact descriptor/source packet')
    pinned_object(descriptor, descriptor_pin, read_bytes)
    pinned_object(admission, admission_pin, read_bytes)
    verified(descriptor['source_packet'], read_bytes)
    for ref in admission.get('evidence', []): verified(ref, read_bytes)
    for field in ['independent_nielsen_review', 'independent_nielsen_derivation']:
        if field in admission: verified(admission[field], read_bytes)
    containers={}
    qs = descriptor.get('questions', [])
    require([q.get('id') for q in qs] == EXPECTED_IDS, 'Exact three admitted late questions/order required')
    require(admission.get('accepted_lead_digests') == {q['id']:digest(q) for q in qs} and
            admission.get('accepted_lead_digests_utf8') == {q['id']:digest(q, False) for q in qs},
            'Changed exact admitted late question payload')
    require(admission.get('accepted_questions') == 3 and admission.get('accepted_parent_bindings') == 16 and
            admission.get('science48_inventory_unchanged') is True, 'Wrong admitted inventory')
    require(descriptor.get('counts') == dict(new_native_ports=0,new_scientific_results=0,new_source_cards=0,
            new_written_contracts=0,parent_bindings=16,questions=3), 'Late backlog may only append questions')
    pairs=set()
    for q in qs:
        verified(q['proof'], read_bytes); verified(q['exact_receipt'], read_bytes)
        require(q.get('status') == 'pending' and q.get('authority_class') == 'pending-research-question' and
                q.get('adjudicated_by') == 'root' and q.get('semantic_executable') is False and
                q.get('source_theorem_imported') is False and q.get('full_parent_closed') is False and
                q.get('broader_parent_closed') is False and q.get('new_native_ports') == 0 and
                q.get('automatic_promotions') == 0 and q.get('remaining_debt'), 'Promoted or incomplete late question')
        require(set(q.get('guards',{})) == GUARDS and all(q['guards'].values()), 'All nine exact question guards required')
        for b in q['parent_bindings']:
            pair=(q['id'],b['commitment_id'])
            require(pair not in pairs and b.get('parent_closed') is False and b.get('automatic_promotions') == 0 and
                    b.get('next_probe') and b.get('receiver_interpretation') and
                    set(b.get('guards',{})) == GUARDS and all(b['guards'].values()), 'Invalid exact late parent binding')
            pairs.add(pair)
            #The late packet preserves the execution-scope ASCII parent pins;
            #the publisher context and new continuity refs use UTF8 canonical JSON.
            for key, ascii_mode in [('original_parent',True),('base_context_ref',False)]:
                ref=b[key]; manifest_key=(ref['manifest']['path'],ref['manifest']['sha256'])
                if manifest_key not in containers:
                    containers[manifest_key]=json.loads(verified(ref['manifest'],read_bytes))
                original=object_pointer(containers[manifest_key],ref['json_pointer'])
                require(digest(original,ascii_mode) == ref['canonical_sha256'] and ref.get('full_record_preserved') is True,
                        'Changed exact original parent/context record')
                require(original.get('commitment_id') == b['commitment_id'] and original.get('question') == b['original_question'] and
                        original.get('completion_test') == b['original_completion_test'], 'Original parent test/question differs')
    require(len(pairs) == 16, 'All16 unique binding pairs required')
    return qs

def validate_execution(descriptor_pin, admission_pin, closed, closed_pin, seal, seal_pin, read_bytes):
    pinned_object(closed,closed_pin,read_bytes); pinned_object(seal,seal_pin,read_bytes)
    expected, actual=closed.get('expected_source_owner_ids'), closed.get('closed_source_owner_ids')
    require(closed.get('schema') == 'Theory368RootClosedSourceOwners-v1' and closed.get('attested_by') == 'root' and
            closed.get('active_source_owner_count') == 0 and closed.get('all_expected_owners_closed') is True and
            isinstance(expected,list) and isinstance(actual,list) and expected and
            all(isinstance(x,str) and x for x in expected+actual) and len(expected)==len(set(expected)) and
            len(actual)==len(set(actual)) and set(expected)==set(actual), 'Actual complete closed-owner inventory required')
    require(seal.get('schema') == 'Theory368RootLateBacklogExecutionSeal-v1' and seal.get('attested_by') == 'root' and
            seal.get('automatic_promotions') == 0 and seal.get('publication_plan_authorized') is True and
            seal.get('actual_global_publication') is False and
            seal.get('descriptor') == descriptor_pin and seal.get('admission') == admission_pin and
            seal.get('closed_owners_receipt') == closed_pin and seal.get('full_source293') == closed.get('full_source293'),
            'Actual exact root late execution seal required')
    full=json.loads(verified(closed['full_source293'],read_bytes))
    require(full.get('schema') == 'Theory368CompactProspectivePortfolio-v1:ExecutionReceipt' and
            full.get('status') == 'PASS' and full.get('request_count') == full.get('expected_request_count') == 293 and
            full.get('all_actual_owners_closed') is True and
            full.get('all_frozen_requests_executed_with_complete_branch_capture') is True and
            full.get('automatic_promotions') == 0 and
            full.get('native_checker_calls') == full.get('native_constructor_calls') == 0 and
            full.get('uncaptured_branches') == 0 and
            full.get('actual_backend') == 'theory368_batch_planned_live_search' and
            not full.get('pending_request_ids') and not full.get('unexpected_error_branches') and
            len(full.get('requests',[])) == 293 and len({r['request_id'] for r in full['requests']}) == 293,
            'Actual complete qualified full293 receipt required')
    require(full.get('portfolio') == SOURCE293_INPUT_PINS['portfolio'] and
            full.get('freeze') == SOURCE293_INPUT_PINS['freeze'] and
            full.get('runtime_configuration') == SOURCE293_INPUT_PINS['runtime_configuration'] and
            full.get('runtime_review') == SOURCE293_INPUT_PINS['runtime_review'],
            'Full293 does not bind the exact frozen actual v2 runtime inputs')
    frozen = {key:json.loads(verified(ref,read_bytes)) for key,ref in SOURCE293_INPUT_PINS.items()}
    portfolio, freeze = frozen['portfolio'], frozen['freeze']
    expected_ids = [r['request_id'] for r in portfolio['requests']]
    require(portfolio.get('request_count') == len(expected_ids) == len(set(expected_ids)) == 293 and
            [r['request_id'] for r in full['requests']] == expected_ids,
            'Full293 must retain the exact ordered original v2 request inventory')
    require(freeze.get('schema') == 'Theory368CompactProspectivePortfolio-v1:ExecutionFreeze' and
            freeze.get('automatic_promotions') == 0 and
            all(freeze.get(key) == SOURCE293_INPUT_PINS[key] for key in
                ('portfolio','ready','runtime_configuration','runtime_review')) and
            freeze.get('scope') == portfolio['authoritative_scope'] and
            freeze.get('complete_contexts') == portfolio['complete_retained_contexts'],
            'Full293 freeze does not bind the qualified complete original contexts')
    ready, cfg, review = frozen['ready'], frozen['runtime_configuration'], frozen['runtime_review']
    require(ready.get('authorized_by') == '/root' and ready.get('portfolio') == SOURCE293_INPUT_PINS['portfolio']['path'] and
            all(ready.get(key) is True for key in ('root_ready','blind_ready','source_runner_authorized',
                'immutable_inputs_and_code_reviewed','optimized_runtime_reviewed')) and
            ready.get('runtime_configuration') == SOURCE293_INPUT_PINS['runtime_configuration'] and
            ready.get('runtime_review') == SOURCE293_INPUT_PINS['runtime_review'] and
            cfg.get('backend') == full['actual_backend'] and
            cfg.get('current_context_publication') == 'theory367-publication.json' and
            cfg.get('default_search_changed') is False and
            review.get('adjudicated_by') == 'root' and review.get('status') == 'PASS' and
            review.get('runtime_configuration') == SOURCE293_INPUT_PINS['runtime_configuration'] and
            review.get('default_search_changed') is False and
            review.get('native_rules') == 427 and review.get('native_interfaces') == 439 and
            all(doc.get('automatic_promotions') == 0 for doc in (ready,cfg,review)),
            'Frozen Source293 readiness/runtime qualification changed')

def extend_unpublished_late_plan(combined_out, combined_report, current, combined_target,
                                descriptor, descriptor_pin, admission, admission_pin, closed_owners,
                                closed_owners_pin, root_execution_seal, root_execution_seal_pin,
                                read_bytes, path_exists):
    """Only constructs returned bytes. Root installation remains a separate act."""
    require(len(combined_out)==78 and combined_report.get('authoritative_publication') is False and
            combined_report.get('global_writes') == 0 and current.get('atlas') == FINAL and
            not path_exists(FINAL), 'Only the unpublished combined78 plan may extend')
    qs=validate_admission(descriptor,descriptor_pin,admission,admission_pin,read_bytes)
    validate_execution(descriptor_pin,admission_pin,closed_owners,closed_owners_pin,
                       root_execution_seal,root_execution_seal_pin,read_bytes)
    old_manifest=json.loads(combined_out[FINAL]); old_context=json.loads(combined_out[CONTEXT])
    old_pub=json.loads(combined_out[PUBLICATION])
    require(old_manifest['target_semantic_digest'] == digest(combined_target) and
            combined_target['new_counts'] == OLD_COUNTS and old_context['counts']['total_contexts']==1019 and
            len(old_context['rows'])==63 and len(old_context['source_reopening_questions'])==4 and
            old_pub.get('total_scoped_scientific_records')==48 and old_pub.get('source_cards')==38 and
            old_pub.get('written_contracts')==76 and old_pub.get('total_question_nodes')==67 and
            old_pub.get('grammar_added')==44 and old_pub.get('coordinates_added')==20,
            'Wrong combined scientific/context inventory')
    require(all(old_manifest['collections'][c]['target_length']==len(combined_target[c]) for c in COLS),
            'Wrong combined collection lengths')
    old_pins={FINAL:pin(FINAL,combined_out[FINAL]),CONTEXT:pin(CONTEXT,combined_out[CONTEXT])}
    incoming=[]
    for path,raw in combined_out.items():
        try: obj=json.loads(raw)
        except (ValueError,UnicodeDecodeError):
            try: objects=[json.loads(row) for row in raw.splitlines() if row.strip()]
            except (ValueError,UnicodeDecodeError): continue
            obj=objects
        for address, ref in physical_refs(obj):
            if ref['path'] in old_pins:
                require(ref.get('sha256')==old_pins[ref['path']]['sha256'], 'Unexpected stale canonical SHA')
                require(ref.get('bytes')==old_pins[ref['path']]['bytes'], 'Wrong replaced canonical byte-count')
                require(path==PUBLICATION and address in {'/final_atlas','/question_context'},
                        'Incoming immutable SHA to replaced canonical artifact: '+path+address)
                incoming.append(dict(artifact=path,json_pointer=address,old_pin=copy.deepcopy(ref)))
    out=dict(combined_out)
    out[HISTORY]=combined_out[FINAL]; out[HISTORY_CONTEXT]=combined_out[CONTEXT]
    out[ORIGINAL_PUBLICATION]=combined_out[PUBLICATION]
    historical=copy.deepcopy(old_pub); rewrites=[]
    #Named root-reviewed whitelist; no recursive rewriting of arbitrary evidence.
    for field,oldpath,newpath in [('final_atlas',FINAL,HISTORY),('question_context',CONTEXT,HISTORY_CONTEXT)]:
        if isinstance(historical.get(field),dict) and historical[field].get('path')==oldpath:
            require(historical[field].get('sha256')==old_pins[oldpath]['sha256'] and
                    historical[field].get('bytes')==old_pins[oldpath]['bytes'], 'Historical physical pin differs')
            before=copy.deepcopy(historical[field]); historical[field]['path']=newpath
            rewrites.append(dict(json_pointer='/'+field,before=before,after=copy.deepcopy(historical[field])))
    stripped=lambda obj:{k:v for k,v in obj.items() if k not in {'final_atlas','question_context'}}
    require(stripped(historical)==stripped(old_pub), 'Unapproved historical publication payload changed')
    out[HISTORY_PUBLICATION]=data(historical)
    qualification=dict(schema='Theory368LateHistoryRoutingQualification-v1',adjudicated_by='root',
        root_admission=admission_pin,root_execution_seal=root_execution_seal_pin,
        original_uninstalled_candidate=pin(ORIGINAL_PUBLICATION,out[ORIGINAL_PUBLICATION]),
        original_candidate_status='UNINSTALLED historical candidate; original canonical pins superseded; not an authoritative publication.',
        rebased_historical_publication=pin(HISTORY_PUBLICATION,out[HISTORY_PUBLICATION]),
        manifest_preserved_exactly=pin(HISTORY,out[HISTORY]),context_preserved_exactly=pin(HISTORY_CONTEXT,out[HISTORY_CONTEXT]),
        named_pin_rewrites=rewrites,all_other_historical_fields_identical=True,
        original_candidate_not_in_active_manifest_or_publication_chain=True,automatic_promotions=0)
    out[QUALIFICATION]=data(qualification)
    backlog=dict(schema='Theory368RootLateDiscoveryBacklogPublication-v1',adjudicated_by='root',
        descriptor=descriptor_pin,root_admission=admission_pin,source_packet=descriptor['source_packet'],
        closed_owners_receipt=closed_owners_pin,root_execution_seal=root_execution_seal_pin,
        questions=copy.deepcopy(qs),counts=copy.deepcopy(descriptor['counts']),work=41897,
        semantic_executable=False,new_native_ports=0,new_scientific_results=0,new_source_cards=0,
        full_parent_closed=False,automatic_promotions=0)
    out[BACKLOG]=data(backlog); bp=pin(BACKLOG,out[BACKLOG])
    out[SUCCESSOR]=data(dict(schema='Theory368LateDiscoverySuccessorExtension-v1',adjudicated_by='root',
        backlog=bp,root_admission=admission_pin,questions=copy.deepcopy(qs),facet_count=3,
        parent_bindings=16,complete_successor_integration_required=True,automatic_promotions=0))
    context=copy.deepcopy(old_context)
    context.update(source_reopening_context=pin(HISTORY_CONTEXT,out[HISTORY_CONTEXT]),
        late_discovery_backlog=bp,late_discovery_questions=copy.deepcopy(qs),
        late_discovery_successor_extension=pin(SUCCESSOR,out[SUCCESSOR]))
    context['source_reopening_counts']=copy.deepcopy(old_context['counts'])
    context['counts'].update(late_discovery_questions=3,late_discovery_parent_bindings=16,
        new_facets=old_context['counts']['new_facets']+3,
        new_facet_parent_bindings=old_context['counts']['new_facet_parent_bindings']+16,total_contexts=1035)
    out[CONTEXT]=data(context)
    parents={r['commitment_id']:r for r in old_context['rows']}
    ids={n['id'] for n in combined_target['nodes']}; new={c:[] for c in COLS}
    for qi,q in enumerate(qs):
        node=q['id']; guards=[k+': '+v for k,v in sorted(q['guards'].items())]
        qref=full_ref(bp,'/questions/'+str(qi),q)
        new['nodes'].append(dict(id=node,name=q['question'],rank=1,lineage='theory368',carrier=BACKLOG,evidence=bp,
            question=q['question'],status='pending late-discovery question',authority_class='pending-research-question',
            semantic_executable=False,executor=None,guards=guards,remaining_debt=q['remaining_debt'],
            full_question=qref,root_admission=admission_pin,full_parent_closed=False,automatic_promotions=0))
        for bi,b in enumerate(q['parent_bindings']):
            p=parents.get(b['commitment_id']); parentid='t368-question-'+b['commitment_id']
            require(p and parentid in ids and p['question']==b['original_question'] and
                    p['completion_test']==b['original_completion_test'], 'Missing exact current parent receiver')
            new['edges'].append(dict(id='t368-e-late-'+node+'-parent-'+b['commitment_id'],source=parentid,target=node,
                kind='guarded-late-discovery-question',evidence=bp,parent_binding=copy.deepcopy(b),
                full_parent_binding=full_ref(bp,'/questions/'+str(qi)+'/parent_bindings/'+str(bi),b),
                guards=[k+': '+v for k,v in sorted(b['guards'].items())],authority_class='pending-research-question',semantic_executable=False,
                source_theorem_imported=False,automatic_promotions=0))
        new['proof_routes'].append(dict(id='T368-ROUTE-late-'+node,carrier=BACKLOG,evidence=bp,full_question=qref,
            status='pending question/probe provenance; no new scientific result',authority_class='guarded-proposal',
            construction_defined=False,semantic_executable=False,root_admission=admission_pin,automatic_promotions=0))
        new['residual_signatures'].append(dict(id='T368-RESIDUAL-late-'+node,carrier=node,observer='exact retained receiver question',
            kernel=q['remaining_debt'],status='open',guards=guards,falsifier=q['falsifier'],
            parent_bindings=copy.deepcopy(q['parent_bindings']),full_parent_closed=False,automatic_promotions=0))
    require({c:len(new[c]) for c in COLS}==LATE_COUNTS,'Wrong late atlas delta counts')
    for c in COLS:
        require(len({r['id'] for r in combined_target[c]+new[c]})==len(combined_target[c])+len(new[c]),'Atlas id collision')
    ep='evidence/Theory368-work-41897-v1.json'; wp='work-41897.md'
    out[ep]=data(dict(schema='Theory368LateFeedbackRecoveryEvidence-v1',work=41897,backlog=bp,
        question_ids=[q['id'] for q in qs],root_admission=admission_pin,
        authority='One coherent pending late-feedback recovery group; no new scientific result or independent training family.',
        source_theorem_imported=False,automatic_promotions=0))
    out[wp]=('# Work 41897 — Retained late-feedback questions\n\nThree root-admitted pending questions retain all16 exact parent bindings. '
        'The existing48 scientific records and broader completion tests keep their authority.\n\n[Backlog]('+BACKLOG+'). '
        '[Evidence]('+ep+'). [Successor extension]('+SUCCESSOR+').\n\n'+
        '\n'.join('- '+q['question'] for q in qs)+'\n').encode()
    overlay={k:copy.deepcopy(v) for k,v in combined_target.items() if k not in COLS}
    phase=overlay['phase_grouped_work_records']
    require(phase['count']==25 and phase['last']==41896,'Wrong combined work grouping')
    phase.update(count=26,last=41897); phase['records'].append(dict(work=41897,**pin(wp,out[wp]),evidence=pin(ep,out[ep])))
    overlay.update(parent=HISTORY,work=41897,question_context=CONTEXT,late_discovery_backlog=bp,
        late_discovery_counts=LATE_COUNTS,new_counts={c:OLD_COUNTS[c]+LATE_COUNTS[c] for c in COLS},
        global_counts={c:len(combined_target[c])+len(new[c]) for c in COLS},
        global_frontiers=overlay['global_frontiers']+[r['id'] for r in new['residual_signatures']])
    target={**overlay,**{c:combined_target[c]+new[c] for c in COLS}}; deltas={}; collections={}
    for c in COLS:
        raw=b''.join(canonical(dict(collection=c,ordinal=len(combined_target[c])+i,payload=r))+b'\n' for i,r in enumerate(new[c]))
        p='atlas-deltas/theory368/atlas/late-discovery-'+c+'-v1.jsonl'; out[p]=raw
        deltas[c]=dict(path=p,file_sha256=hashlib.sha256(raw).hexdigest(),record_count=len(new[c]))
        collections[c]=dict(parent_length=len(combined_target[c]),delta_length=len(new[c]),target_length=len(target[c]),
                            target_collection_digest=digest(target[c]))
    out[FINAL]=data(dict(format_version=2,parent_manifest=HISTORY,parent_manifest_sha256=pin(HISTORY,out[HISTORY])['sha256'],
        parent_semantic_digest=digest(combined_target),top_level_overlay=overlay,deltas=deltas,collections=collections,
        target_semantic_digest=digest(target)))
    publication=copy.deepcopy(old_pub)
    publication.update(source_reopening_publication=pin(HISTORY_PUBLICATION,out[HISTORY_PUBLICATION]),
        history_routing_qualification=pin(QUALIFICATION,out[QUALIFICATION]),late_discovery_publication=bp,
        late_discovery_questions=3,late_discovery_parent_bindings=16,total_question_nodes=70,work_addresses=26,
        new_counts=overlay['new_counts'],global_counts=overlay['global_counts'],final_atlas=pin(FINAL,out[FINAL]),
        target_semantic_digest=digest(target),automatic_promotions=0)
    if isinstance(publication.get('question_context'),dict): publication['question_context']=pin(CONTEXT,out[CONTEXT])
    out[PUBLICATION]=data(publication)
    mutable={FINAL,CONTEXT,PUBLICATION}
    require(all(out[p]==raw for p,raw in combined_out.items() if p not in mutable),'An existing frozen output changed')
    require(context['rows']==old_context['rows'] and context['source_reopening_questions']==old_context['source_reopening_questions'],
            'Original context prefix changed')
    for p,raw in out.items():
        require(len(raw)<100_000_000,'Artifact exceeds conservative100MB bound')
        require(not path_exists(p) or read_bytes(p)==raw,'Append-only collision: '+p)
    report=copy.deepcopy(combined_report)
    report.update(status='PASS-root-sealed-late-question-data-only-plan',planned_outputs=len(out),
        planned_output_pins=[pin(p,raw) for p,raw in out.items()],planned_new_counts=overlay['new_counts'],
        global_counts=overlay['global_counts'],target_semantic_digest=digest(target),contexts=1035,total_question_nodes=70,
        work_records=26,last_work=41897,late_discovery_questions=3,late_discovery_parent_bindings=16,
        history_named_pin_rewrites=rewrites,incoming_replaced_canonical_sha_refs=incoming,
        authoritative_publication=False,global_writes=0,Source_owner_instances=0,native_constructor_calls=0,
        explicit_apply_still_required=True,complete_successor_integration_still_required=True,
        largest_new_artifact_bytes=max(map(len,out.values())))
    return out,report,copy.deepcopy(current),target

def extend_successor_questions(whole_successor, descriptor, descriptor_pin, admission, admission_pin, read_bytes):
    """Pure pending continuity projection; root freeze/watch/closure remain pending."""
    qs=validate_admission(descriptor,descriptor_pin,admission,admission_pin,read_bytes)
    out=copy.deepcopy(whole_successor); parents={q['commitment_id']:q for q in out.get('questions',[])}
    require(len(parents)==len(out['questions'])==63,'All63 original parents required')
    require('late_discovery_facets_from_theory368' not in out,'Repeated late successor application forbidden')
    additions={cid:[] for cid in parents}; documentary={cid:[] for cid in parents}
    for qi,q in enumerate(qs):
        qr=full_ref(descriptor_pin,'/questions/'+str(qi),q)
        for bi,b in enumerate(q['parent_bindings']):
            p=parents[b['commitment_id']]
            require(p['question']==b['original_question'] and p['completion_test']==b['original_completion_test'],
                    'Original successor parent question/completion changed')
            require(not any(r.get('facet_id')==q['id'] for r in p.get('current_facet_receiver_interpretations',[])),
                    'Late current facet already present')
            current=dict(facet_id=q['id'],status='pending',authority_class='pending-research-question',
                receiver='; '.join(q['lines']),receiver_interpretation=b['receiver_interpretation'],
                current_remaining_operand=b['next_probe']+' Remaining direction debt: '+q['remaining_debt'],
                receiver_specific_next_probe=b['next_probe'],current_direction_remaining_operand=q['remaining_debt'],
                current_remaining_debt=dict(direction=q['remaining_debt'],broader_original_parent=p['completion_test']),
                guards=copy.deepcopy(b['guards']),direction_guards=copy.deepcopy(q['guards']),all_base_guards_retained=True,
                full_late_question=qr,full_late_parent_binding=full_ref(descriptor_pin,'/questions/'+str(qi)+'/parent_bindings/'+str(bi),b),
                complete_late_question_payload=copy.deepcopy(q),complete_parent_binding_payload=copy.deepcopy(b),
                original_parent=copy.deepcopy(b['original_parent']),original_parent_question=p['question'],
                original_parent_completion_test=p['completion_test'],falsifier=q['falsifier'],
                local_input_authority=q['local_input_authority'],root_admission_review=admission_pin,
                root_adjudicated_scoped_local_facts=[],root_proved_local_facts=[],
                actual_current_watch_refs=None,postpublication_current_watch_status='pending_actual_receipts',
                actual_current_watch_execution_claimed=False,native_realization_pending=True,new_native_ports=0,
                semantic_executable=False,executor=None,source_theorem_imported=False,
                full_parent_closed=False,parent_closed=False,automatic_promotions=0)
            doc=dict(facet_id=q['id'],question=q['question'],remaining_debt=q['remaining_debt'],
                parent_binding=copy.deepcopy(b),full_question=qr,descriptor=descriptor_pin,root_admission=admission_pin,
                guards=copy.deepcopy(b['guards']),direction_guards=copy.deepcopy(q['guards']),status='pending',parent_closed=False,automatic_promotions=0)
            p.setdefault('current_facet_receiver_interpretations',[]).append(current); additions[b['commitment_id']].append(current)
            p.setdefault('late_discovery_facets_from_theory368',[]).append(doc); documentary[b['commitment_id']].append(doc)
    out['late_discovery_facets_from_theory368']=dict(descriptor=descriptor_pin,root_admission=admission_pin,
        facet_count=3,parent_bindings=16,adjudicated_by='root',coverage_checker_still_required=True,automatic_promotions=0)
    for old,new in zip(whole_successor['questions'],out['questions']):
        cid=old['commitment_id']; allowed={'current_facet_receiver_interpretations','late_discovery_facets_from_theory368'}
        require({k:v for k,v in old.items() if k not in allowed}=={k:v for k,v in new.items() if k not in allowed},
                'Existing original parent fields changed')
        for key,extra in [('current_facet_receiver_interpretations',additions[cid]),('late_discovery_facets_from_theory368',documentary[cid])]:
            require(new.get(key,[])==old.get(key,[])+extra,'Existing continuity rows not an exact prefix')
    require({k:v for k,v in out.items() if k not in {'questions','late_discovery_facets_from_theory368'}}==
            {k:v for k,v in whole_successor.items() if k!='questions'},'Nonparent scope fields changed')
    require(sum(map(len,additions.values()))==16,'Operative binding conservation failed')
    return out

def late_question_context(inventory, exact_question):
    """Exact pending-context selector for root metadata wiring; no native port."""
    require(inventory.get('automatic_promotions')==0,'Zero-promotion context required')
    found=[q for q in inventory.get('late_discovery_questions',[]) if exact_question in {q['id'],q['question']} or
           any(b['original_question']==exact_question for b in q['parent_bindings'])]
    return dict(authority='root-admitted pending late question context only',questions=copy.deepcopy(found),
        backlog=copy.deepcopy(inventory.get('late_discovery_backlog')),matching='exact id/question/original parent question',
        semantic_executable=False,automatic_promotions=0)
