"""One-time recoverable archive of our uncommitted pre-review publication."""
from pathlib import Path
import shutil,subprocess,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
ARCH=ROOT/'development-evidence/theory303-pre-absorption-guard'
def main():
 assert not ARCH.exists(),'archive is append-only; do not rerun'
 paths=[p for p in (ROOT/'atlas-deltas/theory303').rglob('*') if p.is_file()]
 paths += [ROOT/f'work-{i}.md' for i in range(39950,39979)]
 paths += [ROOT/f'evidence/Theory303-work-{i}-v1.json' for i in range(39950,39979)]
 paths += [ROOT/p for p in ['theory303-publication-spec.json','theory303-publication.json',
  'theory303-coordinate-delta.json','theory303-coordinate-delta.jsonl','theory303-sketch.json',
  'theory303-search-reviewed.md','theory303-search-reviewed.json','theory303-policy.json']]
 copies=[ROOT/p for p in ['apoly/theory303_campaign.py','apoly/theory303_sketch.py',
  'apoly/theory303_publish.py','apoly/theory303_auxiliary.py']]
 records=[]
 for p in paths+copies:
  assert p.is_file(),str(p)
  rel=p.relative_to(ROOT)
  assert not subprocess.check_output(['git','ls-files','--',str(rel)],cwd=ROOT),str(rel)
  records.append({'original_path':str(rel),'archived_path':str((ARCH/rel).relative_to(ROOT)),
   'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'action':'copy' if p in copies else 'move'})
 for p in paths+copies:
  target=ARCH/p.relative_to(ROOT);target.parent.mkdir(parents=True,exist_ok=True)
  (shutil.copy2 if p in copies else shutil.move)(str(p),str(target))
 # Print receipt for main-agent apply_patch, rather than silently editing files.
 print(json.dumps({'schema':'Theory303PrepublicationArchive-v1','files':records,
  'reason':'independent review found an omitted two-sided absorption premise in portable search contract; native mathematical proof already includes it',
  'status':'superseded development publication, never committed as current or used for execution',
  'reconstruction':'resolve original_path through this archived_path mapping; other inputs unchanged',
  'automatic_promotions':0},indent=2))
if __name__=='__main__':main()
