#!/usr/bin/env python3
"""Four independent literal hard-output spelling probes, without Source."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def utc():
    return datetime.now(timezone.utc).isoformat()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(path, value):
    if path.exists():
        raise RuntimeError('Do not overwrite frozen evidence: ' + str(path))
    path.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + '\n')


def main():
    questions=[]
    for client in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']:
        path='benchmark-clients/'+client+'-v31.json'
        spec=json.loads((ROOT/path).read_text())
        types=[o['expected_type'] for o in spec['hard_obligations']]
        question=' '.join(types)
        args=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py',
              '--config','search-current.json','query',question,'--reviewed-only','--limit','4']
        questions.append(dict(client_id=client, client_spec=pin(path),
                              question=question, hard_output_types=types, argv=args,
                              question_reason='Type-only spelling probe supplements the broad hard-operand sentinel; absence is only literal absence in this frozen written library.'))
    before=pin('search-current.json')
    write(OUT/'supplemental-question-manifest-v1.json',dict(
        schema='Theory375BlindSupplementalQuestions-v1',frozen_utc=utc(),questions=questions,
        configuration=before,automatic_promotions=0,Source_boots_planned=0,
        native_checker_calls_planned=0,first_pass_receipt=pin('campaign-code/theory375/blind/execution-manifest-v1.json')))
    def run(q):
        start=utc()
        result=subprocess.run(q['argv'],cwd=ROOT,text=True,capture_output=True)
        end=utc()
        path='campaign-code/theory375/blind/'+q['client_id']+'-hard-types-stdout-v1.json'
        err='campaign-code/theory375/blind/'+q['client_id']+'-hard-types-stderr-v1.txt'
        if (ROOT/path).exists() or (ROOT/err).exists():
            raise RuntimeError('Do not overwrite existing response')
        (ROOT/path).write_text(result.stdout)
        (ROOT/err).write_text(result.stderr)
        actual=json.loads(result.stdout)['result']['reviewed_frontier'] if result.returncode==0 else {}
        receipt=dict(client_id=q['client_id'],start_utc=start,end_utc=end,argv=q['argv'],
                     returncode=result.returncode,stdout=pin(path),stderr=pin(err),
                     eligible_records=actual.get('eligible_records'),
                     library_records=actual.get('library_records'),
                     displayed_ids=[m['id'] for m in actual.get('matches',[])],
                     Source_instances=actual.get('Source_instances'),
                     native_checker_calls=actual.get('native_checker_calls'),
                     receiver_scope_binding=actual.get('receiver_scope_binding'),
                     automatic_promotions=actual.get('automatic_promotions'))
        write(OUT/(q['client_id']+'-hard-types-run-v1.json'),receipt)
        return receipt
    with ThreadPoolExecutor(max_workers=4) as pool:
        runs=list(pool.map(run,questions))
    if pin('search-current.json')!=before:
        raise RuntimeError('Configuration changed during supplemental pass')
    write(OUT/'supplemental-execution-manifest-v1.json',dict(
        schema='Theory375BlindSupplementalExecution-v1',completed_utc=utc(),runs=runs,
        pinned_configuration_unchanged=True,Source_boots=sum(r['Source_instances'] or 0 for r in runs),
        native_checker_calls=sum(r['native_checker_calls'] or 0 for r in runs),automatic_promotions=0))
    print(json.dumps(runs,indent=2))


if __name__=='__main__':
    main()
