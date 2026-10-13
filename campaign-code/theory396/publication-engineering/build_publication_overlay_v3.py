#!/usr/bin/env python3
"""Append-only namespace overlay for the frozen Theory396 publication engine.

Only paths and the extra filesystem nesting change. Source mathematics and
publication schemas remain in the root-authorized serializer and input packets.
"""
from pathlib import Path
from hashlib import sha256
import difflib,json
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
BASE=ROOT/'campaign-code/theory396/publication-prep'
DEST=HERE/'publication-prep-v3'
MAPPINGS={
 'review-runtime/review-v1.json':'runtime-review/advisory-packet-v2.json',
 'review-runtime/trajectory/evaluation-v1.json':'trajectory-policy/evaluation-v1.json',
 'review-runtime/trajectory/publication-qualification-v1.json':'trajectory-policy/publication-qualification-v1.json',
}
def pin(path):
 data=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(data),sha256=sha256(data).hexdigest())
def save(path,data):
 if path.exists() and path.read_bytes()!=data:raise ValueError('Immutable overlay differs: '+str(path))
 if not path.exists():path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
def main():
 rows=[];diffs=[]
 for path in sorted(BASE.glob('*.py')):
  old=path.read_text();new=old.replace('parents[3]','parents[4]')
  for left,right in MAPPINGS.items():new=new.replace(left,right)
  target=DEST/path.name;save(target,new.encode())
  rows.append(dict(predecessor=pin(path),overlay=pin(target),changed=old!=new))
  if old!=new:diffs.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=str(path.relative_to(ROOT)),tofile=str(target.relative_to(ROOT))))
 manifest=dict(schema='Theory396PublicationNamespaceOverlay-v3',automatic_promotions=0,source_mathematics_changed=False,admission_performed=False,paths=MAPPINGS,filesystem_adjustment='Path(__file__).resolve().parents[3] becomes parents[4] at one additional directory nesting.',unchanged_external_namespace='Frozen blind reference declaration and question resolver remain in original publication-prep; identical logic and pinned original files remain authoritative.',files=rows)
 save(HERE/'publication-overlay-manifest-v3.json',(json.dumps(manifest,sort_keys=True,indent=2)+'\n').encode())
 save(HERE/'publication-overlay-diff-v3.patch',''.join(diffs).encode())
 print(json.dumps(dict(status='OVERLAY-READY-NO-PUBLICATION',files=len(rows),changed=sum(r['changed']for r in rows),runner=str((DEST/'run_publication_v14.py').relative_to(ROOT)))))
if __name__=='__main__':main()
