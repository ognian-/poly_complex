"""Stage exact external provenance snapshot; preserve raw blind packet bytes."""
from pathlib import Path
from hashlib import sha256
import json,ast,difflib
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;D='campaign-code/theory418/';stage=E/'proposed-helpers-v3';stage.mkdir(exist_ok=True)
source=Path('/home/ogi-agent/github/poly_complex-theory417-search-view/.policy-search-view.json');b=source.read_bytes();assert len(b)==1311 and sha256(b).hexdigest()=='53bb777e79cbc3b877bdccdb23c4680825b92bb499bba7e643ac28ef0bda110e'
snapshot=E/'blind-external-view-snapshot-v1.json'
if snapshot.exists():assert snapshot.read_bytes()==b
else:snapshot.write_bytes(b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
pre=R/D/'publication-prep/preflight_v3.py';s=pre.read_text()
anchor='def check_refs(value, seen=None, reference_base=None):'
insert='''# A single frozen external provenance pin is projected to an exact-byte local
# snapshot. This grants neither general external access nor recomputation credit.
BLIND_EXTERNAL_ORIGINAL = dict(path='/home/ogi-agent/github/poly_complex-theory417-search-view/.policy-search-view.json', bytes=1311, sha256='53bb777e79cbc3b877bdccdb23c4680825b92bb499bba7e643ac28ef0bda110e')
BLIND_EXTERNAL_SNAPSHOT = dict(path=D+'publication-engineering/blind-external-view-snapshot-v1.json', bytes=1311, sha256='53bb777e79cbc3b877bdccdb23c4680825b92bb499bba7e643ac28ef0bda110e')

def blind_external_projection(ref):
    if ref.get('path') != BLIND_EXTERNAL_ORIGINAL['path']:
        return ref
    require({key:ref[key] for key in ('path','bytes','sha256')} == BLIND_EXTERNAL_ORIGINAL, 'External blind provenance bytes or digest changed')
    require(pin(BLIND_EXTERNAL_SNAPSHOT['path']) == BLIND_EXTERNAL_SNAPSHOT, 'Exact external blind provenance snapshot changed')
    return BLIND_EXTERNAL_SNAPSHOT

'''
assert anchor in s;s=s.replace(anchor,insert+anchor)
s=s.replace("qualified=reference_path(value['path'],reference_base)","projected=blind_external_projection(value)\n            qualified=reference_path(projected['path'],reference_base)")
s=s.replace("value=read(path);occurrences=reference_inventory(value)","value=read(path);occurrences=reference_inventory(value)\n    projections=[dict(original=BLIND_EXTERNAL_ORIGINAL,snapshot=BLIND_EXTERNAL_SNAPSHOT)] if any(row['reference']==BLIND_EXTERNAL_ORIGINAL for row in occurrences) else []\n    require(declaration.get('exact_external_provenance_projections')==projections,'External provenance projection must be explicitly declared')")
s=s.replace("ref=row['reference'];source=Path(ref['path'])","ref=blind_external_projection(row['reference']);source=Path(ref['path'])")
ps=stage/'publication-prep/preflight_v3.py';ps.parent.mkdir(exist_ok=True);ps.write_text(s);ast.parse(s)
orig=R/D/'publication-engineering/prepare_blind_namespace_v2.py';s=orig.read_text();needle='    preflight.check_declared_packet_refs(packet,declaration=result)';assert needle in s;s=s.replace(needle,"    result['exact_external_provenance_projections']=[dict(original=preflight.BLIND_EXTERNAL_ORIGINAL,snapshot=preflight.BLIND_EXTERNAL_SNAPSHOT)] if any(row['reference']==preflight.BLIND_EXTERNAL_ORIGINAL for row in rows) else []\n"+needle)
pn=stage/'publication-engineering/prepare_blind_namespace_v2.py';pn.parent.mkdir(exist_ok=True);pn.write_text(s);ast.parse(s)
rows=[];diff=[]
for p,t in [(ps,pre),(pn,orig)]:
 rows.append(dict(staged=pin(p),destination=str(t.relative_to(R)),installed_before=pin(t)))
 diff+=difflib.unified_diff(t.read_text().splitlines(True),p.read_text().splitlines(True),fromfile=str(t.relative_to(R)),tofile=str(p.relative_to(R)))
(E/'publication-helper-stage-map-v3.json').write_text(json.dumps(dict(schema='Theory418BlindProvenanceHelperStage-v3',files=rows,snapshot=pin(snapshot),raw_packet_changed=False,external_view_changed=False,automatic_promotions=0,root_adjudicated=False),indent=2)+'\n');(E/'publication-helper-stage-diff-v3.patch').write_text(''.join(diff))
print(json.dumps({'staged_files':len(rows),'snapshot':pin(snapshot)}))
