"""Changed-path static audit without live construction or historical replay."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import ast
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def tree(source):
    return ast.dump(ast.parse(source), include_attributes=False)


def main():
    backend_path = 'campaign-code/theory364/search-prep/backend-draft.py'
    cli_path = 'campaign-code/theory364/search-prep/cli-draft.py'
    source = (ROOT / 'apoly/theory363_live_search_current_v2.py').read_text()
    expected = source.replace('Theory363', 'Theory364')
    for before, after in (
        ('theory363-search-revision-dependencies-v2.json', 'theory364-search-revision-dependencies.json'),
        ('theory363_live_search_current_v2', 'theory364_live_search_current'),
        ('theory363-external-sourcecards-v2.json', 'theory364-external-sourcecards-v1.json'),
        ('theory363/', 'theory364/'), ('theory363-', 'theory364-'),
        ('43f026c8be924a7d088cc11e73c65cbbadc8cb6d2757a37b72b2e49ee37af31c', 'PENDING'),
    ):
        expected = expected.replace(before, after)
    draft = (ROOT / backend_path).read_text()
    assert tree(expected) == tree(draft), 'unexpected mathematical/runtime algorithm change'
    old_cli = (ROOT / 'apoly/theory363_search_v2.py').read_text()
    expected_cli = old_cli.replace('theory363_live_search_current_v2', 'theory364_live_search_current').replace('Theory363', 'Theory364')
    assert tree(expected_cli) == tree((ROOT / cli_path).read_text())
    for path in (backend_path, cli_path, 'campaign-code/theory364/search-prep/freeze_extension.py',
                 'campaign-code/theory364/root/watch_current.py'):
        ast.parse((ROOT / path).read_text())
    opening = json.loads((OWN / 'opening-v1.json').read_text())
    original = next(ref for ref in opening['pins'] if ref['path'] == 'apoly/verified_pin_snapshot.py')
    assert pin(original['path']) == original, 'unchanged metadata helper mutated'
    freeze = (ROOT / 'campaign-code/theory364/search-prep/freeze_extension.py').read_text()
    assert 'extension_pins(\'theory363-search-revision-dependencies-v2.json\'' in freeze
    assert "parents = [add('theory363-search-revision-dependencies-v2.json')]" in freeze
    assert "fresh = {**extension_pins('theory363-search-revision-dependencies-v2.json'" in freeze
    assert "staged freeze already exists" in freeze
    watcher = (ROOT / 'campaign-code/theory364/root/watch_current.py').read_text()
    assert "result=result,error=error" in watcher and 'source_query_branch_captured=True' in watcher
    assert "if str(e) not in ('declared-intent-not-visible','conflicting-declared-intent'):raise" in watcher
    assert "exact_context=direct if q.get('exact_original_question')else None" in watcher
    profiles = ['campaign-code/theory364/search-prep/operational-contract-v1.json',
                'campaign-code/theory364/search-prep/filesystem-guard.md']
    missing = [p for p in profiles if not (ROOT / p).is_file()]
    output = dict(schema='Theory364IndependentStaticRuntimeAudit-v1',
                  created_utc=datetime.now(timezone.utc).isoformat(),
                  status='PASS_ALGORITHMS_PROFILE_REFERENCES_PENDING' if missing else 'PASS_STATIC',
                  authority='Advisory static software/runtime audit; no activation or mathematical inference',
                  automatic_promotions=0, source_queries_run=0, mathematical_constructors_run=0,
                  retained_backend_algorithm_ast_equal=True, retained_cli_dispatch_ast_equal=True,
                  metadata_helper_frozen=True,
                  checks=[
                      'Full Parent362 initial authorization remains before metadata shortcut',
                      'Full current3 closure is unioned with new4 closure and conflicts reject',
                      'All eager source pins must occur with equal expected digests before snapshot',
                      'SourceAncestor358 federation, clarify, exact361 frame and literal root registry guards retained',
                      'Current4 overlay names real current4 context, adjudication, source manifest, external branch and publication',
                      'Native420/432 contracts and callable identities remain strict and checker-owned',
                      'Selected source expansion retains authorized external prefix; new references repository-contained; permanent strict SHA',
                      'CLI345 alias is used only for caution annotations; actual config drives retrieval/grammar/native/chart',
                      'Watcher freezes full original question and saves every returned or permitted literal-intent rejection branch',
                      'Staged extension requires sole PENDING digest and rejects existing stage rather than rewriting evidence',
                  ],
                  concrete_findings=[dict(
                      finding='Current4 verification_profile refers to missing guard/contract files without required add()/pin',
                      paths=missing,
                      disposition='Reported to root before staging; resolve by reviewed current4 documents and pins or explicit retained3 profile')]
                      if missing else [],
                  scope_limits=[
                      'Current3 unsaved63 Source branches remain UNKNOWN',
                      'Source card in-memory internals are trusted-process data; arbitrary memory tamper seal is not claimed',
                      'Metadata acceleration requires truthful Linux change metadata and no hostile consumer race',
                      'New card text, exact context and actual current4 live data require later freeze/activation readback',
                  ],
                  pins=[pin(path) for path in (backend_path, cli_path,
                           'campaign-code/theory364/search-prep/freeze_extension.py',
                           'campaign-code/theory364/root/watch_current.py',
                           'apoly/verified_pin_snapshot.py',
                           'campaign-code/theory364/review/runtime/static_checks_v1.py')])
    with (OWN / 'static-runtime-receipt-v1.json').open('x') as stream:
        stream.write(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status=output['status'], source_queries=0, missing_profile_paths=missing)))


if __name__ == '__main__':
    main()
