"""Bounded administrative guard checks; no publication/service/source execution."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import ast
import copy
import importlib.util
import json
import re
import tempfile

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
OWNER=Path(__file__).resolve().parent
STAGE=ROOT/'campaign-code/theory422/publication-staging/helpers-v1'
ROWS=[]


def pin(path):
    path=Path(path);raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())


def reject(label, fn):
    try:
        fn()
    except (ValueError, AssertionError, FileNotFoundError):
        ROWS.append(dict(case=label,result='REJECTED-AS-REQUIRED'))
    else:
        raise AssertionError('Hostile case accepted: '+label)


def pure(relative,names,namespace=None):
    namespace={} if namespace is None else namespace
    tree=ast.parse((STAGE/relative).read_text())
    nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    assert {n.name for n in nodes}==set(names)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),relative,'exec'),namespace)
    return namespace


def module(relative,name):
    path=STAGE/relative
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result


def main():
    manifest=json.loads((OWNER/'helper-stage-map-v1.json').read_bytes())
    for row in manifest['files']:
        assert pin(ROOT/row['source']['path'])==row['source']
        assert pin(ROOT/row['staged']['path'])==row['staged']
        path=ROOT/row['staged']['path'];ast.parse(path.read_text())
        assert not path.is_symlink() and path.stat().st_nlink==1
    ROWS.append(dict(case='exact-source-and-stage-pins-syntax-no-hardlinks',result='VERIFIED',files=len(manifest['files'])))
    auth=module('publication-prep/campaign_authorization_v1.py','auth422')
    authorization=dict(authorized_campaigns=[418,419,420,421,422],requested_campaign_count=5,campaign_index=5)
    assert auth.validate_batch_authorization(authorization,authorization,authorization)['eligible_for_tool_goal_completion'] is False
    reject('campaign4-index-cannot-authorize-campaign5',lambda:auth.validate_batch_authorization(dict(authorization,campaign_index=4),authorization,authorization))
    reject('successor423-is-not-in-current-authorization',lambda:auth.validate_batch_authorization(dict(authorization,authorized_campaigns=[419,420,421,422,423]),authorization,authorization))
    final=pure('publication-engineering/finish_campaign_v8.py',{'need','zero','final_state_assertions'},{'C':422,'NEXT':423,'re':re})
    flags=['clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor']
    state=dict(campaign=422,successor_campaign=423,automatic_promotions=0,head='a'*40,upstream_head='a'*40,remote_head='a'*40,**{k:True for k in flags})
    result=final['final_state_assertions'](state)
    assert result['goal_complete'] is False and result['eligible_for_tool_goal_completion'] is False and result['enclosing_goal_completion_requires_aggregate_review'] is True
    for key in flags+['remote_head','automatic_promotions','successor_campaign']:
        bad=dict(state);bad[key]=False if key in flags else ('b'*40 if key=='remote_head' else (1 if key=='automatic_promotions' else 422))
        reject('final-state-'+key,lambda bad=bad:final['final_state_assertions'](bad))
    ROWS.append(dict(case='clean-campaign5-still-needs-aggregate-review',result='VERIFIED'))
    for stem,functions in manifest['pending_campaign_local_adapters'].items():
        namespace=pure('publication-prep/'+stem+'.py',set(functions))
        for name in functions:
            function=namespace[name]
            try:
                function(*[None]*function.__code__.co_argcount)
            except ValueError as error:
                assert str(error).startswith('PENDING422:')
                ROWS.append(dict(case='no-predecessor-outcome-reuse-'+name,result='EXPLICIT-PENDING'))
            else:
                raise AssertionError('Pending adapter fabricated a result: '+name)
    evidence=pure('publication-prep/publication_evidence_v2.py',{'need','validate_evidence_roles'},{'re':re,'D':'campaign-code/theory422/'})
    tree=ast.parse((STAGE/'publication-prep/publication_evidence_v2.py').read_text())
    assignment=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ROLES' for t in n.targets))
    exec(compile(ast.Module(body=[assignment],type_ignores=[]),'evidence-role-guidance','exec'),evidence)
    roles={k:dict(path=re.sub(r'-v[1-9][0-9]*\.', '-v7.', p),bytes=1,sha256='0'*64) for k,p in evidence['ROLES'].items()}
    adoption=dict(roles=roles,role_owners={k:r['path'].split('/')[2] for k,r in roles.items()})
    bypath={r['path']:r for r in roles.values()}
    assert evidence['validate_evidence_roles'](adoption,bypath.__getitem__)==roles
    wrong=copy.deepcopy(adoption);wrong['roles']['runtime']=dict(roles['evaluation'])
    reject('evidence-role-substitution',lambda:evidence['validate_evidence_roles'](wrong,bypath.__getitem__))
    wrong=copy.deepcopy(adoption);wrong['roles']['runtime']['bytes']=True
    reject('evidence-boolean-byte-count',lambda:evidence['validate_evidence_roles'](wrong,bypath.__getitem__))
    ROWS.append(dict(case='evidence-later-version-pins-with-correct-owners',result='VERIFIED'))
    versions=module('publication-prep/input_versions_v1.py','versions422')
    with tempfile.TemporaryDirectory(prefix='guard-fixture-',dir=OWNER) as directory:
        root=Path(directory);refs={}
        for role,stem in versions.ROLE_STEMS.items():
            path=f'campaign-code/theory422/root/{stem}-v7.json';target=root/path;target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(json.dumps(dict(automatic_promotions=0,root_adjudicated=True,adjudicated_by='root')))
            raw=target.read_bytes();refs[role]=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
        mapped=dict(schema='Theory422RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs=refs)
        assert versions.validate_role_map(mapped,root)==mapped
        wrong=copy.deepcopy(mapped);wrong['inputs']['selected_records']['sha256']='f'*64
        reject('root-role-map-changed-bytes',lambda:versions.validate_role_map(wrong,root))
        wrong=copy.deepcopy(mapped);wrong['inputs']['selected_records']=copy.deepcopy(refs['successor_portfolio'])
        reject('root-role-map-role-substitution',lambda:versions.validate_role_map(wrong,root))
        wrong=copy.deepcopy(mapped);wrong['automatic_promotions']=False
        reject('root-role-map-boolean-zero',lambda:versions.validate_role_map(wrong,root))
    ROWS.append(dict(case='seven-current-root-roles-accept-positive-later-versions',result='VERIFIED'))
    callable_module=module('publication-prep/callable_metadata_qualification_v1.py','callable422')
    selected_ref=dict(path='campaign-code/theory422/root/selected-records-input-v7.json',bytes=1,sha256='0'*64)
    records=[dict(ordinal=1,id='current-result',callable_services=['current-service'])]
    selected=dict(root_adjudicated=True,records=records)
    qualification=dict(schema='Theory422DirectCandidateMetadataQualification-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,selected_records=selected_ref,metadata_is_registered_service=False,metadata_is_native_constructor=False,selected_records_modified=False,allowed_declarations=[],registered_service_links=[dict(record_id='current-result',service_id='current-service')])
    data={selected_ref['path']:selected,callable_module.QUALIFICATION:qualification}
    fixture_pin=lambda p:selected_ref if p==selected_ref['path'] else dict(path=p,bytes=1,sha256='0'*64)
    def validate_callable():
        return callable_module.validate(records,{'current-service'},selected_ref,data.__getitem__,fixture_pin)
    assert validate_callable()['nonregistered_candidate_declarations']==0
    candidate=dict(entrypoint='candidate.py:construct',native_composable=False,status='candidate-only')
    records[0]['callable_services'].append(candidate)
    reject('unqualified-current-candidate',validate_callable)
    qualification['allowed_declarations']=[dict(ordinal=1,record_id='current-result',declaration=copy.deepcopy(candidate))]
    assert validate_callable()['nonregistered_candidate_declarations']==1
    candidate['native_composable']=True
    reject('candidate-metadata-cannot-become-native',validate_callable)
    candidate['native_composable']=False
    records[0]['callable_services'][0]='unknown-service'
    reject('unknown-registry-service',validate_callable)
    ROWS.append(dict(case='callable-metadata-empty-and-current-qualified-declarations',result='VERIFIED'))
    headers=module('publication-prep/successor_headers_v1.py','headers422')
    tests=[dict(id='test-a',ordinal=1),dict(id='test-b',ordinal=2)]
    contexts=[dict(commitment_id='parent',facet_id=f) for f in ['pending','pending','complete']]
    view=dict(all_historical_pairs=[['parent','pending'],['parent','complete']],operative_pairs=[['parent','pending']],completed_local_pairs=[['parent','complete']])
    sources=dict(source_actions=[dict(source_action_ordinal=0)],additional_source_followups=[dict(id='source-x')])
    probes=dict(rows=[dict(source_kind='literal',source_id=0,consumer_test_ordinal=1),dict(source_kind='supplemental',source_id='source-x',consumer_test_ordinal=2)])
    discovery=dict(questions=[dict(id='question-x',tests=[1,2],mandatory_successor_consumers=True,declared_primary_next_questions_by_consumer={'1':{},'2':{}})])
    qualifications=dict(root_adjudicated=True,automatic_promotions=0,qualifications=[dict(record_id='record-x')])
    variants=dict(rows=[{}]);routing=dict(rows=[{}])
    def derive():
        return headers.derive(tests,contexts,view,['parent'],sources,probes,discovery,qualifications,variants,routing)
    counts=derive();assert counts['active_sources']==2 and counts['discovery_consumer_pairs']==2 and counts['pending_contexts']==2 and counts['completed_contexts']==1
    probes['rows'].append(copy.deepcopy(probes['rows'][0]));reject('duplicate-source-consumer-is-not-new-evidence',derive);probes['rows'].pop()
    probes['rows'][0]['consumer_test_ordinal']=3;reject('unknown-source-consumer',derive);probes['rows'][0]['consumer_test_ordinal']=1
    discovery['questions'][0]['tests'].append(2);reject('duplicate-discovery-consumer',derive);discovery['questions'][0]['tests'].pop()
    discovery['questions'][0]['declared_primary_next_questions_by_consumer'].pop('2');reject('missing-discovery-consumer-record',derive);discovery['questions'][0]['declared_primary_next_questions_by_consumer']['2']={}
    scope=dict(counts=dict(active_sources=999),mathematical_scope='OLD OPENING PROSE',opening_count_semantics='old',current_input_authority_qualification='old')
    documents={};pins={}
    def add(path,value):
        raw=json.dumps(value,sort_keys=True).encode();documents[path]=value;pins[path]=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest());return pins[path]
    portfolio=dict(root_adjudicated=True,automatic_promotions=0,tests=tests)
    for role,value in [('source_followups',sources),('source_consumer_probes',probes),('new_discovery_handoff',discovery),('complete_literal_variants',variants),('complete_receiver_routing',routing)]:
        portfolio[role]=add('fixture/'+role+'.json',value)
    portfolio_ref=add('fixture/portfolio.json',portfolio);qualification_ref=add('fixture/qualifications.json',qualifications)
    view_ref=add('fixture/view.json',view)
    pins['campaign-code/theory422/publication-prep/successor_headers_v1.py']=pin(STAGE/'publication-prep/successor_headers_v1.py')
    draft=dict(primary_frontier='CURRENT ADMITTED SUCCESSOR FRONTIER',successor_campaign=423,successor_opened=False,goal_complete=False,enclosing_goal_still_active=True,operative_binding_view=view_ref)
    actual=headers.qualify(scope,draft,portfolio_ref,qualification_ref,contexts,['parent'],documents.__getitem__,pins.__getitem__)
    assert actual==counts==draft['counts']==draft['actual_final_successor_counts']
    assert draft['mathematical_scope']==draft['primary_frontier'] and draft['historical_theory422_opening_headers']['mathematical_scope']=='OLD OPENING PROSE'
    assert scope['counts']['active_sources']==999
    ROWS.append(dict(case='successor-header-counts-and-prose-derived-before-freeze',result='VERIFIED'))
    # The real opening inventory is an input pin only; no archived campaign replay.
    opening=json.loads((ROOT/manifest['opening_inventory']['path']).read_bytes())
    assert pin(ROOT/manifest['opening_inventory']['path'])==manifest['opening_inventory']
    out=dict(schema='Theory422PublicationHelperGuardValidation-v1',status='PASS-ADMINISTRATIVE-GUARDS-ONLY',
             stage_manifest=pin(OWNER/'helper-stage-map-v1.json'),tests=pin(Path(__file__).resolve()),
             tested_helpers=[row['staged'] for row in manifest['files']],cases=ROWS,
             actual_opening_inventory=manifest['opening_inventory'],actual_opening_counts=opening['counts'],
             publication_ready=False,campaign_local_execution_adapters_pending=manifest['pending_campaign_local_adapters'],
             mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0,
             root_adjudicated=False,publication_commands_run=0,public_commands_run=0,source_files_read=0,
             global_writes=0,goal_mutations=0,successor_opened=False)
    target=OWNER/'helper-guard-validation-v1.json';raw=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode()
    assert not target.exists() or target.read_bytes()==raw,'Do not rewrite sealed validation'
    if not target.exists():target.write_bytes(raw)
    print(json.dumps(dict(status=out['status'],cases=len(ROWS),staged_helpers=len(manifest['files']),publication_ready=False)))


if __name__=='__main__':
    main()
