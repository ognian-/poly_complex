"""Ninth-frame residual declarations; no old experiment or theorem replay."""
import argparse
from collections import Counter
import gzip
import json
import theory266_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory261_bulk_residuals import ResidualReview
from theory260_bulk_review import ERRORS
from theory257_adjudication import ROOT, canonical, file_sha, install, json_data


def run(write=False):
    rows = [r for r in selected() if r['collection'] == 'residual_signatures']
    assert len(rows) == 500
    reader, output, exceptions = ResidualReview(rows), [], []
    for row in rows:
        try:
            result = reader.adjudicate(row)
            result.update(schema='Theory266ResidualSourceRoleAdvisory-v1',
                baseline_commit=BASELINE, semantic_review_complete=False,
                individually_manually_reviewed=False, mathematical_claim_verified=False,
                main_adjudication_status='pending', automatic_promotions=0,
                selected_payload=row['payload'], payload_sha256=row['payload_sha256'])
            result.pop('theory261_review_stage', None)
            result['theory266_review_stage'] = 'inherited-declaration-predicate'
            output.append(result)
        except ERRORS as error:
            exceptions.append({'record_id': row['record_id'], 'reason': str(error),
                'selected_payload': row['payload'], 'payload_sha256': row['payload_sha256']})
    assert all(reader.s.verify_unchanged().values())
    contracts = ['theory258-observer-review.md', 'theory259-bulk-residuals.md',
                 'theory260-bulk-residuals.md', 'theory261-bulk-residuals.md']
    summary = {'schema': 'Theory266ResidualSourceRoleAdvisorySummary-v1',
        'baseline_commit': BASELINE, 'allocated': len(rows),
        'source_role_predicate_checked': len(output), 'exceptions': exceptions,
        'by_kernel': dict(Counter(r['kernel_id'] for r in output)),
        'source_pins': reader.s.pins,
        'source_contract_pins': {p: file_sha(ROOT / p) for p in contracts},
        'selection_manifest': MANIFEST, 'selection_manifest_sha256': file_sha(ROOT / MANIFEST),
        'code_pins': {p: file_sha(ROOT / p) for p in (
            'apoly/theory266_bulk_review_residuals.py', 'apoly/theory266_bulk_selection.py',
            'apoly/theory261_bulk_residuals.py', 'apoly/theory260_bulk_residuals.py')},
        'meaning': 'Existing exact source-declaration contracts on new rows; no mathematical replay, no iff inferred from zero_means, no source authority upgrade.',
        'main_adjudication_status': 'pending', 'automatic_promotions': 0}
    if write:
        path = 'adjudication/theory266/residual-rule-checks-v1.jsonl.gz'
        install(path, gzip.compress(''.join(canonical(r) + '\n' for r in output).encode(), mtime=0))
        summary.update(records=path, records_sha256=file_sha(ROOT / path))
        install('theory266-bulk-residual-review.json', json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith('pins')}, indent=2))
    return output, exceptions, summary


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--write', action='store_true')
    run(p.parse_args().write)
