"""Freeze new runtime mathematics and inherited necessary dependency closure."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
 parent=json.loads((ROOT/'theory313-runtime-dependencies.json').read_text())
 pins={x['path']:x['sha256'] for x in parent['pins']}
 names=('hodge','geometry','hom','transfer','metric','filtered','finite')
 paths=['theory313-runtime-dependencies.json','theory314-hodge-clarification.md',
        'theory314-quotient.md','theory314-quotient-v2.json']
 paths += ['apoly/theory314_'+n+'.py' for n in names]
 paths += ['theory314-'+n+'.md' for n in names]
 paths += ['theory314-'+n+('-v2' if n in ('metric','finite') else '')+'.json' for n in names]
 for p in paths: pins[p]=file_sha(ROOT/p)
 # Hodge uses explicitly pinned predecessor/source evidence in addition to parent closure.
 h=json.loads((ROOT/'theory314-hodge.json').read_text())
 for key in ('dependency_pins','artifact_pins'):
  for row in h.get(key,[]): pins[row['path']]=row['sha256']
 for p,h in pins.items(): assert file_sha(ROOT/p)==h,p
 path='theory314-runtime-dependencies.json'
 install(path,json_data({'schema':'Theory314RuntimeClosure-v1','pins':[
   {'path':p,'sha256':h} for p,h in sorted(pins.items())],
   'authority':'reviewed explicit receivers; pinned inputs are necessary dependencies, not replay requests',
   'automatic_promotions':0}))
 print(file_sha(ROOT/path),flush=True)

if __name__=='__main__':build()
