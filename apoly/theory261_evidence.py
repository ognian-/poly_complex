"""Campaign-native exact witnesses, separately scoped from geometric proofs."""
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory261_lattices import construct,cm_diagonal_packet,dihedral_packet
from theory261_cm_cycles import construct as cm
from theory261_hodge import (split_cube_ext2_kernel,split_cover_central_branches,
                            even_hyperelliptic_canonical_divisor,punctured_p1_unit)
from theory261_roos import construct as roos

def build():
    cases={name:construct('stabilizer-equality',p) for name,p in
      [('cm',cm_diagonal_packet()),('squared-characters',cm_diagonal_packet(2)),
       ('dihedral-raw',dihedral_packet(False)),('dihedral-even',dihedral_packet(True))]}
    profiles=[]
    for n in range(1,5):
        dims=[]
        for p in range(n+1):
            v=cm('cm-cycle-basis',{'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':n,'codimension':p})
            assert v['status']=='constructed'
            dims.append(v['value'])
        profiles.append({'n':n,'degrees':dims})
    out={'schema':'Theory261NativeEvidence-v1','lattices':cases,'CM_profiles':profiles,
      'split_trace_kernel':split_cube_ext2_kernel(),'central_cover':split_cover_central_branches(),
      'marked_curve':even_hyperelliptic_canonical_divisor(3),
      'unit':punctured_p1_unit(1,[0],[1]),'constant_control':punctured_p1_unit(2,[0],[0]),
      'graph_roos':roos('graph_roos_split',{'coefficient':'Z',
        'graphs':[{'vertices':2,'edges':[[0,1],[0,0]]} for _ in range(2)],
        'bonds':[{'degree0':[[0,1],[-1,2]],'degree1':[[1,1],[0,1]]}]}),
      'automatic_promotions':0,'authority':'finite exact receipts; geometric and all-n proofs in separately reviewed notes',
      'sources':{p:file_sha(ROOT/p) for p in ['apoly/theory261_lattices.py','apoly/theory261_cm_cycles.py',
        'apoly/theory261_hodge.py','apoly/theory261_roos.py']}}
    install('theory261-native-evidence.json',json_data(out))

if __name__=='__main__':build()
