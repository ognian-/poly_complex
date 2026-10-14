#!/usr/bin/env python3
"""Prepare confined Theory413 helpers only after actual pushed Theory412 closure.

Inspect is a no-write engineering preview. Generate requires the exact final
commit and explicit current continuity/runtime/context maps. Even --root-apply writes
only helper/advisory files: no 413 baseline, opening, mathematics, atlas, ledger,
current pointer, goal, commit or push is performed.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import ast
import gzip
import io
import json
import re
import subprocess
import tokenize

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OWN = 'campaign-code/theory412/successor-engineering/'
OLD = 'campaign-code/theory412/'
NEW = 'campaign-code/theory413/'
CAP = 100_000_000
AUTHORIZED = [410, 411, 412, 413]


def need(ok, message):
    if not ok:
        raise ValueError(message)


def literal(path):
    need(type(path) is str and path and not Path(path).is_absolute()
         and '..' not in Path(path).parts and str(Path(path)) == path,
         'Literal repository-relative path required')
    target = ROOT / path
    need(target.resolve() == target and not target.is_symlink(), 'Symlinked path forbidden')
    return target


def pin(path):
    raw = literal(path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    raw = literal(path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


def verified_ref(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}
         and type(ref['bytes']) is int and pin(ref['path']) == ref,
         'Exact unchanged reference required')
    return ref


def checked(ref):
    verified_ref(ref)
    return read(ref['path'])


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False,
                       allow_nan=False) + '\n').encode()


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def replace_once(text, old, new):
    need(text.count(old) == 1, 'Migration site differs: ' + old[:100])
    return text.replace(old, new)


def advance(text):
    """Advance predecessor/current/successor tokens, not the enclosing batch."""
    protected = {
        'campaign-code/theory410/review-publication/performance/sealed_commitment_check_v2.py': '__SEALED_IMPLEMENTATION__',
        'Enclosing goal covers410 through413.': '__AUTHORIZED_GOAL_PROSE__',
    }
    need(not any(marker in text for marker in protected.values()), 'Reserved migration placeholder')
    for original, marker in protected.items():
        text = text.replace(original, marker)
    text = re.sub(r'\[410,\s*411,\s*412,\s*413\]', '__AUTHORIZED_BATCH__', text)
    mapping = {'411': '412', '412': '413', '413': '414'}
    kinds = {tokenize.STRING, tokenize.NAME, tokenize.COMMENT}
    if hasattr(tokenize, 'FSTRING_MIDDLE'):
        kinds.add(tokenize.FSTRING_MIDDLE)
    edits, tokens = [], []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        old = value = token.string
        if token.type == tokenize.NUMBER and value in mapping:
            value = mapping[value]
        elif token.type in kinds:
            value = re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(411|412|413)(?![0-9])',
                           lambda m: m[1] + mapping[m[2]], value)
            value = re.sub(r'(?<![A-Za-z0-9_])(411|412|413)(?![A-Za-z0-9_])',
                           lambda m: mapping[m[1]], value)
        if old != value:
            edits.append(dict(line=token.start[0], before=old, after=value))
        tokens.append(token._replace(string=value))
    result = tokenize.untokenize(tokens).replace('__AUTHORIZED_BATCH__', '[410, 411, 412, 413]')
    result = re.sub(r'campaign_index\s*=\s*3\b', 'campaign_index=4', result)
    result = result.replace('([410, 411, 412, 413],4,3)', '([410, 411, 412, 413],4,4)')
    # This field contains no standalone numeric token, so migrate explicitly.
    result = result.replace('actual411_final_readiness', 'actual412_final_readiness')
    for original, marker in protected.items():
        result = result.replace(marker, original)
    return result, edits


def adapt(role, original):
    changes = []
    if role == 'publication-prep/campaign_authorization_v1.py':
        text = replace_once(original, 'CAMPAIGN = 412', 'CAMPAIGN = 413')
        text = replace_once(text, 'INDEX = 3', 'INDEX = 4')
        edits = [dict(explicit='Preserve authorized 410–413; current 413 is index 4. Goal completion still requires actual closure and separate aggregate review.')]
    else:
        text, edits = advance(original)
    if role == 'publication-engineering/prepare_baseline_advisory_v1.py':
        text = text.replace('exact411 baseline proposal', 'exact413 baseline proposal')
        text = text.replace('closed411 predecessor', 'closed412 predecessor')
        text = text.replace('actual final411 configuration/manual', 'actual final412 configuration/manual')
        text = text.replace('root opens complete410 execution scope', 'root opens complete413 execution scope')
        changes.append('Correct inherited baseline prose; retain exact final predecessor selectors.')
    if role == 'publication-engineering/prepare_opening_scope_v1.py':
        text = text.replace('Opening outputs confined to411 root/inventory', 'Opening outputs confined to413 root/inventory')
        need(text.count('from opening_completeness_v1 import') == 1,
             'Complete selector import must already be installed once')
        need('complete_context_inventory=exact_complete_contexts(scope,capture,checked,context_inventory)' in text,
             'Existing complete context selector missing')
        need('literal_binding_obligations=literal_views[role]' in text
             and 'complete_current_discovery_consumers=discovery_views[role]' in text,
             'Existing complete owned/watched or discovery selector missing')
        text = replace_once(text,
            "        predecessor_capture=pin(ARGS.capture))",
            "        predecessor_capture=pin(ARGS.capture))\n"
            "    refs.update({'predecessor_extra_'+name: ref for name,ref in capture['additional_context_roles'].items()})\n"
            "    refs['predecessor_explicit_context_role_map']=capture['context_role_map']")
        changes.append('Preserve existing complete selectors without reapplying old patches; carry every explicitly selected extra provenance/alias role into every role complete-input view.')
    need('memoized_commitment_check_v1.py' not in text,
         'A successor helper must not invoke the old unsealed memo checker')
    compile(text, NEW + role, 'exec')
    return text, edits, changes


def prepared_sources():
    inventory = read(OWN + 'source-pins-v2.json')
    for ref in inventory['inputs'].values():
        need(pin(ref['path']) == ref, 'Prepared source changed; review a new revision: ' + ref['path'])
    return inventory


def helper_plan(finalizer=None):
    inventory = prepared_sources()
    sources = dict(inventory['helper_sources'])
    if finalizer is not None:
        need(re.fullmatch(re.escape(OLD + 'publication-engineering/finish_campaign_v')
                          + r'[1-9][0-9]*\.py', finalizer['path']) is not None,
             'Confined actual finalizer required')
        need(pin(finalizer['path']) == finalizer, 'Actual finalizer changed')
        sources = {role: source for role, source in sources.items()
                   if not role.startswith('publication-engineering/finish_campaign_v')}
        sources[finalizer['path'][len(OLD):]] = finalizer['path']
    # Late closed412 finalizers may add helper imports. Preserve their exact
    # committed implementations too; the output manifest exposes every origin.
    queue = list(sources.values())
    while queue:
        source = queue.pop()
        for node in ast.walk(ast.parse(literal(source).read_text())):
            names = ([node.module] if isinstance(node, ast.ImportFrom) and node.module
                     else [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            for name in names:
                if '.' in name:
                    continue
                candidates = [OLD + directory + '/' + name + '.py'
                              for directory in ('publication-engineering', 'publication-prep')
                              if (ROOT / (OLD + directory + '/' + name + '.py')).is_file()]
                need(len(candidates) <= 1, 'Ambiguous local helper import: ' + name)
                if candidates and candidates[0] not in sources.values():
                    new_source = candidates[0]
                    need('memoized_commitment_check' not in new_source, 'Unsealed checker import forbidden')
                    sources[new_source[len(OLD):]] = new_source
                    queue.append(new_source)
    outputs, rows = {}, []
    for role, source in sorted(sources.items()):
        text, edits, changes = adapt(role, literal(source).read_text())
        outputs[NEW + role] = text.encode()
        rows.append(dict(role=role, origin=pin(source), campaign_token_edits=edits,
                         explicit_changes=changes))
    return outputs, rows


def closure_gate(commit):
    need(re.fullmatch('[0-9a-f]{40}', commit) is not None, 'Exact closed412 commit required')
    need(git('rev-parse', 'HEAD') == commit, 'HEAD differs from root-selected baseline')
    need(not git('status', '--porcelain'), 'Run before opening413, on a clean closed412 tree')
    pointer = read('research-frontier-current.json')
    need(pointer['active_campaign'] == 'Theory412'
         and pointer['active_campaign_status'] == 'actual-clean-closed'
         and pointer['next_campaign_opened'] is False,
         'Theory412 is not actually closed with413 unopened')
    validation = checked(pointer['current_validation'])
    implementation = validation['closure_implementation']
    need(re.fullmatch(re.escape(OLD + 'publication-engineering/finish_campaign_v')
                      + r'[1-9][0-9]*\.py', implementation['path']) is not None,
         'Final closure implementation must be a confined explicit412 finalizer')
    need(pin(implementation['path']) == implementation, 'Actual final closure implementation changed')
    need(git('rev-parse', commit + ':' + implementation['path'])
         == git('hash-object', implementation['path']), 'Finalizer is not exact committed content')
    result = subprocess.run(['python3', '-B', implementation['path'], 'verify-final'],
                            cwd=ROOT, capture_output=True, text=True)
    need(result.returncode == 0, 'Actual412 final verifier rejected generation: ' + result.stderr[-2500:])
    receipt = json.loads(result.stdout)
    need(receipt['status'] == 'PASS' and receipt['clean_tree'] is True
         and receipt['head'] == receipt['upstream_head'] == receipt['remote_head'] == commit
         and receipt['goal_complete'] is False,
         'Final412 documentary/clean/remote/active-goal gate differs')
    return pointer, receipt, implementation


CONTEXT_ROLES = {'successor_preservation', 'complete_context_inventory',
                 'historical_owner_reconciliation', 'late_discovery_reconciliation',
                 'discovery_identity_merges'}


def context_role_selection(context_map, continuity_ref, continuity):
    """Root selects current exact roles; historical nested identities stay historical.

    The complete artifacts are pinned, not rewritten. In particular a historical
    bytes/hash identity inside a reconciled old output is never reclassified as
    a live dependency. This selector does not grant mathematical authority.
    """
    need(context_map.get('schema') == 'Theory412SuccessorContextRoleMap-v1'
         and context_map.get('root_adjudicated') is True
         and context_map.get('adjudicated_by') == 'root'
         and type(context_map.get('automatic_promotions')) is int
         and context_map['automatic_promotions'] == 0,
         'Explicit root-adjudicated final context-role map required')
    need(context_map.get('continuity_advisory') == continuity_ref,
         'Context role map selects a different continuity advisory')
    roles, extra = context_map.get('roles'), context_map.get('additional_roles')
    need(type(roles) is dict and set(roles) == CONTEXT_ROLES,
         'Exact final context role set required')
    need(type(extra) is dict and all(re.fullmatch('[a-z][a-z0-9_]*', k) for k in extra),
         'Additional reconciliation/source-alias roles must be explicit')
    need(roles['successor_preservation'] == continuity['successor_preservation'],
         'Context role map does not select final continuity preservation')
    for ref in list(roles.values()) + list(extra.values()):
        verified_ref(ref)
    required = prepared_sources()['required_reconciliation_inputs']
    need(all(ref in extra.values() for ref in required),
         'Required current metadata/source/mathematical qualification is not carried explicitly')
    return roles, extra


def predecessor_capture(pointer, commit, readiness, continuity_path, runtime_path, context_map_path):
    rolemap_ref = pointer['root_input_versions']
    rolemap = checked(rolemap_ref)
    validation = checked(pointer['current_validation'])
    contract = checked(validation['publication_contract'])
    config = checked(pointer['operational_search'])
    portfolio_ref = rolemap['inputs']['successor_portfolio']
    portfolio = checked(portfolio_ref)
    successor = checked(pointer['commitment_scope'])
    need(successor['successor_campaign'] == 413 and successor['campaign_index'] == 4
         and successor['authorized_campaigns'] == AUTHORIZED,
         'Complete successor batch differs')
    need(successor['complete_current_inputs']['portfolio'] == portfolio_ref,
         'Complete successor uses another portfolio')
    publication = checked(pointer['active_publication'])
    qref = config['reviewed_frontier']['current_receiver_qualifications']
    qualifications = checked(qref)['qualifications']
    services_ref = config['checked_source_services']['manifest']
    services = checked(services_ref)['services']
    need(len(services) == config['checked_source_services']['services'], 'Actual service count differs')
    need(len(qualifications) == len({q['record_id'] for q in qualifications}), 'Duplicate current qualification')
    need(re.fullmatch(re.escape(OLD + 'review-continuity/advisory-packet-v')
                      + r'[1-9][0-9]*\.json', continuity_path) is not None,
         'Explicit confined actual continuity advisory required')
    continuity_ref = pin(continuity_path)
    continuity = checked(continuity_ref)
    need(continuity['root_selected'] == rolemap['inputs']['selected_records'],
         'Continuity does not consume current root selection')
    context_map_ref = pin(context_map_path)
    context_map = checked(context_map_ref)
    context_roles, extra_roles = context_role_selection(context_map, continuity_ref, continuity)
    preservation_ref = context_roles['successor_preservation']
    preservation = checked(preservation_ref)
    context_ref = context_roles['complete_context_inventory']
    need(preservation['all_historical_contexts'] == context_ref,
         'Explicit complete context differs from final preservation')
    checked(context_ref)
    need(portfolio['previous_advisory'] == continuity['successor_test_portfolio'],
         'Published successor is not the selected continuity successor')
    reconciliation_ref = context_roles['historical_owner_reconciliation']
    late_discovery_ref = context_roles['late_discovery_reconciliation']
    identity_merges_ref = context_roles['discovery_identity_merges']
    adoption_ref = contract['publication_evidence_adoption']
    adoption = checked(adoption_ref)
    need(re.fullmatch(re.escape(OLD + 'review-runtime/publication-role-map-v')
                      + r'[1-9][0-9]*\.json', runtime_path) is not None,
         'Explicit confined actual runtime publication role map required')
    need(context_map_path.startswith(OLD), 'Context role map must belong to the closed parent')
    runtime_ref = pin(runtime_path)
    runtime = checked(runtime_ref)
    need(set(adoption['roles']) == set(runtime['roles']) | {'root_contracts'},
         'Actual runtime/evidence role set differs')
    need(all(adoption['roles'][name] == ref for name, ref in runtime['roles'].items()),
         'Actual runtime role pins differ from final root adoption')
    # Check complete rows, not only cardinalities; invoke the exact predecessor
    # resolver without importing its stateful publication module into this one.
    program = """import gzip,json,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from compact_questions_v1 import context_inventory
scope=json.loads(Path(sys.argv[2]).read_bytes())
raw=Path(sys.argv[3]).read_bytes()
contexts=json.loads(gzip.decompress(raw)if sys.argv[3].endswith('.gz')else raw)['contexts']
assert context_inventory(scope)['contexts']==contexts,'Incomplete final context selector'
print(json.dumps({'contexts':len(contexts)}))
"""
    context_run = subprocess.run(['python3', '-B', '-c', program,
        OLD + 'publication-prep', pointer['commitment_scope']['path'], context_ref['path']],
        cwd=ROOT, capture_output=True, text=True)
    need(context_run.returncode == 0, 'Exact context reconstruction failed: ' + context_run.stderr[-2000:])
    need(json.loads(context_run.stdout)['contexts'] == portfolio['counts']['historical_contexts'],
         'Final complete context count differs')
    roles = dict(configuration=pointer['operational_search'], manual=pointer['current_manual'],
        current_role_map=rolemap_ref, selected_records=rolemap['inputs']['selected_records'],
        publication_decisions=contract['root_publication_decisions'], continuity_advisory=continuity_ref,
        successor_preservation=preservation_ref, complete_context_inventory=context_ref,
        historical_owner_reconciliation=reconciliation_ref,
        late_discovery_reconciliation=late_discovery_ref,
        discovery_identity_merges=identity_merges_ref,
        runtime_role_map=runtime_ref, evidence_adoption=adoption_ref,
        qualifications=qref, checked_services=services_ref, publication=pointer['active_publication'],
        successor_portfolio=portfolio_ref, complete_successor=pointer['commitment_scope'],
        current_validation=pointer['current_validation'], actual_clean_closure=pointer['actual_clean_closure'],
        qualification_backend=pin('apoly/reviewed_frontier_qualified.py'),
        actual_final_closure_implementation=validation['closure_implementation'])
    for key in ('current_documentation_admission', 'current_documentation_selector'):
        if key in validation:
            roles[key] = validation[key]
    active_dependencies = list(config['reviewed_frontier']['operator_dependencies'])
    ranking = config.get('reviewed_frontier_ranking_helper', {}).get('operator_dependency')
    if ranking is not None:
        active_dependencies.append(ranking)
    if config.get('native_composition_extension') is not None:
        roles['native_composition_admission'] = config['native_composition_extension']['admission']
        native = checked(roles['native_composition_admission'])
        active_dependencies.extend(native['dependencies'] + native['evidence'])
    checker_refs = prepared_sources()['official_checker_implementations']
    inputs = {}
    for ref in (list(roles.values()) + list(rolemap['inputs'].values())
                + list(adoption['roles'].values()) + active_dependencies + list(checker_refs.values())
                + [context_map_ref] + list(context_roles.values()) + list(extra_roles.values())):
        need(ref['path'] not in inputs or inputs[ref['path']] == ref,
             'Contradictory active predecessor pin: ' + ref['path'])
        inputs[ref['path']] = ref
    for ref in inputs.values():
        need(pin(ref['path']) == ref, 'Current412 reference changed during capture')
        need(git('rev-parse', commit + ':' + ref['path']) == git('hash-object', ref['path']),
             'Current412 input is not committed: ' + ref['path'])
    ledger = pin('discovery-frontier/commitments-v1.jsonl')
    need(ledger['bytes'] < CAP, 'Ledger cap exhausted; separately reviewed migration needed')
    return dict(schema='Theory413ExactPredecessorInputs-v1', repository_commit=commit,
        inputs=inputs, roles=roles, context_role_map=context_map_ref, additional_context_roles=extra_roles,
        counts=portfolio['counts'], tests=len(portfolio['tests']),
        qualification_count=len(qualifications), services=len(services),
        publication_counts={k: publication[k] for k in
            ('cumulative_reviewed_records', 'cumulative_scoped', 'cumulative_pending')},
        ledger_prefix=ledger, actual412_final_readiness=readiness,
        official_checker_implementations=checker_refs,
        root_adjudicated=False, automatic_promotions=0, mathematical_execution_credit=0,
        source_execution_credit=0, authorized_campaigns=AUTHORIZED, campaign_index=4)


def allowed_output(path):
    need(path.startswith((NEW + 'publication-engineering/', NEW + 'publication-prep/')),
         'Only successor engineering/helper outputs permitted')
    return literal(path)


def prepare_outputs(commit, continuity_path, runtime_path, context_map_path):
    pointer, readiness, finalizer = closure_gate(commit)
    capture = predecessor_capture(pointer, commit, readiness, continuity_path, runtime_path, context_map_path)
    outputs, rows = helper_plan(finalizer)
    # Every actual helper origin must be committed in the selected final parent.
    for row in rows:
        path = row['origin']['path']
        need(git('rev-parse', commit + ':' + path) == git('hash-object', path),
             'Helper implementation is not exact committed content: ' + path)
    outputs[NEW + 'publication-engineering/predecessor-input-pins-v1.json'] = encoded(capture)
    outputs[NEW + 'publication-engineering/predecessor-current-pointer-snapshot-v1.json'] = literal('research-frontier-current.json').read_bytes()
    outputs[NEW + 'publication-engineering/baseline-observation-advisory-v1.json'] = encoded(dict(
        schema='Theory413CampaignBaselineObservationAdvisory-v1', repository_commit=commit,
        clean_at_campaign_baseline_inspection=readiness['clean_tree'],
        upstream_head=readiness['upstream_head'], live_remote_head=readiness['remote_head'],
        observation_source=readiness, root_adjudicated=False, root_adoption_required=True,
        automatic_promotions=0,
        authority='Actual observation before helper installation; root must adopt the opening baseline separately.'))
    for row in rows:
        path = NEW + row['role']
        raw = outputs[path]
        row['output'] = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    manifest = dict(schema='Theory413DirectImplementationMigration-v1', repository_commit=commit,
        generator=pin(OWN + 'generate_successor_helpers_v1.py'),
        source_inventory=pin(OWN + 'source-pins-v2.json'),
        original_predecessor_generator=prepared_sources()['original_generator'],
        actual_final_closure_implementation=finalizer, outputs=rows,
        inherited_complete_counts=capture['counts'], inherited_tests=capture['tests'],
        inherited_qualification_count=capture['qualification_count'], inherited_services=capture['services'],
        exact_complete_context_inventory=capture['roles']['complete_context_inventory'],
        historical_owner_reconciliation=capture['roles']['historical_owner_reconciliation'],
        explicit_context_role_map=capture['context_role_map'],
        additional_context_roles=capture['additional_context_roles'],
        official_checker_implementations=capture['official_checker_implementations'],
        authorized_campaigns=AUTHORIZED, campaign_index=4, root_adjudicated=False,
        automatic_promotions=0, mathematical_execution_credit=0, source_execution_credit=0,
        authority='Engineering only; exact generated implementations require root review before separate opening/publication use.')
    outputs[NEW + 'publication-engineering/implementation-manifest-v1.json'] = encoded(manifest)
    for path, raw in outputs.items():
        target = allowed_output(path)
        need(len(raw) < CAP, 'Individual artifact must be strictly below decimal100MB')
        need(not target.exists() or target.read_bytes() == raw,
             'Immutable successor output already differs: ' + path)
    # No atomic snapshot is claimed, but reject intervening local changes before
    # presenting or installing a plan built from the clean parent.
    need(git('rev-parse', 'HEAD') == commit and not git('status', '--porcelain'),
         'Closed parent changed while preparing successor helpers')
    return outputs, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('inspect', 'generate'))
    parser.add_argument('--repository-commit')
    parser.add_argument('--continuity-advisory')
    parser.add_argument('--runtime-role-map')
    parser.add_argument('--context-role-map')
    parser.add_argument('--root-apply', action='store_true')
    args = parser.parse_args()
    need(not args.root_apply or args.mode == 'generate', 'Apply only after full closure gating')
    if args.mode == 'inspect':
        outputs, rows = helper_plan()
        print(json.dumps(dict(status='PASS-ENGINEERING-PREVIEW', helpers=len(rows),
            total_helper_bytes=sum(map(len, outputs.values())), repository_writes=0,
            no413opening=True, automatic_promotions=0), sort_keys=True))
        return
    need(all((args.repository_commit, args.continuity_advisory, args.runtime_role_map, args.context_role_map)),
         'Root must select the actual final412 commit and current continuity/runtime/context maps')
    outputs, manifest = prepare_outputs(args.repository_commit, args.continuity_advisory, args.runtime_role_map, args.context_role_map)
    if args.root_apply:
        for path, raw in outputs.items():
            target = allowed_output(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                with target.open('xb') as stream:
                    stream.write(raw)
    print(json.dumps(dict(status='INSTALLED-ENGINEERING-ONLY' if args.root_apply else 'PREVIEW-ONLY',
        helper_count=len(manifest['outputs']), output_count=len(outputs),
        inherited_services=manifest['inherited_services'],
        inherited_qualifications=manifest['inherited_qualification_count'],
        inherited_counts=manifest['inherited_complete_counts'], campaign_index=4,
        outputs_written=list(outputs) if args.root_apply else [], authority_destinations_written=[],
        root_adjudicated=False, automatic_promotions=0), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
