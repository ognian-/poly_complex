"""Root-only Theory425 opening. Default preview is read-only except owned output.

No mathematical/source credit. Root admission is documentary authorization;
only an explicit --apply --root-only invocation installs reviewed artifacts.
Research/search pointers remain a separate root action after successful install.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import importlib.util
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASELINE = '34321fbae9f68d615ee8d5b54e7eccd189ba6a63'
OWNED = 'campaign-code/theory425/opening-engineering/'
OUT = 'campaign-code/theory425/root/'
DEPENDENCIES = OWNED + 'dependency-pins-v1.json'
CANDIDATE = 'campaign-code/theory424/next-opening-engineering/prepare_next_opening_v1.py'
FINISH = 'campaign-code/theory424/publication-engineering/finish_campaign_v9.py'
CHECKER = 'campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py'
ROLE_COUNTS = {'analytic':25,'geometry':26,'integral-history':32,'root-marking':3,'root-octic':2,'root-runtime':1}
COUNT_MAPPING = {'mandatory_tests':'tests','parents':'parents','bindings':'pending_bindings',
 'facets':'pending_facets','contexts':'historical_contexts','active_contexts':'active_contexts',
 'completed_inputs':'completed_bindings','completed_contexts':'completed_contexts',
 'source_actions':'literal_sources','additional_source_followups':'supplemental_sources',
 'source_identities':'source_identities','source_consumers':'source_consumer_pairs',
 'discovery_identities':'discovery_groups','discovery_consumers':'discovery_consumer_pairs',
 'discussion_questions':'discussion_questions','discussion_consumers':'discussion_consumers',
 'qualifications':'qualifications','literal_variants':'literal_variants'}


def need(ok, message):
    if not ok: raise ValueError(message)


def physical_pin(path, raw):
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())


def blob(path, root=ROOT, commit=BASELINE):
    need(type(path)is str and not path.startswith('-') and '..' not in Path(path).parts,'Noncanonical committed path')
    return subprocess.check_output(['git','show',commit+':'+path],cwd=root,stderr=subprocess.PIPE)


def load_module(name, path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    module=importlib.util.module_from_spec(spec);sys.modules[name]=module
    spec.loader.exec_module(module)
    return module


def checked_dependencies(root=ROOT):
    manifest=json.loads((root/DEPENDENCIES).read_bytes())
    need(manifest['repository_commit']==BASELINE,'Changed dependency baseline')
    for ref in manifest['implementations']:
        raw=(root/ref['path']).read_bytes()
        need(physical_pin(ref['path'],raw)==ref,'Changed dependency: '+ref['path'])
        need(raw==blob(ref['path'],root),'Dependency differs from committed baseline: '+ref['path'])
    return manifest


# Dependencies are verified before executing any imported helper.
checked_dependencies()
C=load_module('theory425_sealed_opening_candidate',CANDIDATE)
L=C.ledger_adapter
T=L.transport
canonical=C.canonical


class Inputs(C.Inputs):
    """Exact pins, baseline equality and invocation-local stat-guarded parsing."""
    def __init__(self,root=ROOT):
        super().__init__(root);self.watched={};self.verified={};self.committed={}
    def raw(self,ref):
        T.valid_pin(ref);target=T.contained(self.root,ref['path']);state=T.metadata(target)
        key=(ref['path'],ref['sha256'],ref['bytes'])
        if key in self.verified:
            need(self.watched[ref['path']]==state,'Input changed during invocation: '+ref['path'])
            return None
        raw=target.read_bytes()
        need(physical_pin(ref['path'],raw)==ref,'Changed physical input: '+ref['path'])
        need(T.metadata(target)==state,'Input changed during read')
        self.watched[ref['path']]=state;self.verified[key]=ref
        if not ref['path'].startswith('campaign-code/theory425/'):
            need(raw==blob(ref['path'],self.root),'Predecessor differs from committed baseline: '+ref['path'])
            self.committed[ref['path']]=ref
        return raw
    def checked(self,ref):
        raw=self.raw(ref);key=(ref['path'],ref['sha256'])
        if key not in self.cache:
            if raw is None:raw=(self.root/ref['path']).read_bytes()
            self.cache[key]=json.loads(gzip.decompress(raw)if ref['path'].endswith('.gz')else raw)
        return self.cache[key]
    def check_tree(self,node):
        if type(node)is dict:
            if set(node)=={'path','bytes','sha256'}:
                path=node['path']
                if Path(path).is_absolute() or '..' in Path(path).parts:
                    registry_path='discovery-frontier/evidence-address-qualifications-v1.json'
                    registry=self.checked(physical_pin(registry_path,blob(registry_path,self.root)))
                    need(registry.get('adjudicated_by')=='root' and registry.get('automatic_promotions')==0,'Unreviewed external evidence qualification')
                    matches=[row for row in registry['entries']if row['original_evidence_ref']==node]
                    need(len(matches)==1,'Unqualified historical external evidence')
                    witness=matches[0]['repository_witness']
                    need(witness['sha256']==node['sha256'] and witness['bytes']==node['bytes'],'Qualified witness differs')
                    self.raw(witness)
                elif path==T.LEGACY:
                    raw=(self.root/path).read_bytes()
                    need(raw==blob(path,self.root),'Frozen legacy bytes changed')
                    need(sha256(raw[:node['bytes']]).hexdigest()==node['sha256'],'Legacy evidence prefix changed')
                else:self.raw(node)
            else:
                for value in node.values():self.check_tree(value)
        elif type(node)is list:
            for value in node:self.check_tree(value)
    def finish(self):
        for path,state in self.watched.items():
            need(T.metadata(T.contained(self.root,path))==state,'Input changed during invocation: '+path)


def exact_source_projection(portfolio,store):
    sources=store.checked(portfolio['source_consumer_probes'])['rows']
    routes=store.checked(portfolio['complete_receiver_routing'])['rows']
    bysource={(row['source_kind'],row['source_id'],row['consumer_test_ordinal']):i for i,row in enumerate(sources)}
    need(len(bysource)==len(sources),'Duplicate source receiver')
    nsource=nliteral=0
    for test in portfolio['tests']:
        ordinal=test['ordinal']
        for row in test['source_specific_consumer_followups']:
            index=bysource[(row['source_kind'],row['source_id'],ordinal)]
            expected=dict(manifest=portfolio['source_consumer_probes'],json_pointer='/rows/'+str(index),full_record_preserved=True)
            need(row['current_result']==expected,'Source current_result projection differs')
            nsource+=1
        expected=[dict(manifest=portfolio['complete_receiver_routing'],json_pointer='/rows/'+str(i),full_record_preserved=True)
                  for i,row in enumerate(routes)if ordinal in row['current_changed_producer_test_ordinals']]
        need(test['complete_literal_binding_obligations']==expected,'Literal obligation projection differs')
        nliteral+=len(expected)
    return dict(source_receiver_projections=nsource,literal_receiver_projections=nliteral)


def predecessor_guards(store,inputs):
    need(inputs['repository_commit']==BASELINE,'Only exact reviewed baseline is admitted')
    refs=inputs['refs'];pointer=store.checked(refs['predecessor_pointer'])
    need((ROOT/refs['predecessor_pointer']['path']).read_bytes()==blob('research-frontier-current.json'),'Predecessor pointer differs from exact committed pointer')
    need((ROOT/'research-frontier-current.json').read_bytes()==blob('research-frontier-current.json'),'Current research pointer changed before opening')
    roles=store.checked(refs['root_input_versions']);scope=store.checked(refs['complete_successor_scope'])
    need(pointer['root_input_versions']==refs['root_input_versions'] and pointer['commitment_scope']==refs['complete_successor_scope'],'Committed root role/scope differs')
    need(pointer['active_goal']==refs['prior_goal'],'Original goal pin changed')
    for ref in roles['inputs'].values():store.checked(ref)
    portfolio=store.checked(roles['inputs']['successor_portfolio'])
    for key,value in portfolio.items():
        if type(value)is dict and set(value)=={'path','bytes','sha256'}:store.check_tree(value)
    need(scope['complete_current_inputs']['portfolio']==roles['inputs']['successor_portfolio'],'Committed successor portfolio role differs')
    need(scope['completed_campaigns_in_batch']==[424],'Completed batch partition changed')
    for key in ('current_validation','actual_clean_closure','current_count_semantics_qualification','current_receiver_coverage','checked_source_services','active_publication','current_manual_validation','protected_effort'):
        store.checked(pointer[key])
    validation=store.checked(pointer['current_validation']);store.check_tree(validation)
    need(validation['status']=='PASS-WITH-EXPLICIT-GUARDS' and validation['goal_complete']is False,'Exact predecessor validation missing')
    need(validation['successor']==refs['complete_successor_scope'] and validation['root_input_versions']==refs['root_input_versions'],'Validation authority chain differs')
    contract=store.checked(validation['publication_contract']);store.check_tree(contract)
    decisions=store.checked(contract['root_publication_decisions']);store.check_tree(decisions)
    # Reuse the actual final424 read-only validation/pin/binding-admission gate.
    # Do not call validate(), which would plan new424 documentary outputs.
    F=load_module('theory425_exact_predecessor_finish',FINISH)
    need(F.verified_validation()==validation,'Verified actual424 validation differs')
    need(F.APPLY is False and not F.PLANNED,'Predecessor guard unexpectedly planned output')
    countq=store.checked(pointer['current_count_semantics_qualification'])
    opening=store.checked(validation['opening_scope'])
    coverage=F.qualified_coverage_counts(countq,store.checked(countq['coverage']),store.checked(countq['qualified_coverage']),F.context_inventory(opening),store.checked(opening['operative_binding_view']),store.checked(roles['inputs']['local_debt_lifecycle']),None)
    need(coverage==validation['context_semantics_counts'],'Frozen qualified coverage projection changed')
    cfg=store.checked(refs['current_search']);services=store.checked(pointer['checked_source_services'])
    need((ROOT/'search-current.json').read_bytes()==(ROOT/refs['current_search']['path']).read_bytes(),'Current search alias changed')
    need((ROOT/'search-manual.md').read_bytes()==(ROOT/refs['current_manual']['path']).read_bytes(),'Current manual alias changed')
    sys.path.insert(0,str(ROOT/'apoly'))
    from checked_source_service_qualified import load
    admitted,_,_,_=load(str(ROOT/'search-current.json'))
    need(admitted==services['services'],'Actual qualified service loader differs')
    capture=F.load_capture();adoption=F.load_adoption(F.read,F.pin)
    runtime=F.runtime_publication_view(F.read,F.pin,adoption,capture)
    native=F.native_publication_view(F.read,F.pin,adoption,capture)
    public=store.checked(validation['public_validation'])
    runtimecounts=F.runtime_with_native_counts(runtime,native,public,capture,adoption)
    need(runtimecounts['current_entrypoint_rule_union']==validation['current_entrypoint_rule_union'] and runtimecounts['current_entrypoint_interface_union']==validation['current_entrypoint_interface_union'],'Native boundary count changed')
    oldportfolio=store.checked(capture['inputs']['portfolio'])
    oldsource=store.checked(oldportfolio['source_followups']);newsource=store.checked(portfolio['source_followups'])
    growthpath='campaign-code/theory424/root/source-growth-admission-v1.json'
    growthref=physical_pin(growthpath,blob(growthpath));growth=store.checked(growthref);store.check_tree(growth)
    L.source_growth_contract(oldsource,newsource,growth,oldportfolio['source_followups'],portfolio['source_followups'],{r['id']for r in store.checked(roles['inputs']['selected_records'])['records']},portfolio['tests'])
    sourcechecks=exact_source_projection(portfolio,store)
    need(inputs['role_test_ordinals']==json.loads(blob('campaign-code/theory424/next-opening-engineering/inputs-template-v1.json'))['role_test_ordinals'],'Changed routing requires separately reviewed adapter')
    need({k:len(v)for k,v in inputs['role_test_ordinals'].items()}==ROLE_COUNTS,'Incomplete six-role partition')
    return dict(status='PASS',committed_baseline=BASELINE,validation=pointer['current_validation'],actual_clean_closure=pointer['actual_clean_closure'],
        qualified_coverage_counts=coverage,checked_service_count=len(admitted),native_rule_union=runtimecounts['current_entrypoint_rule_union'],native_interface_union=runtimecounts['current_entrypoint_interface_union'],**sourcechecks,
        verification='Exact committed predecessor chain; preserved read-only final validation, binding admission, qualified coverage, source-growth predicate, service loader and native boundary. No mathematical reproof.',automatic_promotions=0)


def check_admission(admission,store,inputs_ref):
    need(admission.get('schema')=='Theory425OpeningAdapterAdmission-v1' and admission.get('campaign')==425,'Wrong opening adapter admission')
    need(admission.get('root_adjudicated')is True and admission.get('adjudicated_by')=='root' and admission.get('authorize_opening')is True,'Explicit root opening admission required')
    need(type(admission.get('automatic_promotions'))is int and admission['automatic_promotions']==0,'Opening admission promotion boundary')
    need(admission['repository_commit']==BASELINE and admission['inputs']==inputs_ref,'Opening admission baseline/inputs differ')
    need(admission['implementation']==physical_pin(OWNED+'opening_adapter_v1.py',Path(__file__).read_bytes()),'Opening admission implementation differs')
    need(admission['dependency_pins']==physical_pin(DEPENDENCIES,(ROOT/DEPENDENCIES).read_bytes()),'Opening admission dependencies differ')
    need(admission['materializer']==physical_pin(OWNED+'materialize_tests_v1.py',(HERE/'materialize_tests_v1.py').read_bytes()),'Opening admission materializer differs')
    review=store.checked(admission['independent_review'])
    need(review.get('status')=='PASS-ADVISORY' and review.get('automatic_promotions')==0 and review.get('root_adjudicated')is False,'Fresh independent adapter review required')
    need(review.get('implementation')==admission['implementation'] and review.get('dependency_pins')==admission['dependency_pins'] and review.get('materializer')==admission['materializer'],'Independent review does not pin exact adapter/dependencies')
    store.check_tree(admission)


def add_artifact(plan,path,value):
    need(path.startswith(OUT) and not path.startswith(T.DIRECTORY) and path not in (T.LEGACY,T.ALIAS),'Opening artifact must have admitted new425 root path')
    raw=canonical(value);need(path not in plan,'Duplicate opening output');plan[path]=raw
    return physical_pin(path,raw)


def build_authoritative(candidate,inputs,admission_ref,guard):
    artifacts={};refs=inputs['refs'];inventory=candidate['inventory'];scope=deepcopy(candidate['scope_candidate'])
    viewref=add_artifact(artifacts,OUT+'opening/execution-view-v1.json',candidate['execution_view'])
    roles={}
    for role,ordinals in inputs['role_test_ordinals'].items():
        roleview=dict(schema='Theory425OpeningRoleView-v1',role=role,ordinal_list=ordinals,execution_view=viewref,
          exact_test_occurrences=[candidate['execution_view']['test_occurrences'][n-1]for n in ordinals],
          literal_bindings=inventory['literal_role_views'][role],discovery_consumers=inventory['discovery_role_views'][role],
          materializer=dict(path=OWNED+'materialize_tests_v1.py',entrypoint='materialize_role'),all_original_test_fields_required=True,automatic_promotions=0)
        roles[role]=add_artifact(artifacts,OUT+'opening/role-'+role+'-v1.json',roleview)
    inventoryref=add_artifact(artifacts,OUT+'opening/inventory-v1.json',dict(inventory,role_views=roles,execution_view=viewref))
    guardref=add_artifact(artifacts,OUT+'opening/predecessor-validation-v1.json',guard)
    countbridge=dict(schema='Theory425OpeningCountFieldBridge-v1',opening_count_fields=inventory['counts'],
       publication_capture_counts={name:inventory['counts'][source]for name,source in COUNT_MAPPING.items()},
       publication_to_opening_field_map=COUNT_MAPPING,existing_consumers_automatically_adapted=False,
       required_reader='Explicit referenced-view materializer; no .tests field is asserted on the compact execution view.',automatic_promotions=0)
    countref=add_artifact(artifacts,OUT+'opening/count-field-bridge-v1.json',countbridge)
    capture=deepcopy(candidate['predecessor_capture'])
    capture.update(schema='Theory425PredecessorCapture-v1',root_adoption_required=False,root_adjudicated=True,adjudicated_by='root',opening_adapter_admission=admission_ref,
       pre_opening_ledger_prefix=candidate['baseline']['ledger_prefix'],ledger_prefix=scope['opening_prefix'],ledger_events=scope['opening_event_count'],
       opening_ledger_suffix_events=1,opening_ledger_suffix_sha256=sha256(T.encode(candidate['ledger_suffix_event'])).hexdigest(),
       current_execution_test_portfolio=viewref,current_execution_test_portfolio_format='exact-reference-view',current_count_field_bridge=countref,
       predecessor_validation=guardref,actual_opening=False,installation_status='Validated planned evidence; actual installation requires explicit root apply.')
    captureref=add_artifact(artifacts,OUT+'predecessor-capture-v1.json',capture)
    scope.pop('current_execution_test_portfolio_candidate',None)
    scope.update(current_execution_test_portfolio=viewref,current_execution_test_portfolio_format='exact-reference-view',
       current_execution_test_materializer=physical_pin(OWNED+'materialize_tests_v1.py',(ROOT/(OWNED+'materialize_tests_v1.py')).read_bytes()),
       complete_theory425_opening_inventory=inventoryref,current_opening_count_field_bridge=countref,
       assignments={role:dict(ordinal_list=inputs['role_test_ordinals'][role],role_view=roles[role])for role in roles},
       root_adjudicated=True,adjudicated_by='root',root_adopted=True,root_adoption_required=False,root_finalization_pending=False,
       authority='Root-adjudicated complete Theory425 execution scope; no mathematical conclusions at opening',
       execution_status='Authorized complete425 scope; execution pending',opening_adapter_admission=admission_ref,
       opening_evidence=[refs['prospective_contract'],refs['blind_adjudication'],admission_ref,inventoryref,guardref],
       current_input_authority_qualification=guardref,actual_clean_baseline_commit=BASELINE,
       opening_count_semantics='Current explicit fields derive from final424 inventory; publication aliases are in count-field-bridge-v1.json. Historical headers remain historical.')
    scoperef=add_artifact(artifacts,OUT+'execution-scope-v1.json',scope)
    baseline=deepcopy(candidate['baseline'])
    baseline.update(schema='Theory425CampaignBaseline-v1',root_adjudicated=True,adjudicated_by='root',execution_scope=scoperef,
       predecessor_capture=captureref,current_execution_test_portfolio=viewref,current_execution_test_portfolio_format='exact-reference-view',
       current_count_field_bridge=countref,opening_adapter_admission=admission_ref,ledger_prefix=scope['opening_prefix'],ledger_events=scope['opening_event_count'])
    add_artifact(artifacts,OUT+'baseline-v1.json',baseline)
    return artifacts,scoperef


def canonical_overlay_check(ledger,artifacts,scope_ref):
    """Execute the preserved segment-aware validate gate on an exact overlay.

    Only check_ref's physical read of newly planned evidence is redirected.
    Historical references, historical-frontier validation, project and scope
    predicates remain the original functions with397v2 invocation-local cache.
    """
    wrapper=load_module('theory425_logical_canonical',CHECKER)
    original_loader=wrapper.load_canonical
    def loader():
        check,cache,before=original_loader();original=check.check_ref
        def overlay_ref(root,ref):
            path=ref.get('path')
            if path in artifacts and not ref.get('commit'):
                T.contained(root,path);raw=artifacts[path]
                need(sha256(raw).hexdigest()==ref['sha256'],'Changed staged evidence: '+path)
                if 'bytes'in ref:need(ref['bytes']==len(raw),'Staged evidence size differs')
                return
            return original(root,ref)
        check.check_ref=overlay_ref
        return check,cache,before
    wrapper.load_canonical=loader
    overlay=dict(ledger.plan.outputs,**artifacts)
    snapshot=T.LedgerSnapshot(ROOT,ledger.plan.manifest_ref,overlay=overlay)
    # Every new evidence file is checked before the canonical run, including
    # exact references among them. Original pins are baseline-bound separately.
    evidence_store=Inputs()
    inherited_scope=json.loads(blob('planning/after-theory424/scope-v1.json'))
    inherited_refs=set()
    def collect_refs(node):
        if type(node)is dict:
            if set(node)=={'path','bytes','sha256'}:inherited_refs.add(json.dumps(node,sort_keys=True))
            else:
                for value in node.values():collect_refs(value)
        elif type(node)is list:
            for value in node:collect_refs(value)
    collect_refs(inherited_scope)
    for path,raw in artifacts.items():
        need(len(raw)<T.CAP,'Oversized planned evidence')
        def check_refs(node):
            if type(node)is dict:
                if set(node)=={'path','bytes','sha256'}:
                    if node['path']in overlay:need(physical_pin(node['path'],overlay[node['path']])==node,'Planned evidence pin differs')
                    elif (Path(node['path']).is_absolute() or '..' in Path(node['path']).parts) and json.dumps(node,sort_keys=True)in inherited_refs:
                        pass # Exact frozen historical declaration; no new external read/admission.
                    else:evidence_store.check_tree(node)
                else:
                    for v in node.values():check_refs(v)
            elif type(node)is list:
                for v in node:check_refs(v)
        check_refs(json.loads(raw))
    evidence_store.finish()
    result=wrapper.run(snapshot,'validate',scope_ref['path'])
    need(result['status']=='PASS','Canonical opening validation failed')
    return dict(result,mode='exact-planned-overlay-before-install',scope=scope_ref,logical_manifest=ledger.plan.manifest_ref,all_new_evidence_checked=True)


def prepare(inputs_ref,admission_ref):
    store=Inputs();inputs=store.checked(inputs_ref)
    need(inputs.get('template_only')is False,'Filled opening input pack required')
    admission=store.checked(admission_ref);check_admission(admission,store,inputs_ref)
    need(inputs['manifest_pin']['path']=='discovery-frontier/commitment-segments/manifest-v000001.json','Exact installed predecessor manifest required')
    store.checked(inputs['manifest_pin']);guard=predecessor_guards(store,inputs)
    ledger=L.CampaignLedger(ROOT,inputs['manifest_pin'])
    need(ledger.event_count==4575 and ledger.ledger_prefix()['bytes']==99934546,'Changed predecessor logical stream')
    candidate=C.build_candidate(store,inputs,ledger)
    C.materialize_tests(candidate['execution_view'],store)
    artifacts,scope_ref=build_authoritative(candidate,inputs,admission_ref,guard)
    validation=canonical_overlay_check(ledger,artifacts,scope_ref)
    add_artifact(artifacts,OUT+'opening/canonical-validation-v1.json',validation)
    store.finish();ledger.finish();checked_dependencies()
    preview=dict(schema='Theory425OpeningPreview-v1',status='PASS-READY-FOR-ROOT-APPLY',repository_commit=BASELINE,
        inputs=inputs_ref,root_admission=admission_ref,scope=scope_ref,canonical_validation=validation,
        artifacts=[physical_pin(p,r)for p,r in sorted(artifacts.items())],logical_manifest=ledger.plan.manifest_ref,
        candidate=candidate,actual_opening=False,global_writes=0,root_pointer_update_required_after_install=True,
        mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0)
    return preview,artifacts,ledger,store


def apply_opening(inputs_ref,admission_ref,preview_ref,root_only=False):
    need(root_only is True,'Explicit --root-only required for root apply')
    with T.root_lock(ROOT)as lock:
        preview,artifacts,ledger,store=prepare(inputs_ref,admission_ref)
        reviewed=store.checked(preview_ref)
        need(reviewed==preview,'Reviewed preview differs from regenerated opening plan')
        # Recheck every input inside the same lock immediately before install.
        store.finish();result=ledger.install_staged(artifacts,lock)
        return dict(status='INSTALLED-ROOT-POINTER-ACTIVATION-PENDING',manifest=ledger.plan.manifest_ref,
          scope=preview['scope'],artifacts=preview['artifacts'],transport=result,
          root_pointer_update_required=True,automatic_promotions=0)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True);p.add_argument('--admission',required=True)
    p.add_argument('--output',required=True);p.add_argument('--apply',action='store_true')
    p.add_argument('--root-only',action='store_true');p.add_argument('--reviewed-preview')
    a=p.parse_args();out=Path(a.output).resolve()
    need(out.parent==HERE and not out.exists(),'New advisory output must remain in owned engineering directory')
    def ref(path):
        target=T.contained(ROOT,path);return physical_pin(path,target.read_bytes())
    inputs_ref=ref(a.inputs);admission_ref=ref(a.admission)
    if a.apply:
        need(a.reviewed_preview,'Apply requires exact reviewed preview')
        result=apply_opening(inputs_ref,admission_ref,ref(a.reviewed_preview),a.root_only)
    else:
        need(not a.root_only and not a.reviewed_preview,'Apply flags are invalid for preview')
        result,_,_,_=prepare(inputs_ref,admission_ref)
    out.write_bytes(canonical(result))
    print(json.dumps(dict(status=result['status'],output=str(out.relative_to(ROOT)),automatic_promotions=0)))

if __name__=='__main__':main()
