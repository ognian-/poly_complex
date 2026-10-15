"""Stage the exact inherited 417 policy route and root's corrected manual input."""
from pathlib import Path
from hashlib import sha256
import ast, difflib, json

R = Path(__file__).resolve().parents[3]
E = Path(__file__).parent

def pin(p):
    b = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=sha256(b).hexdigest())

files, patches = [], []
for name in ('publish_scoped_math_v3.py', 'preflight_v3.py'):
    installed = R / 'campaign-code/theory418/publication-prep' / name
    original = installed.read_text()
    expected_manual_occurrences = 2 if name == 'publish_scoped_math_v3.py' else 1
    assert original.count('manual-input-v1.md') == expected_manual_occurrences
    revised = original.replace('manual-input-v1.md', 'manual-input-v2.md')
    if name == 'publish_scoped_math_v3.py':
        old = "assert policy_route['entrypoint'] in ('apoly/policy_bound_search_393.py','apoly/policy_bound_search_415.py','apoly/policy_bound_search_416.py')"
        new = "assert policy_route['entrypoint'] in ('apoly/policy_bound_search_393.py','apoly/policy_bound_search_415.py','apoly/policy_bound_search_416.py','apoly/policy_bound_search_417.py')"
        assert revised.count(old) == 1
        revised = revised.replace(old, new)
    ast.parse(revised)
    staged = E / 'proposed-helpers-v10/publication-prep' / name
    staged.parent.mkdir(parents=True, exist_ok=True)
    assert not staged.exists() or staged.read_text() == revised
    staged.write_text(revised)
    files.append(dict(staged=pin(staged), destination=str(installed.relative_to(R)), installed_before=pin(installed)))
    patches.append(''.join(difflib.unified_diff(original.splitlines(True), revised.splitlines(True), fromfile=str(installed.relative_to(R)), tofile=str(staged.relative_to(R)))))

stage = dict(schema='Theory418RetainedRouteManualHelperStage-v10', files=files,
    changes=['Allow exactly the inherited policy_bound_search_417.py entrypoint while retaining its exact implementation, qualified-entrypoint, policy and native-count guards',
             'Select root/manual-input-v2.md in both publisher reads and the preflight required-input list'],
    manual_input=pin(R / 'campaign-code/theory418/root/manual-input-v2.md'),
    already_installed_finish_helper=pin(E / 'finish_campaign_v7.py'),
    all_sealed_research_bytes_unchanged=True, publication_evidence_adoption_unchanged=True,
    root_adjudicated=False, automatic_promotions=0)
(E / 'publication-helper-stage-map-v10.json').write_text(json.dumps(stage, indent=2) + '\n')
(E / 'publication-helper-stage-diff-v10.patch').write_text(''.join(patches))
(E / 'install_qualified_helpers_v10.py').write_text((E / 'install_qualified_helpers_v2.py').read_text().replace('publication-helper-stage-map-v2.json', 'publication-helper-stage-map-v10.json'))
print(json.dumps(stage, indent=2))
