"""Eighth disjoint frame, explicitly configured over the immutable T263 reader.

Only source-role applicability is computed; main decisions remain separate.
"""
import argparse,json
import theory263_bulk_selection as reader
from theory257_adjudication import ROOT,file_sha,install,json_data

BASELINE='1bbe7a5a9f235593af666d335a37d8cd8a33eabe'
OLD='adjudication/theory264/operational-records-v1.jsonl.gz'
PRIOR='adjudication/theory264/coverage-v1.json'
_install=install

def exclusion():
    c=reader.read_json(PRIOR)
    assert c['historical_population']==279845 and c['combined_reviewed']==195933
    assert c['combined_registry']['path']==OLD and file_sha(ROOT/OLD)==c['combined_registry']['sha256']
    rows=reader.read_gzip(OLD);ids={(r['collection'],r['id']) for r in rows}
    assert len(ids)==len(rows)==195933 and len({r['id'] for r in rows})==len(rows)
    return ids,{p:file_sha(ROOT/p) for p in (OLD,PRIOR)}

def current_install(path,data):
    if path==reader.MANIFEST:
        d=json.loads(data)
        d.pop('exclusion_equals_five_prior_selections_plus_targeted24',None)
        d.update(schema='Theory265EighthDisjointFrame-v1',
                 exclusion_definition='exact Theory264 registry: seven disjoint tranches plus24 targeted records',
                 configuration_code_pin=file_sha(ROOT/'apoly/theory265_bulk_selection.py'),
                 baseline_publication_pins={p:file_sha(ROOT/p) for p in
                     ('theory264-publication.json','atlas-deltas/theory264/atlas/manifest.json','atlas-deltas/theory264/grammar-manifest.json')})
        data=json_data(d)
    _install(path,data)

def configure():
    reader.BASELINE=BASELINE;reader.PRIOR=PRIOR
    reader.SEED='Theory265-eighth-disjoint-source-role-frame-2026-09-25-v1'
    for key,suffix in [('MANIFEST','selection-frame-v1.json'),('RECORDS','selection-frame-records-v1.jsonl.gz'),
          ('FAMILIES','selection-frame-families-v1.json'),('CHECKS','selection-frame-rule-checks-v1.jsonl.gz'),
          ('EXCEPTIONS','selection-frame-exceptions-v1.json'),('PROBE','selection-frame-probe-v1.json')]:
        setattr(reader,key,'adjudication/theory265/'+suffix)
    reader.exclusion=exclusion;reader.install=current_install

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('command',choices=['prepare','probe']);args=parser.parse_args()
    configure()
    if args.command=='prepare':reader.prepare(ROOT.parent/'wiring-assist/batch-006-search.sqlite')
    else:reader.probe()
