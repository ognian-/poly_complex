"""Freeze static source/registry/code checks without importing campaign code."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import ast
import json

ROOT = Path(__file__).resolve().parents[4]
DEST = Path(__file__).resolve().parent

def read(p): return json.loads((ROOT / p).read_text())
def pin(p): return dict(path=p, sha256=sha256((ROOT / p).read_bytes()).hexdigest())

docs = ['theory361-source-context-manifest-v3.json',
        'campaign-code/theory361/search-staging-receipt.json',
        'theory361-search-current.json', 'adjudication/theory361/manifest.json',
        'theory361-compact-guard-refinement.json',
        'theory361-compact-adjudication.md']
frozen = [pin(p) for p in docs]
checks, failures = {}, []
def check(ok, label):
    checks[label] = bool(ok)
    if not ok: failures.append(label)

spans = []
for source in read(docs[0])['sources']:
    for span in source.get('selected_passages', []):
        primary = span.get('physical_path', source['physical_source']['path'])
        start = span.get('source_line_start', span.get('start_line'))
        end = span.get('source_line_end', span.get('end_line'))
        selected = (ROOT / span['path']).read_bytes()
        raw = (ROOT / primary).read_bytes()
        expected = b''.join(raw.splitlines(keepends=True)[start-1:end])
        check(selected == expected, 'exact_source_slice_' + source['source_id'] + '_' + span['path'])
        spans.append(dict(source_id=source['source_id'], selected=pin(span['path']),
                          primary=pin(primary), start_line=start, end_line=end,
                          exact_source_slice=selected == expected))
check(len(spans) == 154, 'all154_selected_source_spans')

stage = read(docs[1]); installed = []
for ref in stage['files']:
    actual = pin(ref['path'])
    check(actual['sha256'] == ref['sha256'], 'installed_stage_bytes_' + ref['path'])
    installed.append(actual)
check(len(installed) == 46, 'all46_declared_staging_files')

registry = read(docs[3])
for ref in [registry['records'], registry['parent_manifest']] + registry['pins']:
    check(pin(ref['path'])['sha256'] == ref['sha256'], 'registry_raw_pin_' + ref['path'])
parent = read(registry['parent_manifest']['path'])
parent_bytes = (ROOT / parent['records']['path']).read_bytes()
record_bytes = (ROOT / registry['records']['path']).read_bytes()
rows = [json.loads(line) for line in record_bytes.splitlines()]
check(record_bytes.startswith(parent_bytes), 'registry_append_only_parent_prefix')
check(len(parent_bytes) == registry['inherited_prefix_bytes'], 'registry_parent_prefix_length')
check(sha256(parent_bytes).hexdigest() == registry['inherited_prefix_sha256'], 'registry_parent_prefix_sha')
check(len(rows) == registry['record_count'] == 80, 'all80_literal_registry_rows')
check(len({r['id'] for r in rows}) == 80, 'all80_unique_registry_ids')
check(all(r.get('adjudicated_by') == 'root' and type(r.get('automatic_promotions')) is int
          and r['automatic_promotions'] == 0 for r in rows), 'registry_strict_root_zero_promotion')

code = []
for p in ['apoly/theory361_source.py', 'apoly/theory361_live_search_current.py',
          'apoly/theory361_services.py', 'apoly/theory361_interfaces.py',
          'apoly/theory361_search.py', 'apoly/theory361_adjudication.py']:
    ast.parse((ROOT / p).read_text(), filename=p)
    code.append(pin(p))
text = (ROOT / 'apoly/theory361_services.py').read_text()
check("DEPENDENCY_SHA='PENDING'" in text, 'service_review_is_pre_activation')
check("CACHE_ROOT = Path('/tmp/poly-complex/theory361-atlas')" in
      (ROOT / 'apoly/theory361_source.py').read_text(), 'source_cache_explicit_writable_tmp')
config = read(docs[2])
check(config['data'] == dict(atlas='atlas-deltas/theory361-current/atlas/manifest.json',
                            grammar='atlas-deltas/theory361-compact/grammar-manifest.json',
                            coordinates='theory361-compact-coordinate-delta.json',
                            registry='adjudication/theory267/operational-records-v1.jsonl.gz'),
      'configured_data_current_compact')
check(config['current_root_adjudication'] == 'theory361-commitment-adjudication-v3.json'
      and config['source_context_manifest'] == 'theory361-source-context-manifest-v3.json',
      'configured_authority_v3')
check(config['retained_question_context']['manifest'] == 'theory361-question-context-v3.json',
      'configured_question_context_v3')
check(type(config['automatic_promotions']) is int and config['automatic_promotions'] == 0,
      'configured_strict_zero_promotion')
check(all(pin(ref['path']) == ref for ref in frozen), 'documents_stable_during_static_review')

report = dict(schema='Theory361IndependentStaticSourceCodeAdvisory-v1',
    created_at_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
    authority='independent advisory; root solely admits mathematics and activates services',
    checker=pin(str(Path(__file__).resolve().relative_to(ROOT))), frozen_documents=frozen,
    source_slices=spans, installed_declared_files=installed, inspected_code=code,
    checks=checks, defects=failures, all_checks_pass=not failures,
    semantic_findings=[
      'The source/cache wrapper retains inherited metadata, annotations, retrieval and guards; its explicit derived cache location is under /tmp.',
      'Current query context uses exact original question equality and remains advisory with no inferred literal receiver input.',
      'The current source query advertises the excerpt, candidate, inherited360 admission and compact field-guard refinements without automatic promotion.',
      'Services require declared exact input/output sorts, literal supplied packets, strict integer zero promotions, inherited verification and sole activation-digest normalization.',
      'The compact field refinement distinguishes the chosen K-marked eta=-zeta3^2 map/CM operators from the eta=-1 Q-defined alternative and ten Q-cones.',
      'Degree9, individual rank2 three-saturation, complete compact fibres, GL10 marking debt, total-cone-sum saturation debt and separate affine seam debt remain guarded.'],
    nonclaims=[
      'No campaign constructor was executed or old proof replayed.',
      'AST parsing does not validate runtime behavior.',
      'This unactivated-service receipt does not certify activation, source query execution, halo, trajectory or campaign closure.',
      'Full primary-source theorems remain unimported; byte-exact excerpts are selected source-scoped premises or leads.',
      'Current atlas new_counts retains historical main-phase counts; combined main+compact counts are 110 nodes,362 edges,100 routes,100 residuals and0 higher cells.'])
out = DEST / 'static-source-code-receipt-v1.json'
assert not out.exists()
out.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
print(json.dumps(dict(output=str(out.relative_to(ROOT)), sha256=sha256(out.read_bytes()).hexdigest(),
                      all_checks_pass=report['all_checks_pass'], defects=failures,
                      source_spans=len(spans), installed_files=len(installed), checks=len(checks))))
