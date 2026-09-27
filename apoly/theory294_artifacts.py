"""Freeze main-owned exact evidence after mathematical review corrections."""
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory294_work2 import audit as work2
from theory294_solid import audit as solid
from theory294_mellin import audit as mellin

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    for name,fn in [('work2',work2),('solid',solid),('mellin',mellin)]:
        install('theory294-'+name+'.json',json_data({**fn(),'written_proof':pin('theory294-'+name+'.md')}))
    install('theory294-spectral-final.json',json_data({'schema':'Theory294SpectralIntegration-final',
      'proof':pin('theory294-spectral.md'),'finite_chain':pin('theory294-circulation.json'),
      'positive_product':pin('theory294-mellin.json'),
      'same_receiver_claim':False,'hidden_filler_mode':[0,4],
      'second_moment_defect':'B*B','group_or_tube_identification':False,'automatic_promotions':0}))
    print('PASS main-owned product/algebra/Mellin evidence')

if __name__=='__main__':build()
