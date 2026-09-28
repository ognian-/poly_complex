"""Freeze reviewed producer dependencies, without a self-referential service pin."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
    paths=set(json.loads((ROOT/'theory310-proof-dependencies.json').read_text())['pins'])
    paths|={'apoly/theory310_hodge.py','apoly/theory310_metric.py','apoly/theory311_metric_service.py'}
    for k in ('hodge','residual','metric','prym'):
        paths|={'apoly/theory311_'+k+'.py','theory311-'+k+'.json','theory311-'+k+'.md'}
    paths|={'../poly-assist/sources/arxiv/math-0303170v1/source/paper.tex',
      '../poly-assist/sources/arxiv/2609.31604v1/source/main.tex'}
    # Recursively retain every explicitly pinned local source in these proof packets.
    def visit(x):
        if isinstance(x,dict):
            if isinstance(x.get('path'),str) and 'sha256' in x:
                p=x['path']
                if (ROOT/p).is_file():
                    assert file_sha(ROOT/p)==x['sha256'],p
                    paths.add(p)
            for y in x.values():visit(y)
        elif isinstance(x,list):
            for y in x:visit(y)
    for k in ('hodge','residual','metric','prym'):
        visit(json.loads((ROOT/('theory311-'+k+'.json')).read_text()))
    install('theory311-runtime-dependencies.json',json_data({'schema':'Theory311RuntimeDependencies-v1',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],
      'scope':'reviewed producer input closure; facade code separately pinned by search engine',
      'automatic_promotions':0}))
    print(file_sha(ROOT/'theory311-runtime-dependencies.json'))
if __name__=='__main__':build()
