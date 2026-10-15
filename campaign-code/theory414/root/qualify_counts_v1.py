"""Root count clarification: opening investigations and successor partitions differ.

Preserves every mathematical row. No new proof, binding closure or execution.
"""
import gzip
import hashlib
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory414/'
H = D + 'root/'
sys.path[:0] = [str(R / D / 'publication-prep'), str(R / D / 'publication-engineering')]
from compact_questions_v1 import context_inventory
from derive_context_counts_v1 import derive_counts
from finish_campaign_v5 import qualified_coverage_counts

def read(p):
    b = (R / p).read_bytes()
    return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)

def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def write(p, x):
    raw = (json.dumps(x, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode()
    if p.endswith('.gz'):
        raw = gzip.compress(raw, mtime=0)
    assert len(raw) < 100_000_000
    path = R / p
    if path.exists():
        assert path.read_bytes() == raw, p
    else:
        path.write_bytes(raw)
    return pin(p)

scope = read(H + 'execution-scope-v1.json')
hist = context_inventory(scope)
cp = H + 'complete-receiver-coverage-v1.json.gz'
cov = read(cp)
life = read(H + 'local-debt-lifecycle-v1.json')
opening = read(scope['operative_binding_view']['path'])
admission_path = H + 'binding-completion-admission-v1.json'
admission = read(admission_path)
portfolio = read(H + 'successor-test-portfolio-v1.json')
c = derive_counts(hist, cov, opening, admission, life)
assert (c['new_completed_bindings'], c['new_completed_contexts'], c['successor_pending_bindings']) == (12, 49, 2275)
old = {k: cov[k] for k in ['active_contexts', 'completed_input_contexts']}
fixed = dict(active_contexts=c['opening_investigated_contexts'], completed_input_contexts=c['inherited_completed_contexts'])
qualified = dict(cov)
qualified.update(fixed)
qualified.update(
    root_adoption_required=False, original_coverage=pin(cp),
    count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',
    inherited_completed_contexts=c['inherited_completed_contexts'], newly_completed_contexts=c['new_completed_contexts'],
    opening_investigation_bindings=c['opening_investigated_bindings'], opening_investigation_contexts=c['opening_investigated_contexts'],
    completed_local_bindings=c['successor_completed_bindings'], successor_completed_contexts=c['successor_completed_contexts'],
    successor_pending_bindings=c['successor_pending_bindings'], successor_pending_contexts=c['successor_active_contexts'])
qualified_pin = write(H + 'complete-receiver-coverage-count-qualified-v1.json.gz', qualified)
source = read(portfolio['source_consumer_probes']['path'])
assert (source['current_consumer_pairs'], source['inherited_consumer_pairs']) == (761, 647)
q = dict(
    schema='Theory414CoverageCountSemanticsQualification-v1', status='PASS', root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
    coverage=pin(cp), qualified_coverage=qualified_pin,
    historical_context_inventory=scope['complete_inputs']['historical_contexts'], discussion_context_addendum=hist['discussion_context_addendum'],
    opening_operative_view=scope['operative_binding_view'], local_debt_lifecycle=pin(H + 'local-debt-lifecycle-v1.json'), binding_completion_admission=pin(admission_path),
    all_rows_and_mathematical_claims_unchanged=True, root_adoption_status_qualified=True,
    original_investigation_header=old, qualified_investigation_header=fixed, header_correction_required=(old != fixed), derived_counts=c,
    source_consumer_count_semantics=dict(frozen_root_source_context_field='source_consumer_pairs',
        meaning='761 current source-consumer pairs retain all 647 inherited pairs and append 114 links; source identity growth is counted separately.',
        inherited=647, new=114, current_total=761, actual_current_view=portfolio['source_consumer_probes'], no_inherited_or_current_consumer_dropped=True))
mapping = {'historical_contexts':'historical_contexts', 'completed_contexts':'successor_completed_contexts',
    'completed_local_bindings':'successor_completed_bindings', 'inherited_completed_contexts':'inherited_completed_contexts',
    'newly_completed_binding_count':'new_completed_bindings', 'newly_completed_contexts':'new_completed_contexts',
    'opening_investigation_bindings':'opening_investigated_bindings', 'opening_investigation_contexts':'opening_investigated_contexts',
    'successor_pending_bindings':'successor_pending_bindings', 'successor_pending_contexts':'successor_active_contexts'}
q.update({k:c[v] for k,v in mapping.items()})
assert qualified_coverage_counts(q, cov, qualified, hist, opening, life, admission) == c
write(H + 'count-semantics-qualification-v1.json', q)
print(json.dumps(dict(status='PASS', counts=c, rows_changed=False), sort_keys=True))
