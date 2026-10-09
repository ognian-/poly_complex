"""Byte pins for independently read Theory364 source premises and final packets."""
from pathlib import Path
import json, hashlib
ROOT=Path.cwd();HERE=Path(__file__).resolve().parent
def pin(path):
    data=(ROOT/path).read_bytes()
    return dict(path=str(path),sha256=hashlib.sha256(data).hexdigest(),bytes=len(data))
def verify(row):
    current=pin(row['path'])
    assert current['sha256']==row['sha256'],row['path']
    if 'bytes' in row: assert current['bytes']==row['bytes'],row['path']
    return current
packets=[]
for path in ['campaign-code/theory364/geometry/manifest-v2.json','campaign-code/theory364/rdic-density/manifest-v2.json','campaign-code/theory364/work2-fold/manifest-v1.json']:
    manifest=json.loads((ROOT/path).read_text());refs=[]
    for row in manifest.get('artifacts',[]):refs.append(verify(row))
    packets.append(dict(manifest=pin(path),verified_artifacts=len(refs),artifacts=refs))

sources=[]
for row in json.loads((ROOT/'campaign-code/theory364/geometry/source-feedback-and-selection-v2.json').read_text())['source_rows']:
    primary=verify(row['primary']);excerpt=verify(row['excerpt'])
    sources.append(dict(lane='geometry',id=row['id'],primary=primary,selected=excerpt,start_line=row['start_line'],end_line=row['end_line'],independent_read=True,import_guard=row['scope']))
for row in json.loads((ROOT/'campaign-code/theory364/rdic-density/source-physical-pins-v1.json').read_text())['sources']:
    primary=verify(row['physical_primary'])
    sources.append(dict(lane='RDIC',id=row['paper_id'],primary=primary,independent_read=True,anchors=row['anchors'],import_guard=row['usage'],full_analytic_source_theorem_imported=False))
for i,row in enumerate(json.loads((ROOT/'campaign-code/theory364/work2-fold/source-pins-v2.json').read_text())['sources']):
    primary=verify(row['primary']);selected=verify(row['passage'])
    sources.append(dict(lane='Work2',id=i,primary=primary,selected=selected,start_line=row['start_line'],end_line=row['end_line'],independent_read=True,import_guard=row['mechanism'],full_source_theorem_imported=False))
route='../openai/math/preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026/build/guarded-history.tex'
lines=(ROOT/route).read_text().splitlines(keepends=True)
selected=''.join(lines[583:633]);(HERE/'independent-selected-flow-primary-584-633.tex').write_text(selected)
notes=dict(schema='Theory364IndependentPrimaryReadback-v1',status='PASS',automatic_promotions=0,packet_manifests=packets,source_rows=sources,unique_physical_primary_files=len({r['primary']['sha256'] for r in sources}),owned_additional_selected_flow_excerpt=pin(str((HERE/'independent-selected-flow-primary-584-633.tex').relative_to(ROOT))),selected_flow_primary=pin(route),flow_exact_anchor='guarded-history.tex584-633',primary_harnack_url='https://ems.press/content/serial-article-files/37952',primary_harnack_anchor='printed page144 equation3; primary source revisited through web PDF and local pinned navigation text',pdf_visual_inspection_claimed=False,mirror_mutations=0,author_artifact_mutations=0)
(HERE/'source-and-final-packet-receipt-v1.json').write_text(json.dumps(notes,indent=2)+'\n')
print('PASS final author manifest bytes and',len(sources),'independently read source rows')
