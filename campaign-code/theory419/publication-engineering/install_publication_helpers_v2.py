"""Verify the explicit419 helper stage; only root may opt into installation."""
from pathlib import Path
from hashlib import sha256
import argparse,json,os,tempfile
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');ap.add_argument('--root-adjudicated',action='store_true');a=ap.parse_args();assert not a.apply or a.root_adjudicated,'Explicit root review required'
 manifest=json.loads((E/'publication-helper-stage-map-v3.json').read_bytes());assert manifest['root_adjudicated']is False and manifest['automatic_promotions']==0
 for row in manifest['files']:
  assert pin(row['source']['path'])==row['source'];assert pin(row['staged']['path'])==row['staged'];p=R/row['destination'];assert not p.is_symlink()and p.resolve().is_relative_to(R)
  assert not p.exists()or p.read_bytes()==(R/row['staged']['path']).read_bytes(),'Immutable installed helper differs: '+str(p)
 if a.apply:
  for row in manifest['files']:
   target=R/row['destination'];target.parent.mkdir(parents=True,exist_ok=True)
   if not target.exists():
    with target.open('xb')as f:f.write((R/row['staged']['path']).read_bytes())
 print(json.dumps(dict(status='ROOT-INSTALLED'if a.apply else'PREVIEW-PASS',helpers=len(manifest['files']),automatic_promotions=0,mathematical_admission=False,publication_run=False,root_adjudicated=a.apply),indent=2))
if __name__=='__main__':main()
