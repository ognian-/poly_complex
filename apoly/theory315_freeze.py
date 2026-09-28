"""Freeze reviewed new runtime and necessary inherited dependencies."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
 parent=json.loads((ROOT/'theory314-runtime-dependencies.json').read_text())
 pins={x['path']:x['sha256'] for x in parent['pins']}
 names=('hodge','geometry','hom','transfer','metric','filtered','rdic')
 paths=['theory314-runtime-dependencies.json','theory315-finite.md','theory315-finite.json']
 paths+=['apoly/theory315_'+n+'.py' for n in names]
 paths+=['theory315-'+n+'.md' for n in names]
 versions={'hodge':'-v2','metric':'-v4','rdic':'-v5'}
 paths+=['theory315-'+n+versions.get(n,'')+'.json' for n in names]
 for p in paths:pins[p]=file_sha(ROOT/p)
 for p,h in pins.items():assert file_sha(ROOT/p)==h,p
 path='theory315-runtime-dependencies.json'
 install(path,json_data({'schema':'Theory315RuntimeClosure-v1','pins':[
  {'path':p,'sha256':h} for p,h in sorted(pins.items())],
  'authority':'reviewed receiver mathematics; inheritance is dependency pinning, not ritual replay',
  'automatic_promotions':0}))
 print(file_sha(ROOT/path),flush=True)
if __name__=='__main__':build()
