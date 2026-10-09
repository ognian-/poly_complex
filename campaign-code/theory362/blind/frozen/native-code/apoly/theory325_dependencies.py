"""Freeze reviewed new dependencies and the unchanged parent closure."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    old=json.loads((ROOT/'theory324-runtime-dependencies.json').read_text())['pins']
    for row in old: assert file_sha(ROOT/row['path'])==row['sha256'],row['path']
    paths={r['path'] for r in old}|{'theory324-runtime-dependencies.json',
      'apoly/theory324_services.py','apoly/theory324_interfaces.py','apoly/theory325_dependencies.py',
      'apoly/theory325_search.py','apoly/theory325_live_search_current.py'}
    for name in ('specialization','rdic','fold','hodge'):
        paths.update([f'apoly/theory325_{name}.py',f'theory325-{name}.md',f'theory325-{name}.json'])
    paths.update(['theory325-review-root.md','theory325-specialization-review.md',
                  'theory325-rdic-review.md','theory325-fold-review.md',
                  'theory325-hodge-review.md','theory325-runtime-review.md'])
    install('theory325-runtime-dependencies.json',json_data({'schema':'Theory325RuntimeDependencies-v1',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)], 'automatic_promotions':0}))
    print(file_sha(ROOT/'theory325-runtime-dependencies.json'))

if __name__=='__main__':build()
