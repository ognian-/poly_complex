"""Field-aware provenance/hash supplement; no historical mathematical replay."""
import argparse
import json
from collections import Counter
import theory264_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, MANIFEST
from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources, require
from theory263_coordinates import shape


def run(write=False):
    s=SnapshotSources();out=[]
    for row in selected():
        if row['collection']!='coordinates':continue
        p,occ=s.selected_occurrence(row);path=p['provenance']['path']
        data=s.text(path) if path.endswith('.md') else s.data(path)
        field='source_sha256' if 'source_sha256' in p['provenance'] else 'source_digest'
        cited=p['provenance'][field]
        kind='raw-byte-sha256' if cited==s.pins[path] else 'embedded-semantic-digest' if isinstance(data,dict) and cited==data.get('digest') else None
        require(kind is not None,'native provenance mismatch: '+p['id'])
        require(shape(p['values'])==p['shape'],'shape mismatch')
        require(digest(p['values'])==p['raw_value_hash'],'value hash mismatch')
        require(p['shape_hash'] in (digest(p['shape']),digest({'type':p['coordinate_type'],'shape':p['shape'],'symmetry':p['symmetry']}),digest({'coordinate_type':p['coordinate_type'],'shape':p['shape'],'symmetry':p['symmetry']})),'shape hash convention absent')
        out.append({'record_id':row['record_id'],'payload_sha256':row['payload_sha256'],
            'source_path':path,'provenance_field':field,'cited_digest':cited,'pin_kind':kind,
            'provenance_verified':True,'shape_verified':True,'raw_value_hash_verified':True,
            'historical_shape_hash_verified':True,'mathematical_claim_verified':False})
    require(all(s.verify_unchanged().values()),'source changed')
    packet={'schema':'Theory264CoordinateIntegrityAdvisory-v1','checked':len(out),'records':out,
        'field_schemas':dict(Counter(r['provenance_field'] for r in out)),
        'source_pins':s.pins,'selection_manifest_sha256':file_sha(ROOT/MANIFEST),
        'coordinate_contract_packet_sha256':file_sha(ROOT/'theory264-bulk-coordinate-review.json'),
        'code_sha256':file_sha(ROOT/'apoly/theory264_coordinate_integrity.py'),
        'automatic_promotions':0,'main_adjudication_status':'pending',
        'audit_note':'An initial source_digest-only diagnostic incorrectly flagged six source_sha256 records; the native publisher schemas and this field-aware check resolve all six. No source or historical coordinate was changed.'}
    if write:install('theory264-bulk-coordinate-integrity.json',json_data(packet))
    print({'checked':len(out),'field_schemas':packet['field_schemas'],'all_checks_passed':True})

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true')
    run(parser.parse_args().write)
