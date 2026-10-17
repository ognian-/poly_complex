"""One persistent full current429 owner; normal pre/post query guards retained."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))
from reviewed_frontier_qualified_428 import QualifiedReviewedFrontier


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--config', required=True)
    a = p.parse_args()
    path = ROOT / a.config
    raw = path.read_bytes()
    config = json.loads(raw)
    manifest = json.loads((ROOT / config['reviewed_frontier']['manifest']['path']).read_bytes())
    new = [row for lib in manifest['libraries'] if lib['campaign'] == 'Theory429'
           for row in json.loads((ROOT / lib['records']['path']).read_bytes())['records']]
    start = time.monotonic()
    owner = QualifiedReviewedFrontier(config)
    construction_seconds = time.monotonic() - start
    queries = []
    try:
        info = owner.info()
        for row in new:
            began = time.monotonic()
            result = owner.query(row['id'], 1)
            matches = result['matches']
            passed = len(matches) == 1 and matches[0]['id'] == row['id'] and matches[0]['exact_address'] is True
            passed = passed and result['library_records'] == info['records'] and result['native_checker_calls'] == 0
            passed = passed and result['Source_instances'] == 0 and result['automatic_promotions'] == 0
            got=matches[0]['record']if matches else{}
            field_checks={k:got.get(k)==row.get(k)for k in ['actual_receiver','statement','remaining_operand','next_exact_test','callable_services','authority_class']}
            field_checks['guards_preserved']=set(row.get('guards',[]))<=set(got.get('guards',[]))
            field_checks['current_qualification_present']=isinstance(got.get('current_receiver_qualification'),dict)
            field_checks['root_adjudicated']=got.get('root_adjudicated')is True
            field_checks['authority']=got.get('automatic_promotions')==0 and got.get('semantic_executable')is False and got.get('native_ports')==0 and got.get('full_parent_closed')is False
            passed=passed and all(field_checks.values())
            queries.append(dict(question=row['id'], elapsed_seconds=round(time.monotonic() - began, 6),
                                passed=passed, field_checks=field_checks, result=result))
        owner.verify()
        assert path.read_bytes() == raw
    finally:
        owner.close()
    print(json.dumps(dict(schema='Theory429PersistentFullPublicQueryBatch-v1',
        status='PASS' if len(new) == 35 and all(q['passed'] for q in queries) else 'FAIL',
        configuration=dict(path=a.config, bytes=len(raw), sha256=sha256(raw).hexdigest()),
        record_count=info['records'], exact_query_count=len(queries), queries=queries,
        owner_construction_seconds=round(construction_seconds, 6),
        elapsed_seconds=round(time.monotonic() - start, 6),
        full_current_data=True, initial_and_final_verification=True,
        each_query_uses_unmodified_production_pre_and_post_verification=True,
        initialization_count=1, automatic_promotions=0, source_credit=0,
        native_execution=False, root_adjudicated=False), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
