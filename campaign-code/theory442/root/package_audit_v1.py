"""Audit portable paper bundles without importing repository modules."""
from pathlib import Path
from hashlib import sha256
import argparse, json, re, shutil, tempfile, zipfile

def pin(path, root):
 b=path.read_bytes();return dict(path=str(path.relative_to(root)),bytes=len(b),sha256=sha256(b).hexdigest())
def audit(root):
 root=root.resolve();files=[p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
 unresolved=[];unsafe=[]
 for p in files:
  if p.suffix not in ('.md','.py','.sh'):continue
  text=p.read_text()
  if p.suffix=='.md':
   for match in re.finditer(r'(?<!!)\[[^\]]+\]\(([^)]+)\)',text):
    target=match.group(1).split('#')[0]
    if not target or '://' in target or target.startswith(('mailto:', chr(92))):continue
    q=(p.parent/target).resolve()
    if not q.is_relative_to(root) or not q.exists():unresolved.append(dict(file=str(p.relative_to(root)),target=target))
  if '/home/ogi-agent/github/' in text or '../../theory' in text:unsafe.append(str(p.relative_to(root)))
 return dict(schema='Theory442PortableLinkAudit-v1',files=len(files),unresolved_links=unresolved,repository_absolute_or_cross_theory_references=unsafe,pins=[pin(p,root) for p in sorted(files)],status='PASS' if not unresolved and not unsafe else 'NEEDS-REVIEW',automatic_promotions=0,mathematical_proof_certified=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('directory');a=p.parse_args();r=audit(Path(a.directory));print(json.dumps(r,indent=2));raise SystemExit(0 if r['status']=='PASS' else 2)
