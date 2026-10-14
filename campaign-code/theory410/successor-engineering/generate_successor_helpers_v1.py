#!/usr/bin/env python3
"""Preview, then root-install confined411 helpers only after actual410 closure.

No research, opening, current pointer, ledger, atlas, authority, commit, push or
goal changes are performed. The post-closure capture derives every count from
the exact published410 roles. Root must separately review and adopt411 inputs.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import gzip
import io
import json
import re
import subprocess
import tokenize

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OWN = 'campaign-code/theory410/successor-engineering/'
OLD = 'campaign-code/theory410/'
NEW = 'campaign-code/theory411/'
CAP = 100_000_000


def need(ok, message):
    if not ok:
        raise ValueError(message)


def literal(path):
    need(type(path) is str and path and not Path(path).is_absolute()
         and '..' not in Path(path).parts and str(Path(path)) == path, 'Literal relative path required')
    target = ROOT/path
    need(target.resolve() == target and not target.is_symlink(), 'Symlinked path forbidden')
    return target


def pin(path):
    raw = literal(path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    raw = literal(path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


def checked(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}
         and type(ref['bytes']) is int and pin(ref['path']) == ref, 'Exact unchanged reference required')
    return read(ref['path'])


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False)+'\n').encode()


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def replace_once(text, old, new):
    need(text.count(old) == 1, 'Migration site differs: '+old[:100])
    return text.replace(old, new)


def advance(text):
    """Advance only the previous/current/next campaign tokens, preserving history."""
    mapping = {'409': '410', '410': '411', '411': '412'}
    kinds = {tokenize.STRING, tokenize.NAME, tokenize.COMMENT}
    if hasattr(tokenize, 'FSTRING_MIDDLE'):
        kinds.add(tokenize.FSTRING_MIDDLE)
    edits, tokens = [], []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        old = value = token.string
        if token.type == tokenize.NUMBER and value in mapping:
            value = mapping[value]
        elif token.type in kinds:
            value = re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(409|410|411)(?![0-9])',
                           lambda m: m[1]+mapping[m[2]], value)
            value = re.sub(r'(?<![A-Za-z0-9_])(409|410|411)(?![A-Za-z0-9_])',
                           lambda m: mapping[m[1]], value)
        if old != value:
            edits.append(dict(line=token.start[0], before=old, after=value))
        tokens.append(token._replace(string=value))
    return tokenize.untokenize(tokens), edits


def adapt(role, original):
    # Batch authorization is immutable across the four campaign namespaces.
    if role == 'publication-prep/campaign_authorization_v1.py':
        text = replace_once(original, 'CAMPAIGN = 410', 'CAMPAIGN = 411')
        text = replace_once(text, 'INDEX = 1', 'INDEX = 2')
        edits = [dict(explicit='Preserve authorized410–413; current411 is index2.')]
    else:
        text, edits = advance(original)
    changes = []
    if role == 'publication-engineering/prepare_baseline_advisory_v1.py':
        text = replace_once(text, 'authorized_campaigns=[411,412,412,413], campaign_index=1',
                            'authorized_campaigns=[410,411,412,413], campaign_index=2')
        text = replace_once(text,
            "observation['clean_at_initial_turn_inspection'] is True, 'Initial clean observation absent'",
            "observation['clean_at_campaign_baseline_inspection'] is True, 'Actual clean campaign baseline observation absent'")
        changes.append('Current411 index2; original batch remains410 through413.')
        changes.append('Baseline cleanliness refers to the observed campaign boundary, not the first turn of the enclosing batch.')
    if role == 'publication-engineering/assemble_authorized_inputs_v4.py':
        text = replace_once(text,
            'from whole_binding_closure_v1 import validate_admission, validate_lifecycle, validate_residuals, pairs',
            'from whole_binding_closure_v1 import validate_admission, validate_lifecycle, validate_residuals, pairs\n'
            'from local_binding_review_preflight_v1 import validate_selected_binding_review')
        text = replace_once(text, ' p.binding_admission\n return j',
                            ' p.binding_admission\n validate_selected_binding_review(p,j)\n return j')
        changes.append('Reject a selected-record audit substituted for the exact-binding review before serialization.')
    if role == 'publication-engineering/finish_campaign_v5.py':
        text = replace_once(text, 'from closure_review_adoption_v1 import resolve_closure_review\n', '')
        text = replace_once(text, ' return resolve_closure_review(contract,ref,selected_ref,opening_ref,read,pin)',
            " review_count_view(read(ref['path']),ref,opening_ref,selected_ref,read,pin)\n return ref['path']")
        line = " paths.update(closure_review_adoption='campaign-code/theory411/root/closure-review-adoption-v1.json',closure_review_bridge='campaign-code/theory411/publication-engineering/closure_review_adoption_v1.py',closure_review_bridge_review='campaign-code/theory411/review-publication/closure-review-bridge-review-v1.json')\n"
        text = replace_once(text, line, '')
        changes.append('Use the already-selected exact partition review directly; no historical410 repair bridge required.')
    compile(text, NEW+role, 'exec')
    return text, edits, changes


def prepared_sources():
    manifest = read(OWN+'source-pins-v1.json')
    for ref in manifest['inputs'].values():
        need(pin(ref['path']) == ref, 'Prepared source changed: '+ref['path'])
    return manifest


def helper_plan():
    sources = prepared_sources()
    outputs, rows = {}, []
    for role, source in sources['helper_sources'].items():
        original = literal(source).read_text()
        text, edits, changes = adapt(role, original)
        outputs[NEW+role] = text.encode()
        rows.append(dict(role=role, origin=pin(source), campaign_token_edits=edits,
                         explicit_changes=changes))
    for name in ('verify_predecessor_v1.py', 'local_binding_review_preflight_v1.py'):
        source = OWN+name+'.in'
        raw = literal(source).read_bytes()
        compile(raw, name, 'exec')
        role = 'publication-engineering/'+name
        outputs[NEW+role] = raw
        rows.append(dict(role=role, origin=pin(source), explicit_changes=['New receiver-derived engineering guard.']))
    return outputs, rows


def closure_gate(commit):
    need(re.fullmatch('[0-9a-f]{40}', commit) is not None, 'Exact closed410 commit required')
    need(git('rev-parse', 'HEAD') == commit, 'HEAD differs from root-selected baseline')
    need(not git('status', '--porcelain'), 'Run generation before opening411, on a clean closed410 tree')
    pointer = read('research-frontier-current.json')
    need(pointer['active_campaign'] == 'Theory410'
         and pointer['active_campaign_status'] == 'actual-clean-closed'
         and pointer['next_campaign_opened'] is False, 'Theory410 is not actually closed with411 unopened')
    command = ['python3', '-B', OLD+'publication-engineering/finish_campaign_v5.py', 'verify-final']
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    need(result.returncode == 0, 'Actual410 final verifier rejected generation: '+result.stderr[-2500:])
    receipt = json.loads(result.stdout)
    need(receipt['status'] == 'PASS' and receipt['head'] == receipt['upstream_head']
         == receipt['remote_head'] == commit and receipt['goal_complete'] is False,
         'Final410 documentary/remote/active-goal gate differs')
    return pointer, receipt


def predecessor_capture(pointer, commit, readiness):
    roles_ref = pointer['root_input_versions']
    roles = checked(roles_ref)
    validation = checked(pointer['current_validation'])
    contract = checked(validation['publication_contract'])
    config = checked(pointer['operational_search'])
    portfolio = checked(roles['inputs']['successor_portfolio'])
    successor = checked(pointer['commitment_scope'])
    need(successor['successor_campaign'] == 411 and successor['campaign_index'] == 2
         and successor['authorized_campaigns'] == [410,411,412,413], 'Complete successor batch differs')
    need(successor['complete_current_inputs']['portfolio'] == roles['inputs']['successor_portfolio'],
         'Complete successor uses another portfolio')
    publication = checked(pointer['active_publication'])
    qref = config['reviewed_frontier']['current_receiver_qualifications']
    qualifications = checked(qref)['qualifications']
    services_ref = config['checked_source_services']['manifest']
    services = checked(services_ref)['services']
    continuity_ref = pin(OLD+'review-continuity/advisory-packet-v2.json')
    need(checked(continuity_ref)['root_selected'] == roles['inputs']['selected_records'],
         'Operative continuity v2 does not consume current selection')
    role = dict(configuration=pointer['operational_search'], manual=pointer['current_manual'],
        current_role_map=roles_ref, selected_records=roles['inputs']['selected_records'],
        publication_decisions=contract['root_publication_decisions'], continuity_advisory=continuity_ref,
        runtime_role_map=pin(OLD+'review-runtime/publication-role-map-v1.json'),
        evidence_adoption=pin(OLD+'root/publication-evidence-adoption-v1.json'),
        qualifications=qref, checked_services=services_ref, publication=pointer['active_publication'],
        successor_portfolio=roles['inputs']['successor_portfolio'], complete_successor=pointer['commitment_scope'],
        current_validation=pointer['current_validation'], actual_clean_closure=pointer['actual_clean_closure'],
        qualification_backend=pin('apoly/reviewed_frontier_qualified.py'))
    inputs = {ref['path']: ref for ref in list(role.values())+list(roles['inputs'].values())}
    for ref in checked(role['evidence_adoption'])['roles'].values():
        inputs[ref['path']] = ref
    for ref in inputs.values():
        need(pin(ref['path']) == ref, 'Current410 reference changed during capture')
        need(subprocess.check_output(['git','show',commit+':'+ref['path']],cwd=ROOT)
             == literal(ref['path']).read_bytes(), 'Current410 input is not committed: '+ref['path'])
    ledger = pin('discovery-frontier/commitments-v1.jsonl')
    need(ledger['bytes'] < CAP, 'Ledger cap exhausted; separately reviewed migration needed')
    return dict(schema='Theory411ExactPredecessorInputs-v1', repository_commit=commit,
        inputs=inputs, roles=role, counts=portfolio['counts'], tests=len(portfolio['tests']),
        qualification_count=len(qualifications), services=len(services),
        publication_counts={k: publication[k] for k in ('cumulative_reviewed_records','cumulative_scoped','cumulative_pending')},
        ledger_prefix=ledger, actual410_final_readiness=readiness,
        root_adjudicated=False, automatic_promotions=0, mathematical_execution_credit=0,
        source_execution_credit=0, authorized_campaigns=[410,411,412,413], campaign_index=2)


def allowed_output(path):
    need(path.startswith((NEW+'publication-engineering/', NEW+'publication-prep/')),
         'Only successor engineering/helper outputs permitted')
    return literal(path)


def prepare_outputs(commit):
    outputs, rows = helper_plan()
    pointer, readiness = closure_gate(commit)
    capture = predecessor_capture(pointer, commit, readiness)
    outputs[NEW+'publication-engineering/predecessor-input-pins-v1.json'] = encoded(capture)
    outputs[NEW+'publication-engineering/predecessor-current-pointer-snapshot-v1.json'] = literal('research-frontier-current.json').read_bytes()
    outputs[NEW+'publication-engineering/baseline-observation-advisory-v1.json'] = encoded(dict(
        schema='Theory411CampaignBaselineObservationAdvisory-v1', repository_commit=commit,
        clean_at_campaign_baseline_inspection=readiness['clean_tree'],
        upstream_head=readiness['upstream_head'], live_remote_head=readiness['remote_head'],
        observation_source=readiness, root_adjudicated=False, root_adoption_required=True,
        automatic_promotions=0, authority='Actual observation before helper installation; root must adopt the opening baseline separately.'))
    for row in rows:
        path = NEW+row['role']; raw = outputs[path]
        row['output'] = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    manifest = dict(schema='Theory411DirectImplementationMigration-v1', repository_commit=commit,
        generator=pin(OWN+'generate_successor_helpers_v1.py'), source_inventory=pin(OWN+'source-pins-v1.json'),
        outputs=rows, inherited_complete_counts=capture['counts'], inherited_tests=capture['tests'],
        inherited_qualification_count=capture['qualification_count'], inherited_services=capture['services'],
        authorized_campaigns=[410,411,412,413], campaign_index=2,
        root_adjudicated=False, automatic_promotions=0, mathematical_execution_credit=0,
        source_execution_credit=0, authority='Engineering only; no opening, research, publication or current mutation.')
    outputs[NEW+'publication-engineering/implementation-manifest-v1.json'] = encoded(manifest)
    for path, raw in outputs.items():
        target = allowed_output(path)
        need(len(raw) < CAP, 'Individual artifact must be strictly below decimal100MB')
        need(not target.exists() or target.read_bytes() == raw, 'Immutable successor output already differs: '+path)
    return outputs, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('inspect','generate'))
    parser.add_argument('--repository-commit')
    parser.add_argument('--root-apply', action='store_true')
    args = parser.parse_args()
    need(not args.root_apply or args.mode == 'generate', 'Apply only after full closure gating')
    if args.mode == 'inspect':
        outputs, rows = helper_plan()
        print(json.dumps(dict(status='PASS-ENGINEERING-PREVIEW', helpers=len(rows),
            total_helper_bytes=sum(map(len,outputs.values())), repository_writes=0,
            no411opening=True, automatic_promotions=0), sort_keys=True))
        return
    need(args.repository_commit is not None, 'Root must select the actual final410 baseline commit')
    outputs, manifest = prepare_outputs(args.repository_commit)
    if args.root_apply:
        # Every path and byte bound was checked before any output is created.
        for path, raw in outputs.items():
            target = allowed_output(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                with target.open('xb') as stream:
                    stream.write(raw)
    print(json.dumps(dict(status='INSTALLED-ENGINEERING-ONLY' if args.root_apply else 'PREVIEW-ONLY',
        helper_count=len(manifest['outputs']), output_count=len(outputs),
        inherited_services=manifest['inherited_services'], inherited_qualifications=manifest['inherited_qualification_count'],
        inherited_counts=manifest['inherited_complete_counts'], campaign_index=2,
        outputs_written=list(outputs) if args.root_apply else [], authority_destinations_written=[],
        root_adjudicated=False, automatic_promotions=0), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
