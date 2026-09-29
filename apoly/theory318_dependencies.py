"""Freeze inherited and new mathematical runtime sources after main review."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    old=json.loads((ROOT/'theory317-runtime-dependencies.json').read_text())['pins']
    for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
    paths={r['path'] for r in old}
    paths.update(['theory317-runtime-dependencies.json','apoly/theory317_services.py',
      'apoly/theory317_interfaces.py','apoly/theory318_dependencies.py','theory315-rdic-v5.json'])
    for name in ('rdic','ruler','hodge','geometry','transfer','metric','overlap','corner'):
        receipt=f'theory318-{name}'+('-v2' if name in ('hodge','overlap') else '')+'.json'
        paths.update([f'apoly/theory318_{name}.py',f'theory318-{name}.md',receipt])
    for name in ('root','ruler','hodge','rdic'):
        paths.add(f'theory318-review-{name}.md')
    install('theory318-runtime-dependencies.json',json_data({'schema':'Theory318RuntimeDependencies-v1',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],
      'authority':'main reviewed local proofs and inherited runtime closure; literal receivers only',
      'automatic_promotions':0}))
    print(file_sha(ROOT/'theory318-runtime-dependencies.json'))

if __name__=='__main__':build()
