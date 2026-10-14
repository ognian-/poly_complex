"""Adopt the sealed actual postactivation public review without changing outcomes."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory408/'
P = D + 'review-publication/public/'


def read(path):
    return json.loads((R / path).read_text())


def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def check(item):
    assert pin(item['path']) == {key: item[key] for key in ('path', 'bytes', 'sha256')}, item


seal_path = P + 'seal-public-review-v1.json'
advisory_path = P + 'review-advisory-v1.json'
review = read(advisory_path)
seal = read(seal_path)
assert review['status'] == seal['status'] == 'PASS'
for item in seal['files']:
    check(item)
assert review['current_configuration'] == pin('theory408-search-current-v2.json')
assert review['current_manual'] == pin('theory408-search-manual-v2.md')
assert review['current_required_qualification_count'] == 26
assert review['literal_fenced_commands'] == 18
assert len(review['checked_invocations']) == 16
assert all(item['passed'] for item in review['checked_invocations'])
assert review['aliases_equal_published_snapshots']
assert review['published_manual_and_config_unchanged']
extension_review = D + 'review-publication/qualification-extension-review-v1.json'
residual_review = D + 'review-publication/qualification-extension-v1/engineering-review-v1.json'
assert read(extension_review)['status'] == 'PASS-ADVISORY'
assert read(residual_review)['status'] == 'PASS-ADVISORY'
projection_path = P + 'current8-residual-projections-v1.json'
projections = read(projection_path)
assert projections['status'] == 'PASS' and projections['automatic_promotions'] == 0
assert len(projections['rows']) == 8
assert len({item['record_id'] for item in projections['rows']}) == 8
assert all(item['superseded_next_test_explicitly_guarded'] for item in projections['rows'])
review.update(
    root_adjudicated=True,
    root_adoption_required=False,
    root_adoption=dict(
        adjudicated_by='root', automatic_promotions=0, changes=[],
        mathematical_or_execution_outcomes_changed=False,
        source_advisory=pin(advisory_path), sealed_public_review=pin(seal_path),
        independent_qualification_extension_review=pin(extension_review),
        independent_residual_projection_review=pin(residual_review),
        actual_current_residual_projections=pin(projection_path),
        current_qualification_extension=pin(D + 'root/current-qualification-extension-v1.json'),
        review_scope=(
            'Exact sealed actual postactivation executions on v2 configuration/manual, '
            'all 26 mandatory qualifications, eight current residual projections, '
            'the full current 89-record view and published authority boundaries. '
            'Partial outputs remain partial; no native edge or full benchmark claim.'
        ),
    ),
)
target = R / D / 'root/public-validation/review-v1.json'
raw = (json.dumps(review, sort_keys=True, indent=2) + '\n').encode()
target.parent.mkdir(exist_ok=True)
if target.exists():
    assert target.read_bytes() == raw
else:
    target.write_bytes(raw)
print('Root adopted actual public review: 16 service cases; 18 literal manual commands.')
