"""Root-only additive installation of the six reviewed namespace repair files."""
from pathlib import Path
from hashlib import sha256
import argparse,json,os,tempfile
HERE=Path(__file__).resolve().parent;R=HERE.parents[3]
NAMES={'preflight_v4.py','run_publication_v14.py','publish_scoped_math_v9.py','assemble_records_v11.py','finalize_continuity_v6.py','blind-reference-namespace-v1.json'}
def require(ok,message):
 if not ok:raise ValueError(message)
def path(p):
 target=R/p;require(not Path(p).is_absolute()and '..'not in Path(p).parts and target.resolve().is_relative_to(R)and not target.is_symlink(),'Unsafe source or target');return target
def pin(p):
 b=path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--apply',action='store_true');ap.add_argument('--root-adjudicated',action='store_true');a=ap.parse_args();require(not a.apply or a.root_adjudicated,'Apply requires explicit root adjudication')
 plan=json.loads((HERE/'install-plan-v1.json').read_bytes());validation=json.loads((HERE/'actual-preflight-validation-v1.json').read_bytes());require(validation['status']=='PASS'and validation['install_plan']==pin(str((HERE/'install-plan-v1.json').relative_to(R))),'Actual preflight does not validate this exact plan')
 rows=plan['files'];prefix='campaign-code/theory395/publication-prep/';require({r['destination']for r in rows}=={prefix+n for n in NAMES}and len(rows)==6,'Unexpected installation scope')
 for row in rows:
  for key in ('source','candidate'):
   if key in row:require(pin(row[key]['path'])==row[key],'Changed '+key+' bytes')
  target=path(row['destination']);raw=path(row['candidate']['path']).read_bytes();require(not target.exists()or target.read_bytes()==raw,'Existing destination differs; immutable originals are never overwritten')
 if a.apply:
  for row in rows:
   target=path(row['destination']);raw=path(row['candidate']['path']).read_bytes()
   if target.exists():continue
   fd,tmp=tempfile.mkstemp(prefix='.'+target.name+'.',dir=target.parent)
   try:
    with os.fdopen(fd,'wb')as out:out.write(raw);out.flush();os.fsync(out.fileno())
    os.link(tmp,target)
   finally:os.unlink(tmp)
 print(json.dumps(dict(status='ROOT-INSTALLED-ADDITIVE-ENGINE'if a.apply else'INSTALL-PREVIEW-PASS',files=[r['destination']for r in rows],repository_writes=6 if a.apply else 0,automatic_promotions=0,atlas_published=False,search_activated=False)))
if __name__=='__main__':main()
