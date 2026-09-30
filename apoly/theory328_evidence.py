"""Main-generated finite companions; mathematical authority stays in proofs."""
from theory257_adjudication import ROOT,install,json_data,file_sha


def build():
    for slug in ('compiler','incident','marked','spectral'):
        module=__import__('theory328_'+slug)
        doc='theory328-'+slug+'.md';code='apoly/theory328_'+slug+'.py'
        result=module.certificate()
        result['pins']=[{'path':p,'sha256':file_sha(ROOT/p)} for p in (doc,code,'tests/test_theory328_'+slug+'.py')]
        suffix='-evidence-v2.json' if slug=='spectral' else '-evidence.json'
        install('theory328-'+slug+suffix,json_data(result))
    print('PASS four main-owned exact companion records')


if __name__=='__main__':build()
