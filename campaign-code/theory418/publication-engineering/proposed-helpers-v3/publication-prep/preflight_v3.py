"""Read-only root-input checks; historical ledger references pin exact prefixes."""
from hashlib import sha256
from pathlib import Path
import argparse
import json,gzip,re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"campaign-code/theory418/publication-engineering"))
from whole_binding_closure_v1 import validate_admission, validate_lifecycle, pairs
from publication_io_v1 import ROOT, LEDGER, read, pin, raw_bytes, exists, require

from campaign_context_v2 import execution_scope_path, load_baseline, load_capture, validate_baseline
from input_versions_v1 import MAP, conventional_paths, validate_input_versions, input_path
from root_contract_v1 import CONTRACT, STEMS, contract_input_path
from native_admission_v5 import validate_native
from compact_questions_v1 import current_contexts, resolve_questions
from publication_evidence_v2 import ADOPTION,load_adoption

D = 'campaign-code/theory418/'
ROOT_INPUTS = ('input-versions-v1.json', 'publication-contract-v1.json', 'ledger-encoding-admission-v1.json',
    'complete-receiver-coverage-v1.json.gz',
    'checked-service-admission-v1.json')
REQUIRED = [D+'root/'+name for name in ROOT_INPUTS] + [
    'campaign-code/theory418/root/publication-support-v1.json', 'theory418-baseline.json', 'atlas-deltas/theory418/checked-source-services-v1.json',
    D+'root/execution-scope-v1.json',
    D+'root/manual-input-v1.md',
    ADOPTION,
    D+'root/blind-publication-adjudication-v1.json', D+'root/continuity-change-reason-v1.txt',
    D+'root/successor-primary-frontier-v1.txt']


def required_paths(guidance=False):
    if exists(MAP):
        mapped = [ref['path'] for ref in (read(MAP) if guidance else validate_input_versions(ROOT))['inputs'].values()]
    else:
        mapped = list(conventional_paths().values())
    decisions=[]
    if exists(CONTRACT):
        contract=read(CONTRACT)
        for role in ('scoped_math_admission','reviewed_record_qualifications','mathematical_adjudication','coordinate_specification'):
            decisions.append(contract[role]['path'] if guidance else contract_input_path(role,contract))
        if contract.get('new_native_rules') or contract.get('new_native_interfaces'):
            decisions.append(contract['native_composition_admission']['path'] if guidance else contract_input_path('native_composition_admission',contract))
    else:
        decisions=[D+'root/'+STEMS[role]+'-v1.'+('md' if role=='mathematical_adjudication' else 'json') for role in ('scoped_math_admission','reviewed_record_qualifications','mathematical_adjudication','coordinate_specification')]
    evidence=[]
    if exists(ADOPTION):
        adopted=read(ADOPTION) if guidance else load_adoption(read,pin)
        evidence=[ref['path']for ref in adopted['roles'].values()]
    blind=[blind_packet_path(),BLIND_NAMESPACE] if exists(D+'root/blind-publication-adjudication-v1.json') else []
    return REQUIRED + mapped + decisions + evidence + blind


def reference_path(path, reference_base=None):
    """Explicit basename-local pins only; never infer a directory or fallback."""
    if reference_base is None:
        return path
    require(type(path)is str and type(reference_base)is str, 'Literal reference path/base required')
    source=Path(path);relative_base=Path(reference_base)
    require(not source.is_absolute() and '..' not in source.parts, 'Unsafe explicitly based reference path')
    require(not relative_base.is_absolute() and '..' not in relative_base.parts and relative_base.parts, 'Unsafe explicit reference base')
    base=(ROOT/relative_base).resolve()
    require(base.is_relative_to(ROOT) and base!=ROOT and not (ROOT/relative_base).is_symlink(), 'Explicit reference base must be contained')
    if len(source.parts)!=1:
        return path
    require(not (ROOT/source).exists() and not (ROOT/source).is_symlink(), 'Ambiguous basename exists at repository root')
    target=base/source
    require(target.resolve().parent==base and not target.is_symlink(), 'Local reference escapes base or is a symlink')
    return str(target.relative_to(ROOT))


# A single frozen external provenance pin is projected to an exact-byte local
# snapshot. This grants neither general external access nor recomputation credit.
BLIND_EXTERNAL_ORIGINAL = dict(path='/home/ogi-agent/github/poly_complex-theory417-search-view/.policy-search-view.json', bytes=1311, sha256='53bb777e79cbc3b877bdccdb23c4680825b92bb499bba7e643ac28ef0bda110e')
BLIND_EXTERNAL_SNAPSHOT = dict(path=D+'publication-engineering/blind-external-view-snapshot-v1.json', bytes=1311, sha256='53bb777e79cbc3b877bdccdb23c4680825b92bb499bba7e643ac28ef0bda110e')

def blind_external_projection(ref):
    if ref.get('path') != BLIND_EXTERNAL_ORIGINAL['path']:
        return ref
    require({key:ref[key] for key in ('path','bytes','sha256')} == BLIND_EXTERNAL_ORIGINAL, 'External blind provenance bytes or digest changed')
    require(pin(BLIND_EXTERNAL_SNAPSHOT['path']) == BLIND_EXTERNAL_SNAPSHOT, 'Exact external blind provenance snapshot changed')
    return BLIND_EXTERNAL_SNAPSHOT

def check_refs(value, seen=None, reference_base=None):
    seen = set() if seen is None else seen
    if isinstance(value, dict):
        if {'path','bytes','sha256'} <= value.keys():
            projected=blind_external_projection(value)
            qualified=reference_path(projected['path'],reference_base)
            key = qualified, value['bytes'], value['sha256']
            if key not in seen:
                expected = dict(path=qualified,bytes=value['bytes'],sha256=value['sha256'])
                if qualified in ('search-current.json','search-manual.md'):
                    capture=load_capture()
                    frozen=capture['current_search' if qualified=='search-current.json' else 'current_manual']
                    require(all(expected[k]==frozen[k]for k in ('bytes','sha256')),'Alias evidence differs from exact opening snapshot: '+qualified)
                    expected=frozen;qualified=frozen['path']
                require(pin(qualified, value['bytes'] if qualified==LEDGER else None) == expected,
                        'Pinned evidence changed: '+qualified)
                seen.add(key)
        for child in value.values():
            check_refs(child, seen, reference_base)
    elif isinstance(value, list):
        for child in value:
            check_refs(child, seen, reference_base)
    return seen



BLIND_NAMESPACE=D+'publication-prep/blind-reference-namespace-v1.json'

def blind_packet_path():
    adjudication=read(D+'root/blind-publication-adjudication-v1.json')
    require(adjudication.get('schema')=='Theory418BlindHaloRootAdjudication-v1' and adjudication.get('adjudicated_by')=='root','Exact root blind halo adjudication required')
    require(type(adjudication.get('automatic_promotions')) is int and adjudication['automatic_promotions']==0,'Blind promotion boundary')
    ref=adjudication['packet']
    require(type(ref)is dict and set(ref)=={'path','bytes','sha256'} and type(ref['path'])is str and re.fullmatch(re.escape(D)+r'(?:blind(?:-halo)?/advisory-packet|blind/advisory|halo-blind/advisory)-v[1-9][0-9]*\.json',ref['path'])is not None,'Wrong exact blind role')
    require(pin(ref['path'])==ref,'Root-selected blind packet changed')
    return ref['path']


def reference_inventory(value, pointer=''):
    """Literal occurrences, not guessed resolution or recursive source imports."""
    rows=[]
    if isinstance(value,dict):
        if {'path','bytes','sha256'} <= value.keys():
            rows.append(dict(json_pointer=pointer,reference={k:value[k] for k in ('path','bytes','sha256')}))
        for key,child in sorted(value.items()):
            rows.extend(reference_inventory(child,pointer+'/'+key.replace('~','~0').replace('/','~1')))
    elif isinstance(value,list):
        for i,child in enumerate(value):
            rows.extend(reference_inventory(child,pointer+'/'+str(i)))
    return rows

def check_declared_packet_refs(path, seen=None, declaration=None):
    """A frozen packet declares one namespace; there is no existence fallback."""
    require(path==blind_packet_path(),'Namespace declaration is scoped to the exact root-selected blind packet')
    declaration=read(BLIND_NAMESPACE) if declaration is None else declaration
    require(declaration.get('schema')=='ReferenceNamespaceDeclaration-v1','Unknown reference namespace schema')
    require(declaration.get('root_blind_adjudication')==pin(D+'root/blind-publication-adjudication-v1.json'),'Blind namespace must pin the exact root packet selection')
    require(type(declaration.get('automatic_promotions')) is int and declaration['automatic_promotions']==0,'Namespace promotion boundary')
    require(declaration.get('namespace_inferred_at_runtime') is False,'Inferred namespaces are not accepted')
    require(declaration.get('packet')==pin(path),'Namespace declaration names stale or different packet bytes')
    value=read(path);occurrences=reference_inventory(value)
    projections=[dict(original=BLIND_EXTERNAL_ORIGINAL,snapshot=BLIND_EXTERNAL_SNAPSHOT)] if any(row['reference']==BLIND_EXTERNAL_ORIGINAL for row in occurrences) else []
    require(declaration.get('exact_external_provenance_projections')==projections,'External provenance projection must be explicitly declared')
    require(type(declaration.get('pin_occurrence_count'))is int and declaration['pin_occurrence_count']==len(occurrences),'Reference occurrence count differs')
    require(declaration.get('pin_occurrences')==occurrences,'Literal reference inventory differs')
    namespace=declaration.get('namespace')
    require(namespace in ('repository-relative','basename-local'),'Unknown reference namespace')
    base=None if namespace=='repository-relative' else D+'blind'
    require(declaration.get('reference_base')==base,'Namespace and explicit base disagree')
    for row in occurrences:
        ref=blind_external_projection(row['reference']);source=Path(ref['path'])
        require(type(ref['path'])is str and not source.is_absolute() and '..'not in source.parts,'Namespace contains unsafe path')
        require(type(ref['bytes'])is int and ref['bytes']>=0,'Invalid reference byte count')
        if namespace=='repository-relative':
            target=ROOT/source
            require(target.resolve().is_relative_to(ROOT) and not target.is_symlink(),'Repository reference escapes root or is symlinked')
    return check_refs(value,seen,reference_base=base)

def read_document(path):
    raw=raw_bytes(path)
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)

def validate(stage='publish'):
    require(__debug__, 'Use ordinary Python; optimized execution disables inherited serializer guards')
    require(stage in ('publish','assemble','continuity','activate'), 'Unknown stage')
    required = required_paths()
    missing = [path for path in required if not exists(path)]
    require(not missing, 'Root inputs not ready: '+json.dumps(missing))
    seen = set()
    for path in required:
        if path.endswith('.json') and not ('execution-scope-v' in path):
            if path==blind_packet_path():
                check_declared_packet_refs(path,seen)
            else:
                check_refs(read(path),seen)
    validate_input_versions(ROOT)
    contract = read(D+'root/publication-contract-v1.json')
    require(contract['publication_evidence_adoption']==pin(ADOPTION),'Preflight contract must pin the exact evidence adoption')
    require(contract['root_adjudicated'] is True and type(contract['automatic_promotions'])is int and contract['automatic_promotions']==0, 'Contract lacks root authority')
    for key in ('record_count','coordinate_count','work_count','new_checked_services'):
        require(type(contract[key]) is int and contract[key]>=0, 'Invalid contract count: '+key)
    require(contract['record_count']>0 and contract['work_count']>0, 'Empty campaigns need a separately reviewed serializer')
    native_admission=validate_native(contract)
    capture = load_capture()
    require(contract.get('first_work_number',capture['first_work_number'])==capture['first_work_number'], 'Work range must begin at the captured next work number')
    selected = read(input_path('selected_records'))
    require(selected.get('root_adjudicated') is True and selected.get('automatic_promotions')==0, 'Selected records lack root authority')
    records=selected['records']
    require(len(records)==len({r['id'] for r in records})==contract['record_count'], 'Selected count/unique IDs differ')
    previous=read('atlas-deltas/theory417/checked-source-services-v1.json')['services']
    current=read('atlas-deltas/theory418/checked-source-services-v1.json')['services']
    require(len(previous)==capture['previous_checked_service_count'] and current[:len(previous)]==previous, 'Inherited captured service prefix changed')
    require(len(current)==len({r['id'] for r in current})==len(previous)+contract['new_checked_services'], 'Service count/unique IDs differ')
    baseline=load_baseline()
    validate_baseline(read('theory418-baseline.json'),capture)
    expected={key:capture['counts'][key] for key in ('parents','facets','bindings','source_actions','contexts')}
    scope=read(execution_scope_path())
    questions=resolve_questions(scope)
    require(len(questions)==expected['parents'], 'Complete inherited parent count differs')
    operative=read(scope['operative_binding_view']['path'])['operative_pairs']
    require(len(operative)==len({tuple(pair) for pair in operative})==expected['bindings'], 'Opening operative bindings differ')
    require(len({facet for _,facet in operative})==expected['facets'], 'Opening facet count differs')
    require(sum(len(current_contexts(q)) for q in questions)==expected['contexts'], 'Historical context count differs')
    require(scope['opening_event_count']==baseline['ledger_events'], 'Opening event count differs from baseline')
    require(scope['opening_prefix']=={key:baseline['ledger_prefix'][key] for key in ('bytes','sha256')}, 'Opening ledger prefix differs from baseline')
    check_refs(scope['operative_binding_view'],seen)
    require(pin(execution_scope_path())==baseline['execution_scope'],'Opening scope changed since baseline')
    previous_lifecycle=read(capture['predecessor_root_inputs']['local_debt_lifecycle']['path'])
    require(len(previous_lifecycle['completed_bindings'])==capture['counts']['completed_inputs'],'Historical completed inputs differ')
    decisions_ref=contract['root_publication_decisions'];check_refs(decisions_ref,seen)
    decisions=read(decisions_ref['path'])
    admission=validate_admission(decisions,pin(input_path('selected_records')),scope['operative_binding_view'],read_document,lambda ref:check_refs(ref,seen))
    require(contract.get('binding_completion_admission')==decisions.get('binding_completion_admission'), 'Contract completion admission differs')
    require(contract['new_exact_local_discharges']==decisions['new_exact_local_discharges'] and contract['new_whole_binding_closures']==decisions['new_whole_binding_closures'], 'Contract completion counts differ')
    lifecycle=read(input_path('local_debt_lifecycle'));validate_lifecycle(previous_lifecycle['completed_bindings'],lifecycle['completed_bindings'],admission)
    discharge=read(D+'root/local-discharge-relations-v1.json');check_refs(discharge,seen)
    expected=[]if admission is None else [dict(source=r['record_ids'][0],target=r['facet_id'],commitment_id=r['commitment_id'],evidence=r['proof_evidence'],literal_reference=r['literal_reference'],full_parent_closed=False,automatic_promotions=0)for r in admission['completed_bindings']]
    require(discharge['root_adjudicated'] is True and discharge['automatic_promotions']==0 and discharge['rows']==expected and discharge['binding_completion_admission']==decisions.get('binding_completion_admission'), 'Unauthorized atlas local discharge relation')
    del scope,questions
    for key, path in [('written_atlas','atlas-deltas/theory417/atlas/manifest.json'),
                      ('written_grammar','atlas-deltas/theory417/grammar-manifest.json'),
                      ('checked_services','atlas-deltas/theory417/checked-source-services-v1.json'),
                      ('current_search',capture['current_search']['path']),
                      ('current_manual',capture['current_manual']['path']),
                      ('coordinates','theory417-coordinate-delta.json')]:
        require(baseline[key]==pin(path), 'Baseline path/version differs: '+key)
    runtime=read(load_adoption(read,pin)['roles']['runtime']['path'])
    require(runtime['status']=='PASS' and runtime.get('automatic_promotions')==0, 'Independent runtime review did not pass')
    if stage=='publish':
        for alias,parent in [('search-current.json',capture['current_search']['path']),('search-manual.md',capture['current_manual']['path'])]:
            require(raw_bytes(alias)==raw_bytes(parent), 'Current alias no longer equals opening parent: '+alias)
    if stage in ('assemble','continuity','activate'):
        for path in ['theory418-scoped-math-publication-v1.json','atlas-deltas/theory418/reviewed-records-v1.json']:
            check_refs(read(path),seen)
    return dict(status='INPUT-PREFLIGHT-PASS',stage=stage,pinned_references=len(seen),automatic_promotions=0)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--stage',choices=['publish','assemble','continuity','activate'],default='publish')
    parser.add_argument('--missing',action='store_true',help='List missing root inputs without treating them as admission')
    args=parser.parse_args()
    if args.missing:
        missing=[path for path in required_paths(guidance=True) if not exists(path)]
        print(json.dumps(dict(status='INPUTS-MISSING' if missing else 'ALL-PATHS-PRESENT-NOT-VALIDATED',missing=missing),indent=2))
    else:
        print(json.dumps(validate(args.stage)))
