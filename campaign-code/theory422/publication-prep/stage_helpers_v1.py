"""Prepare bounded successors of the final421 helpers; never install or publish.

Only this owner's publication-staging directory receives code. Campaign-local
runtime and trajectory validators remain explicit pending interfaces until the
actual422 experiments and their independent review exist.
"""
from pathlib import Path
from hashlib import sha256
import ast
import difflib
import json
import re

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
OWNER = Path(__file__).resolve().parent
OLD = ROOT/'campaign-code/theory421'
STAGE = ROOT/'campaign-code/theory422/publication-staging/helpers-v1'
SEEDS = ['run_publication_v8', 'publish_scoped_math_v4', 'assemble_records_v5',
         'finalize_continuity_v3', 'assemble_authorized_inputs_v6',
         'prepare_closure_inputs_v6', 'finish_campaign_v8']
IDENTICAL = {'compact_ledger_events_v1', 'native_admission_history_415_v1',
             'native_admission_history_416_v1', 'native_admission_history_417_v1'}
PENDING_FUNCTIONS = {
    'publication_evidence_v2': {
        'validate_independent_runtime_role_map': 'actual runtime role map and independent review',
        'runtime_publication_view': 'actual runtime cases, outcomes, contracts and registry counts',
        'service_contract_bridge': 'actual reviewed contract schema and root service admission',
        'trajectory_publication_view': 'actual trajectory schema, families, costs and holdouts',
    },
    'trajectory_schema_v1': {'validate': 'actual typed trajectory experiment and independent review'},
}


def pin(path):
    b = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(b), sha256=sha256(b).hexdigest())


def replace_function(text, name, body):
    tree = ast.parse(text)
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    lines = text.splitlines(True)
    lines[node.lineno-1:node.end_lineno] = [body.rstrip()+'\n']
    return ''.join(lines)


def pending_function(text, name, reason):
    tree = ast.parse(text)
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    signature = text.splitlines()[node.lineno-1]
    return replace_function(text, name, signature+'\n    raise ValueError('+repr('PENDING422: '+reason+'; predecessor outcomes are not current evidence.')+')')


def transform(text, stem):
    if stem in IDENTICAL:
        return text
    text = re.sub(r'(Theory|theory|t)(420|421|422)(?![0-9])', lambda m:m[1]+str(int(m[2])+1), text)
    replacements = {
        'CAMPAIGN=421':'CAMPAIGN=422', 'PREVIOUS=420':'PREVIOUS=421',
        'CAMPAIGN = 421':'CAMPAIGN = 422', 'INDEX = 4':'INDEX = 5',
        'C=421;NEXT=422':'C=422;NEXT=423', '==(421,420,422)':'==(422,421,423)',
        "<=421,'Future discussion":"<=422,'Future discussion",
        "addon['campaign']==421":"addon['campaign']==422",
        "['successor_campaign'] = 422":"['successor_campaign'] = 423",
        "['successor_campaign']==422":"['successor_campaign']==423",
        ' + [421]':' + [422]', 'campaign=421,':'campaign=422,',
    }
    for before, after in replacements.items():
        text = text.replace(before, after)
    if stem == 'native_admission_v5':
        text = text.replace('419 adapter admits zero native additions only', 'PENDING422 if native additions are requested: this retained adapter admits zero only').replace('No419 native admission', 'No current native admission in the retained zero-addition adapter')
    if stem == 'publication_evidence_v2':
        text = text.replace('No new420 native composition is admitted', 'PENDING422 if new native composition is requested; retained adapter admits zero only')
        text = replace_function(text, 'validate_evidence_roles', '''def validate_evidence_roles(a,pin):
 need(set(a['roles'])==set(ROLES),'Exact current evidence role set differs')
 need(set(a['role_owners'])==set(ROLES),'Exact role-owner map required')
 for role,guidance in ROLES.items():
  ref=a['roles'][role];owner=guidance[len(D):].split('/')[0]
  need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact evidence pin required: '+role)
  stem=re.sub(r'-v[1-9][0-9]*\\.(json|md)$','',guidance)
  extension='md'if guidance.endswith('.md')else'json'
  need(a['role_owners'][role]==owner and re.fullmatch(re.escape(stem)+r'-v[1-9][0-9]*\\.'+extension,ref['path'])is not None,'Wrong current evidence role/owner/version: '+role)
  need(type(ref['bytes'])is int and ref['bytes']>0 and type(ref['sha256'])is str and re.fullmatch(r'[0-9a-f]{64}',ref['sha256'])is not None and ref==pin(ref['path']),'Changed exact evidence pin: '+role)
 return a['roles']''')
    for name, reason in PENDING_FUNCTIONS.get(stem, {}).items():
        text = pending_function(text, name, reason)
    if stem == 'prepare_closure_inputs_v6':
        text = text.replace('from successor_frontier_input_v1 import successor_frontier_path', 'from successor_frontier_input_v1 import successor_frontier_path\nfrom input_versions_v1 import validate_input_versions')
        text = re.sub(r"    need\(c==dict\(historical_bindings=2430,.*?'Actual421 exact context partition differs'\)\n", "    need(c['new_completed_bindings']==decisions['new_whole_binding_closures'],'Derived completion count differs from current root decision')\n", text)
        text = text.replace("roles=read(D+'input-versions-v1.json')['inputs']", "roles=validate_input_versions(R)['inputs']")
        text = text.replace("selected_path=read(D+'input-versions-v1.json')['inputs']['selected_records']['path']", "roles=validate_input_versions(R)['inputs'];selected_path=roles['selected_records']['path']")
        text = text.replace("D+'successor-test-portfolio-v1.json',D+'record-assembly-input-v1.json'", "roles['successor_portfolio']['path'],roles['record_assembly']['path']")
        text = text.replace("len(selected['records'])==pub['scoped_mathematical_records']==89 and len(portfolio['tests'])==89", "len(selected['records'])==pub['scoped_mathematical_records']==decision['record_count'] and len(portfolio['tests'])==decision['successor_test_count']")
        text = text.replace("The exact89 additions are preserved in ", "The exact '+str(decision['record_count'])+' additions are preserved in ")
        text = text.replace("[89-test portfolio](campaign-code/theory422/root/successor-test-portfolio-v1.json)", "['+str(len(portfolio['tests']))+'-test portfolio]('+roles['successor_portfolio']['path']+')")
        text = text.replace('dict(selected_records=89,', "dict(selected_records=len(selected['records']),").replace('successor_tests=89,', "successor_tests=len(portfolio['tests']),")
        text = text.replace('closure-input-proposals-v2/', 'closure-input-proposals-v1/')
        text = text.replace('finish_campaign_v7 prepare-closure', 'finish_campaign_v8 prepare-closure')
        for before,after in {'reviewable421':'reviewable422','activated421':'activated422','postactivation421':'postactivation422','Actual421':'Actual422','unopened422':'unopened423'}.items():
            text=text.replace(before,after)
    if stem == 'finish_campaign_v8':
        text = text.replace('Current422 validates four actual service contracts and responses', 'Current422 validates the actual admitted service contracts and responses')
    if stem == 'finalize_continuity_v3':
        text = text.replace("draft['campaign_index'] = scope['campaign_index'] + 1", "# Campaign423 is conserved but outside the authorized418–422 batch.\ndraft['campaign_index'] = scope['campaign_index'] + 1\ndraft['successor_authorized_in_current_batch'] = draft['successor_campaign'] in scope['authorized_campaigns']\ndraft['successor_requires_new_authorization'] = not draft['successor_authorized_in_current_batch']")
        text=text.replace('# Keep the original compact projection; annotations are separate pinned addenda.', '''# Derive actual successor headers before their immutable pin; opening prose stays historical.
from successor_headers_v1 import qualify as qualify_successor_headers
from root_contract_v1 import contract_input_path
header_contexts=[dict(commitment_id=q['commitment_id'],facet_id=f['facet_id']) for q in successor_questions for f in current_contexts(q)]
qualify_successor_headers(scope,draft,pin(portfolio_path),pin(contract_input_path('reviewed_record_qualifications')),header_contexts,[q['commitment_id'] for q in successor_questions],read,pin)
# Keep the original compact projection; annotations are separate pinned addenda.''')
    return text


def sources():
    by = {p.stem:p for d in ('publication-prep','publication-engineering') for p in (OLD/d).glob('*.py')}
    queue = list(SEEDS); found = {}
    while queue:
        name = queue.pop()
        if name in found:
            continue
        path = by[name]; found[name] = path
        for node in ast.walk(ast.parse(path.read_text())):
            modules = [node.module] if isinstance(node, ast.ImportFrom) else ([n.name for n in node.names] if isinstance(node, ast.Import) else [])
            queue.extend(n for n in modules if n in by and n not in found)
    return sorted(found.values())


def main():
    manifest_path = OWNER/'helper-stage-map-v1.json'
    if (OWNER/'helper-guard-validation-v1.json').exists():
        raise ValueError('Validated v1 stage already sealed; review it instead of overwriting it')
    rows = []; patches = []
    for source in sources():
        relative = source.relative_to(OLD); destination = STAGE/relative
        before = source.read_text(); after = transform(before,source.stem)
        if source.stem == 'callable_metadata_qualification_v1':
            after = (OWNER/'callable_metadata_adapter_v1.py').read_text()
        ast.parse(after)
        destination.parent.mkdir(parents=True,exist_ok=True)
        destination.write_text(after)
        target = 'campaign-code/theory422/'+str(relative)
        rows.append(dict(source=pin(source), staged=pin(destination), destination=target,
                         byte_identical=before==after,
                         pending_functions=PENDING_FUNCTIONS.get(source.stem,{})))
        patches.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=str(source.relative_to(ROOT)),tofile=target))
    source=OWNER/'successor_header_adapter_v1.py'
    destination=STAGE/'publication-prep/successor_headers_v1.py'
    destination.write_bytes(source.read_bytes())
    target='campaign-code/theory422/publication-prep/successor_headers_v1.py'
    rows.append(dict(source=pin(source),staged=pin(destination),destination=target,byte_identical=True,pending_functions={},origin='New administrative adapter; exact source/diff provenance retained.'))
    patches.extend(difflib.unified_diff([],source.read_text().splitlines(True),fromfile='/dev/null',tofile=target))
    manifest = dict(schema='Theory422PublicationHelperStage-v1',status='STAGED-ADMINISTRATIVE-REVIEW-REQUIRED',
        campaign=422,previous_campaign=421,successor_campaign=423,campaign_index=5,
        authorized_campaigns=[418,419,420,421,422],goal_complete=False,enclosing_goal_still_active=True,
        successor_opened=False,successor_authorized_in_current_batch=False,
        baseline=pin(ROOT/'theory422-baseline.json'),
        predecessor_final_readiness=pin(ROOT/'campaign-code/theory422/root/predecessor-final-readiness-v1.json'),
        predecessor_header_qualification=pin(OLD/'root/successor-header-semantics-qualification-v1.json'),
        opening_scope=pin(ROOT/'campaign-code/theory422/root/execution-scope-v1.json'),
        opening_inventory=pin(ROOT/'campaign-code/theory422/root/opening/inventory-v1.json'),
        generator=pin(Path(__file__).resolve()),callable_adapter=pin(OWNER/'callable_metadata_adapter_v1.py'),
        files=rows,pending_campaign_local_adapters=PENDING_FUNCTIONS,
        root_adjudicated=False,root_installation_required=True,publication_ready=False,
        mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0,
        scope='Dependency-closed operative helper preparation; no publication stage, source execution, broad replay, global mutation, goal mutation, commit, push or successor opening.')
    manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n')
    (OWNER/'helper-stage-diff-v1.patch').write_text(''.join(patches))
    print(json.dumps(dict(staged_helpers=len(rows),publication_ready=False,root_adjudicated=False,automatic_promotions=0)))


if __name__=='__main__':
    main()
