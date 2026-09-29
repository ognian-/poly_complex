"""Freeze necessary inherited and reviewed native runtime; no authority by hash alone."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
    parent=json.loads((ROOT/'theory315-runtime-dependencies.json').read_text())
    pins={x['path']:x['sha256'] for x in parent['pins']}
    paths=['theory315-runtime-dependencies.json']
    for n in ('hodge','geometry','hom','transfer','metric','rdic','quotient'):
        paths.extend(['apoly/theory316_'+n+'.py','theory316-'+n+'.md',
          'theory316-'+n+('-v2' if n in ('rdic','quotient') else '')+'.json'])
    for p in paths:pins[p]=file_sha(ROOT/p)
    for p,h in pins.items():assert file_sha(ROOT/p)==h,p
    name='theory316-runtime-dependencies.json'
    install(name,json_data({'schema':'Theory316RuntimeClosure-v1','pins':[
      {'path':p,'sha256':h} for p,h in sorted(pins.items())],
      'authority':'receiver-local proofs and exact checks reviewed independently; inheritance is dependency pinning',
      'automatic_promotions':0}))
    print(file_sha(ROOT/name),flush=True)
if __name__=='__main__':build()
