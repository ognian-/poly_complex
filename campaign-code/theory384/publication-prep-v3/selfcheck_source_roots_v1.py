"""Narrow read-only corpus authority checks for the actual source-pinning failure."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import publication_io_v1 as io
checks={}
def rejected(f):
 try:f()
 except ValueError:return True
 return False
with TemporaryDirectory() as d:
 base=Path(d);root=base/'poly_complex';root.mkdir();(base/'poly-assist').mkdir();(base/'openai/math').mkdir(parents=True);(base/'openai/elsewhere').mkdir();(base/'foreign').mkdir()
 old=io.ROOT;io.ROOT=root
 try:
  for name,p in [('repo',root/'inside'),('assist',base/'poly-assist/source'),('oai',base/'openai/math/source')]:
   p.write_text('pinned source')
   checks[name+'_absolute_read']=io.path_for(p)==p
   checks[name+'_relative_read']=io.path_for(Path('..')/p.relative_to(base))==p
  for name,p in [('assist',base/'poly-assist/output'),('oai',base/'openai/math/output'),('sibling',base/'openai/elsewhere/output'),('foreign',base/'foreign/output')]:
   checks[name+'_write_rejected']=rejected(lambda p=p:io.path_for(p,write=True))
  checks['repo_write_allowed']=io.path_for('new-output',write=True)==root/'new-output'
  checks['openai_sibling_read_rejected']=rejected(lambda:io.path_for('../openai/elsewhere/source'))
  checks['traversal_read_rejected']=rejected(lambda:io.path_for('../openai/math/../../foreign/source'))
  (base/'openai/math/escape').symlink_to(base/'foreign',target_is_directory=True)
  checks['source_symlink_escape_rejected']=rejected(lambda:io.path_for('../openai/math/escape/source'))
  (root/'output-link').symlink_to(root/'inside')
  checks['output_symlink_rejected']=rejected(lambda:io.path_for('output-link',write=True))
 finally:io.ROOT=old
assert all(checks.values()),checks
print(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0)))
