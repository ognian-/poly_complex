"""Content-addressed cache for verified dependency BYTES, never checker results."""
from pathlib import Path
from hashlib import sha256
import fcntl,os,tempfile
def get(raw,digest,cache):
 if sha256(raw).hexdigest()!=digest:raise ValueError('caller bytes do not match digest')
 cache=Path(cache);cache.mkdir(parents=True,exist_ok=True);target=cache/digest;lock=cache/(digest+'.lock')
 if cache.is_symlink()or target.is_symlink()or lock.is_symlink():raise ValueError('cache symlink refused')
 with lock.open('a+b')as guard:
  fcntl.flock(guard,fcntl.LOCK_EX)
  hit=target.exists()
  if hit:
   with target.open('rb')as f:copy=f.read(len(raw)+1)
   if copy!=raw or sha256(copy).hexdigest()!=digest:raise ValueError('corrupt cache entry')
  else:
   fd,name=tempfile.mkstemp(prefix=digest+'.',dir=cache)
   try:
    with os.fdopen(fd,'wb')as f:f.write(raw);f.flush();os.fsync(f.fileno())
    os.chmod(name,0o444);os.replace(name,target)
   finally:
    if os.path.exists(name):os.unlink(name)
   copy=target.read_bytes()
   if copy!=raw:raise ValueError('cache publication mismatch')
  return copy,hit
