"""Prepare direct Theory410 helpers from exact committed final409 sources.

Only campaign namespaces and explicitly listed engineering changes are made.
Historical input files are never copied, rewritten or inferred from a v1 name.
The outputs are candidate helpers; root decides whether to invoke publication.
"""
from pathlib import Path
from hashlib import sha256
import io
import json
import re
import subprocess
import tokenize

ROOT = Path(__file__).resolve().parents[3]
BASELINE = 'e75655eaac64d1431cc09ae1f9b03b33b9396e29'
PREFIX = 'campaign-code/theory410/'
SOURCE_PREFIX = 'campaign-code/theory409/'
SOURCE_MANIFEST = SOURCE_PREFIX + 'publication-engineering/implementation-manifest-v1.json'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def baseline_source(path):
    raw = (ROOT / path).read_bytes()
    committed = subprocess.check_output(['git', 'show', BASELINE + ':' + path], cwd=ROOT)
    need(raw == committed, 'Changed baseline implementation: ' + path)
    return raw


def freeze(path, raw):
    need(type(path) is str and '..' not in Path(path).parts
         and path.startswith((PREFIX + 'publication-engineering/', PREFIX + 'publication-prep/')),
         'Engineering output boundary')
    target = ROOT / path
    need(target.resolve() == target and not target.is_symlink(), 'Nonliteral output')
    target.parent.mkdir(parents=True, exist_ok=True)
    need(not target.exists() or target.read_bytes() == raw, 'Immutable output differs: ' + path)
    if not target.exists():
        target.write_bytes(raw)
    return pin(path)


def advance(text):
    """Migrate current/predecessor/successor namespaces; retain older history."""
    mapping = {'408': '409', '409': '410', '410': '411'}
    kinds = {tokenize.STRING, tokenize.NAME, tokenize.COMMENT}
    if hasattr(tokenize, 'FSTRING_MIDDLE'):
        kinds.add(tokenize.FSTRING_MIDDLE)
    edits, tokens = [], []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        old = value = token.string
        if token.type == tokenize.NUMBER and value in mapping:
            value = mapping[value]
        elif token.type in kinds:
            value = re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(408|409|410)(?![0-9])',
                           lambda m: m[1] + mapping[m[2]], value)
            value = re.sub(r'(?<![A-Za-z0-9_])(408|409|410)(?![A-Za-z0-9_])',
                           lambda m: mapping[m[1]], value)
        if old != value:
            edits.append(dict(line=token.start[0], token_type=tokenize.tok_name[token.type],
                              before=old, after=value))
        tokens.append(token._replace(string=value))
    return tokenize.untokenize(tokens), edits


def replace_once(text, old, new):
    need(text.count(old) == 1, 'Reviewed migration site changed: ' + old[:90])
    return text.replace(old, new)


def adapt(role, original):
    text, edits = advance(original)
    changes = []
    if role == 'publication-prep/campaign_context_v1.py':
        text = replace_once(text,
            "    require(scope['authorized_campaigns']==[CAMPAIGN] and scope['requested_campaign_count']==1,'Wrong single-campaign authorization')",
            "    from campaign_authorization_v1 import validate_batch_authorization\n    validate_batch_authorization(scope,capture,baseline)")
        changes.append('Exact four-campaign authorization and current index; no single-campaign assumption.')
    if role == 'publication-engineering/prepare_support_advisory_v1.py':
        text = replace_once(text, '    validate_baseline(b,capture)',
            "    capture.update(authorized_campaigns=b['authorized_campaigns'], requested_campaign_count=b['requested_campaign_count'], campaign_index=b['campaign_index'])\n    from campaign_authorization_v1 import validate_batch_authorization\n    validate_batch_authorization(scope,capture,b)\n    validate_baseline(b,capture)")
        changes.append('Capture exact batch metadata from immutable root baseline.')
    if role == 'publication-prep/finalize_continuity_v2.py':
        text = replace_once(text, "draft['successor_campaign'] = 411",
            "draft['successor_campaign'] = 411\ndraft['campaign_index'] = scope['campaign_index'] + 1\ndraft['completed_campaigns_in_batch'] = scope.get('completed_campaigns_in_batch', []) + [410]\ndraft['enclosing_goal_completion_requires_aggregate_review'] = True")
        changes.append('Successor increments batch index, records current campaign without opening successor.')
    if role == 'publication-engineering/finish_campaign_v4.py':
        text = replace_once(text,
            'return dict(campaign_scope_achieved=True,goal_scope_achieved=True,eligible_for_tool_goal_completion=True,goal_complete=False,enclosing_goal_still_active=True,automatic_promotions=0)',
            'return dict(campaign_scope_achieved=True,goal_scope_achieved=False,eligible_for_tool_goal_completion=False,goal_complete=False,enclosing_goal_still_active=True,enclosing_goal_completion_requires_aggregate_review=True,automatic_promotions=0)')
        text = replace_once(text,
            "pointer.update(frontier_manifest=mp,campaign_closure=closure,campaign_goal=load_baseline()['goal'],",
            "pointer.update(last_published_campaign=C,frontier_manifest=mp,campaign_closure=closure,campaign_goal=load_baseline()['goal'],")
        changes.append('Per-campaign final readiness cannot complete enclosing goal; current published pointer set explicitly.')
    if role == 'publication-prep/publish_scoped_math_v2.py':
        text = replace_once(text,
            "input_path('residual_handoff'),'campaign-code/theory410/review-runtime/review-v1.json']:",
            "input_path('residual_handoff'),read('campaign-code/theory410/root/publication-evidence-adoption-v1.json')['roles']['runtime']['path']]:")
        changes.append('Current runtime preflight resolves exact adopted role instead of guessing review-v1.')
    compile(text, PREFIX + role, 'exec')
    return text, edits, changes


def main():
    source_manifest = json.loads(baseline_source(SOURCE_MANIFEST))
    outputs = []
    for oldrow in source_manifest['outputs']:
        role = oldrow['role']
        source = SOURCE_PREFIX + role
        original = baseline_source(source).decode()
        text, edits, changes = adapt(role, original)
        outputs.append(dict(role=role, origin=pin(source),
                            campaign_token_edits=edits, explicit_changes=changes,
                            output=freeze(PREFIX + role, text.encode())))
    manifest = dict(schema='Theory410DirectImplementationMigration-v1', repository_commit=BASELINE,
        source_manifest=pin(SOURCE_MANIFEST), outputs=outputs,
        current_predecessor_input_contract=pin(PREFIX+'publication-engineering/predecessor-input-pins-v1.json'),
        predecessor_closure_schema_review=pin(SOURCE_PREFIX+'review-publication/closure-schema-review-v1.json'),
        authority='Candidate engineering only; fresh review and root adoption required before publication.',
        automatic_promotions=0, mathematical_execution_credit=0, source_execution_credit=0,
        historical_evidence_rewritten=False, root_adjudicated=False)
    ref = freeze(PREFIX+'publication-engineering/implementation-manifest-v1.json',
                 (json.dumps(manifest,indent=2,sort_keys=True)+'\n').encode())
    print(json.dumps(dict(status='PASS-ENGINEERING-ONLY', implementation_count=len(outputs),
                          manifest=ref, authority_destinations_written=[], automatic_promotions=0)))


if __name__ == '__main__':
    main()
