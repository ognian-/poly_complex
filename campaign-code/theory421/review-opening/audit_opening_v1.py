#!/usr/bin/env python3
"""Independent opening continuity audit; no mathematical or publication authority."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
from collections import Counter
import ast, copy, gzip, importlib.util, json, sys
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
P='campaign-code/theory421/'
checks={};refs={}
def need(ok,msg):
    if not ok: raise AssertionError(msg)
@lru_cache(None)
def pin(path):
    need(type(path) is str and not Path(path).is_absolute() and '..' not in Path(path).parts and str(Path(path))==path,'Noncanonical input')
    p=R/path;need(p.resolve()==p and not p.is_symlink(),'Nonliteral input')
    b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
@lru_cache(None)
def read(path):
    b=(R/path).read_bytes();return json.loads(gzip.decompress(b) if path.endswith('.gz') else b)
def checked(ref):
    need(type(ref) is dict and set(ref)=={'path','bytes','sha256'},'Malformed pin')
    need(type(ref['bytes']) is int and pin(ref['path'])==ref,'Changed pin: '+ref['path'])
    refs[ref['path']]=ref;return read(ref['path'])
def semantic(ref):
    need(ref.get('full_record_preserved') is True,'Truncated semantic reference')
    node=checked(ref['manifest'])
    for k in ref['json_pointer'].strip('/').split('/'):
        k=k.replace('~1','/').replace('~0','~');node=node[int(k)] if isinstance(node,list) else node[k]
    return node

def role_audit(a):
    portfolio=checked(a['root_input_roles']['successor_portfolio']);tests=portfolio['tests']
    need([t['ordinal'] for t in tests]==list(range(1,90)),'Incomplete ordered tests')
    need(len({t['id'] for t in tests})==89,'Duplicate test identity')
    roles=a['role_views'];ownership={};seen=set();all_source=set();all_discovery=set();all_discussion=set()
    source=checked(a['inputs']['source_consumer_probes']);discovery=checked(a['inputs']['new_discovery_handoff'])
    discussion=checked(a['inputs']['mandatory_discussion_supplement'])
    bindings=checked(a['inputs']['complete_binding_handoff'])['rows'];routes=checked(a['inputs']['complete_receiver_routing'])['rows']
    selected=checked(a['inputs']['current_root_qualified_records'])['records']
    for role,v in roles.items():
        need(v['role']==role,'Role mismatch')
        need(len(v['tests'])==len(v['ordinal_list']),'Role test pointer count')
        for n,r in zip(v['ordinal_list'],v['tests']):
            need(n not in ownership,'Duplicate owned test');ownership[n]=role
            need(r['manifest']==a['root_input_roles']['successor_portfolio'] and r['json_pointer']==f'/tests/{n-1}','Wrong role test pointer')
            need(semantic(r)==tests[n-1],'Full original test changed');seen.add(n)
        for x in v['complete_source_consumers']:
            z=semantic(x['full_record']);k=(x['source_kind'],x['source_id'],x['consumer_test_ordinal'])
            need(k==(z['source_kind'],z['source_id'],z['consumer_test_ordinal']) and k[2] in v['ordinal_list'],'Source consumer identity mismatch')
            need(k not in all_source,'Duplicate routed source consumer');all_source.add(k)
        for x in v['complete_current_discovery_consumers']:
            z=semantic(x['complete_current_question']);k=(x['discovery_id'],x['consumer_test_ordinal'])
            need(k[1] in v['ordinal_list'] and isinstance(z,(str,dict)) and z,'Discovery consumer lost')
            need(k not in all_discovery,'Duplicate discovery consumer');all_discovery.add(k)
        for x in v['complete_discussion_consumers']:
            z=semantic(x['full_record']);k=(z['persistent_question_id'],z['consumer_test_ordinal'])
            need(k[1]==x['test_ordinal'] and k[1] in v['ordinal_list'],'Wrong discussion consumer')
            need(k not in all_discussion,'Duplicate discussion consumer');all_discussion.add(k)
    need(seen==set(range(1,90)),'Missing test')
    expected_sources={(x['source_kind'],x['source_id'],x['consumer_test_ordinal']) for x in source['rows']}
    expected_discoveries={(x['id'],int(n)) for x in discovery['questions'] for n in x['declared_primary_next_questions_by_consumer']}
    expected_discussions={(x['persistent_question_id'],n) for x in discussion['commitments'] for n in x['consumer_test_ordinals']}
    need(all_source==expected_sources and len(all_source)==len(source['rows'])==1164,'Full source consumer set changed')
    need(all_discovery==expected_discoveries and len(all_discovery)==5750,'Full discovery consumer set changed')
    need(all_discussion==expected_discussions and len(all_discussion)==54,'Full discussion consumer set changed')
    need(len({(k,s)for k,s,n in all_source})==175 and len({k for k,n in all_discovery})==1047 and len({k for k,n in all_discussion})==5,'Identity inventory differs')
    expected_owned={k:[] for k in roles};expected_watched={k:set() for k in roles};expected_peer={k:[]for k in roles}
    identity=set();guards=0
    for i,(b,r) in enumerate(zip(bindings,routes)):
        key=(b['commitment_id'],b['facet_id']);need(key not in identity,'Duplicate binding');identity.add(key)
        need(key==(r['commitment_id'],r['facet_id']) and b['binding_index']==r['binding_index'] and b['current_array_index']==r['current_array_index']==i,'Binding/routing identity changed')
        owner=r['execution_owner'];need(owner in roles,'Unknown owner')
        expected_owned[owner].append(i);producers={ownership[n] for n in r['current_changed_producer_test_ordinals']}
        for role in producers-{owner}:expected_watched[role].add(i)
        if owner not in producers:expected_peer[owner].append(i)
        need(b['successor_pending'] is True and b['full_parent_closed'] is False and b['facet_closed'] is False,'Opening silently closes original binding')
        old=semantic(b['historical_binding'])
        for key in ('commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input'):
            need(b[key]==old[key],'Original predicate/guard reference changed: '+str(i)+' '+key);guards+=1
        for p in b['current_qualified_producers']:
            need(p['manifest']==a['inputs']['current_root_qualified_records'],'Stale current producer input')
            producer=semantic(p);need(producer['guards'] and producer['full_original_predicate_closed'] is False,'Lost current receiver guards')
    for role,v in roles.items():
        x=v['literal_binding_obligations']
        need(x['owned_literal_binding_indices']==expected_owned[role],'Lost historical owner binding')
        need(set(x['watched_literal_binding_indices'])==expected_watched[role],'Lost watched binding')
        need(x['mandatory_literal_binding_indices']==sorted(set(expected_owned[role])|expected_watched[role]),'Incomplete mandatory owner/watch union')
        need([z['current_array_index']for z in x['peer_only_owned_bindings']]==expected_peer[role],'Lost peer-only owned obligations')
        for z in x['peer_only_owned_bindings']:
            i=z['current_array_index'];need(semantic(z['exact_binding'])==bindings[i] and semantic(z['exact_routing'])==routes[i],'Peer-only pointer changed')
            need(z['own_line_execution_inferred'] is False and z['mathematical_execution_credit']==z['source_execution_credit']==z['automatic_promotions']==0,'Peer-only inferred execution')
    for t in tests:
        s=semantic(t['current_scoped_input_ref'])
        need(s==selected[t['ordinal']-1],'Current root selection ordinal differs')
        need(t['current_qualified_guards']==s['guards'] and t['actual_receiver']==s['actual_receiver'],'Current receiver or guards changed')
        need(t['current_operative_qualification']['current_root_selected']==a['inputs']['current_root_qualified_records'],'Stale current qualification')
        need(t['whole_binding_coverage_from_this_test_alone'] is False and t['broader_parents_remain_open'] is True,'Scope widens test authority')
    return dict(tests=len(tests),pending_bindings=len(bindings),literal_predicate_and_guard_field_comparisons=guards,
       peer_only_owned={k:len(v)for k,v in expected_peer.items()},source_identities=175,source_consumer_pairs=len(all_source),discovery_identities=1047,
       discovery_consumer_pairs=len(all_discovery),discussion_identities=5,discussion_consumer_pairs=len(all_discussion),all_exact_sets_preserved=True)

def main():
    advisory=checked(pin(P+'root/opening-routing-advisory-v1.json'))
    actual=role_audit(advisory);checks['exact_original_guards_and_complete_consumer_routing']=actual
    capture=checked(pin(P+'publication-engineering/predecessor-input-pins-v1.json'));role=capture['roles']
    helpermap=checked(pin(P+'opening-engineering/opening-helper-stage-map-v1.json'))
    for h in helpermap['helpers']:
        checked_source=pin(h['source']['path']);proposed=pin(h['proposed']['path']);installed=pin(h['target'])
        need(checked_source==h['source'] and proposed==h['proposed'],'Stage source or proposal changed')
        need(installed['sha256']==proposed['sha256'] and installed['bytes']==proposed['bytes'],'Installed helper changed')
        before=(R/h['source']['path']).read_text();after=before
        edits=[];lines=before.splitlines(keepends=True);offset=[0]
        for line in lines:offset.append(offset[-1]+len(line))
        seen_literals=set()
        for node in ast.walk(ast.parse(before)):
            if isinstance(node,ast.Constant) and type(node.value) is str and node.value in h['whole_literal_edits']:
                start=offset[node.lineno-1]+len(lines[node.lineno-1].encode()[:node.col_offset].decode())
                end=offset[node.end_lineno-1]+len(lines[node.end_lineno-1].encode()[:node.end_col_offset].decode())
                edits.append((start,end,repr(h['whole_literal_edits'][node.value])));seen_literals.add(node.value)
        need(seen_literals==set(h['whole_literal_edits']),'Unused exact string-constant edit')
        for start,end,value in sorted(edits,reverse=True):after=after[:start]+value+after[end:]
        for edit in h['explicit_block_edits']:
            need(after.count(edit['before'])==edit['occurrences'],'Unexpected exact stage block count');after=after.replace(edit['before'],edit['after'])
        need(after==(R/h['proposed']['path']).read_text(),'Unreviewed helper adaptation')
    checks['seven_exact_declared_helper_adaptations']=len(helpermap['helpers'])
    adoption=checked(role['evidence_adoption']);runtime=checked(role['runtime_role_map'])
    need(set(adoption['roles'])==set(runtime['roles'])|{'root_contracts'} and len(runtime['roles'])==9,'Heterogeneous runtime role set differs')
    kinds={}
    for name,ref in adoption['roles'].items():
        need(pin(ref['path'])==ref,'Adopted evidence bytes changed');refs[ref['path']]=ref
        try:read(ref['path']);kinds[name]='json'
        except json.JSONDecodeError:kinds[name]='non-json-byte-evidence'
    need({k for k,v in kinds.items() if v!='json'}=={'manual'},'Unexpected non-JSON role boundary')
    checks['heterogeneous_adopted_evidence_exact_bytes']=kinds
    quals=checked(role['qualifications'])['qualifications'];registry=checked(role['checked_services'])['services'];cfg=checked(role['configuration'])
    need(len(quals)==len({x['record_id']for x in quals})==369 and len(registry)==293,'Current qualification/service inventory')
    need(cfg['entrypoint']=='apoly/current_atlas_search_417.py','Native frontend changed')
    nativekeys=('native_composition_extension','native_recorder_principal_extension','native_recorder_continuation_extension','native_principal_product_extension')
    nr=cfg['runtime_revision']['native_rules'];ni=cfg['runtime_revision']['native_interfaces']
    need((nr,ni)==(427,439),'Native source counts differ')
    for k in nativekeys:
        x=cfg[k];need(x['automatic_promotions']==x['cross_component_casts']==0 and x['replaces_source_owner'] is False,'Native authority changed');nr+=len(x['rules']);ni+=len(x['interfaces'])
    need((nr,ni)==(436,443),'Native union differs')
    checks['current_authority_boundary']=dict(qualifications=len(quals),services=len(registry),native_source=[427,439],native_union=[nr,ni],native_frontend=cfg['entrypoint'])
    scope=checked(advisory['inputs']['complete_scope']);contexts=checked(advisory['inputs']['complete_context_inventory'])['contexts'];view=checked(scope['operative_binding_view'])
    sys.path.insert(0,str((R/scope['question_resolver']['path']).parent));spec=importlib.util.spec_from_file_location('scope_resolver',R/scope['question_resolver']['path']);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    need(module.context_inventory(scope)['contexts']==contexts,'Complete exact context records changed')
    questions=module.resolve_questions(scope);pending={tuple(x)for x in view['operative_pairs']};completed={tuple(x)for x in view['completed_local_pairs']}
    need(not pending&completed and len(pending)==2272 and len(completed)==158,'Operative partition changed')
    need({(x['commitment_id'],x['facet_id'])for x in contexts}==pending|completed,'Context pair coverage changed')
    active=sum((x['commitment_id'],x['facet_id'])in pending for x in contexts)
    need(len(contexts)==5353 and active==5067 and len(questions)==63 and len({x[1]for x in pending})==557,'Context/facet/parent inventory changed')
    checks['complete_context_and_predicate_partition']=dict(contexts=len(contexts),active_contexts=active,completed_contexts=len(contexts)-active,pending_bindings=len(pending),completed_bindings=len(completed),facets=557,parents=len(questions),exact_context_record_equality=True,historical_header_not_recast_as_current=True)
    # Independent hostile transformations, with actual predecessor inputs kept fixed.
    hostile={}
    def reject(name,mutator):
        obj=copy.deepcopy(advisory);mutator(obj)
        try:role_audit(obj)
        except (AssertionError,KeyError,IndexError,ValueError):hostile[name]=True
        else:raise AssertionError('Hostile was accepted: '+name)
    reject('omit_owned_test',lambda a:a['role_views']['analytic']['tests'].pop())
    reject('omit_source_consumer',lambda a:a['role_views']['analytic']['complete_source_consumers'].pop())
    reject('omit_discovery_consumer',lambda a:a['role_views']['analytic']['complete_current_discovery_consumers'].pop())
    target=next(k for k,v in advisory['role_views'].items()if v['complete_discussion_consumers'])
    reject('omit_discussion_consumer',lambda a:a['role_views'][target]['complete_discussion_consumers'].pop())
    reject('omit_peer_only_owned_binding',lambda a:a['role_views']['analytic']['literal_binding_obligations']['peer_only_owned_bindings'].pop())
    reject('replace_peer_current_array_with_historical_index',lambda a:a['role_views']['analytic']['literal_binding_obligations']['peer_only_owned_bindings'][0].update(current_array_index=2271))
    reject('truncate_full_test_reference',lambda a:a['role_views']['analytic']['tests'][0].update(full_record_preserved=False))
    reject('drop_watched_binding',lambda a:a['role_views']['analytic']['literal_binding_obligations']['watched_literal_binding_indices'].pop())
    reject('infer_peer_only_execution',lambda a:a['role_views']['analytic']['literal_binding_obligations']['peer_only_owned_bindings'][0].update(own_line_execution_inferred=True))
    checks['independent_hostile_omissions_rejected']=hostile
    report=dict(schema='Theory421IndependentOpeningContinuityAudit-v1',status='PASS-ADVISORY-PREOPENING',baseline_commit=advisory['repository_commit'],checks=checks,inputs=list(refs.values()),automatic_promotions=0,root_adjudicated=False,mathematical_execution_credit=0,source_execution_credit=0,source_reads=0,global_writes=0,official_checker_replayed=False,remaining_checks=['Bind root prospective contract, corrected verifier and explicit dependent helper changes, fresh blind packet and actual opening preview before final seal.'],limitations=['An opening routing audit preserves exact receiver questions and guards; it supplies no new mathematics, implementation claim or promotion.','Historical scope count headers and historical per-test qualification pointers are retained; current root-selected v2 and cumulative369 qualification manifests govern execution.'])
    out=D/'preopening-audit-v1.json';need(not out.exists(),'Immutable report already exists');out.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=report['status'],checks=len(checks),pins=len(refs),report=pin(str(out.relative_to(R))))))
if __name__=='__main__':main()
