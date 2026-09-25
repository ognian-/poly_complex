"""Read-only historical source-role checks; writes only new T264 advisories.

These predicates never authorize an executable rule or prove historical
mathematics. Main-agent admission remains separate.
"""
import argparse
from collections import Counter
import gzip
import json

import theory264_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory261_bulk_residuals import ResidualReview
from theory260_bulk_review import ERRORS
from theory257_adjudication import ROOT, canonical, file_sha, install, json_data


def residuals(write=False):
    rows = [r for r in selected() if r['collection'] == 'residual_signatures']
    reader = ResidualReview(rows)
    output, exceptions = [], []
    for row in rows:
        try:
            result = reader.adjudicate(row)
            result.update(schema='Theory264ResidualSourceRoleAdvisory-v1',
                          baseline_commit=BASELINE,
                          semantic_review_complete=False,
                          individually_manually_reviewed=False,
                          mathematical_claim_verified=False,
                          main_adjudication_status='pending',
                          automatic_promotions=0)
            result.pop('theory261_review_stage', None)
            result['theory264_review_stage'] = 'inherited-declaration-predicate'
            output.append(result)
        except ERRORS as error:
            exceptions.append({'record_id': row['record_id'], 'reason': str(error),
                               'selected_payload': row['payload'],
                               'payload_sha256': row['payload_sha256']})
    assert all(reader.s.verify_unchanged().values())
    summary = {
        'schema': 'Theory264ResidualSourceRoleAdvisorySummary-v1',
        'baseline_commit': BASELINE, 'allocated': len(rows),
        'source_role_predicate_checked': len(output),
        'exceptions': exceptions,
        'by_kernel': dict(Counter(r['kernel_id'] for r in output)),
        'source_pins': reader.s.pins,
        'selection_manifest': MANIFEST,
        'selection_manifest_sha256': file_sha(ROOT / MANIFEST),
        'code_pins': {p: file_sha(ROOT / p) for p in (
            'apoly/theory264_bulk_advisory.py', 'apoly/theory264_bulk_selection.py',
            'apoly/theory263_bulk_selection.py', 'apoly/theory261_bulk_residuals.py',
            'apoly/theory260_bulk_residuals.py', 'apoly/theory261_bulk_review.py',
            'apoly/theory258_bulk_tail.py')},
        'meaning': 'Inherited exact source-declaration predicates only; no per-row fresh mathematical review, source authority upgrade, or old experiment replay.',
        'main_adjudication_status': 'pending', 'automatic_promotions': 0}
    if write:
        path = 'adjudication/theory264/residual-rule-checks-v1.jsonl.gz'
        install(path, gzip.compress(''.join(canonical(r) + '\n' for r in output).encode(), mtime=0))
        summary['records'] = path
        summary['records_sha256'] = file_sha(ROOT / path)
        install('theory264-bulk-residual-review.json', json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k not in {'source_pins', 'code_pins'}}, indent=2))
    return output, exceptions, summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    residuals(parser.parse_args().write)
