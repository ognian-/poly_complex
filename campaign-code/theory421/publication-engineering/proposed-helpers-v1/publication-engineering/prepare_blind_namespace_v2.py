"""Declare the root-selected blind packet's literal repository namespace."""
from pathlib import Path
from hashlib import sha256
import argparse,json,sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
sys.path.insert(0,str(ROOT/'campaign-code/theory421/publication-prep'))
import preflight_v3 as preflight
from publication_io_v1 import read,pin,require

def build():
    packet=preflight.blind_packet_path()
    rows=preflight.reference_inventory(read(packet))
    result=dict(schema='ReferenceNamespaceDeclaration-v1',automatic_promotions=0,root_blind_adjudication=pin('campaign-code/theory421/root/blind-publication-adjudication-v1.json'),packet=pin(packet),namespace='repository-relative',namespace_inferred_at_runtime=False,pin_occurrence_count=len(rows),pin_occurrences=rows,opening_alias_handling='Only byte-and-digest-identical capture-pinned immutable predecessor snapshots qualify the two mutable opening aliases; original packet bytes remain unchanged.')
    result['exact_external_provenance_projections']=[dict(original=preflight.BLIND_EXTERNAL_ORIGINAL,snapshot=preflight.BLIND_EXTERNAL_SNAPSHOT)] if any(row['reference']==preflight.BLIND_EXTERNAL_ORIGINAL for row in rows) else []
    preflight.check_declared_packet_refs(packet,declaration=result)
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--apply',action='store_true');a=p.parse_args()
    result=build();raw=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode();path=ROOT/preflight.BLIND_NAMESPACE
    if a.apply:
        require(not path.exists() or path.read_bytes()==raw,'Existing immutable namespace differs')
        if not path.exists():path.write_bytes(raw)
    print(json.dumps(dict(status='INSTALLED'if a.apply else'PREVIEW-ONLY',output=dict(path=preflight.BLIND_NAMESPACE,bytes=len(raw),sha256=sha256(raw).hexdigest()),pin_occurrences=len(result['pin_occurrences']),automatic_promotions=0,authority_changed=False),indent=2))
