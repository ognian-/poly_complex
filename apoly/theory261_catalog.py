"""A small reviewed object catalogue, not an inferred binding of every record."""
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory261_lattices import cm_diagonal_packet,dihedral_packet

def entries():
    rows=[]
    def add(i,t,v,doc,names=()):
        rows.append({'id':i,'type':t,'value':v,'names':list(names),
          'binding_evidence':{'path':doc,'sha256':file_sha(ROOT/doc)},
          'binding_scope':'explicit finite native input; not a general record-to-port adapter'})
    for n in (2,3,4):
        add('CM-E'+str(n),'CMProduct',{'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':n,'codimension':1},
            'theory261-cm-cycle-theorem.md',['CM elliptic power '+str(n)])
    add('CM-diagonal','CMClass',{'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':2,
        'codimension':1,'class':[1,0,-1,1,0,1]},'theory261-cm-cycle-theorem.md')
    add('CM-weights','IntegralCharacterPacket',cm_diagonal_packet(),'theory261-character-stabilizers.md')
    for even in (False,True):
        add('dihedral-even' if even else 'dihedral-raw','IntegralCharacterPacket',dihedral_packet(even),
            'theory261-character-stabilizers.md')
    add('unit-t','PuncturedLineUnitInput',{'constant':1,'punctures':[0],'exponents':[1]},
        'theory261-hodge-reopening.md')
    add('mixed-graph-tower','GraphRoosInput',{'coefficient':'Z',
        'graphs':[{'vertices':2,'edges':[[0,1],[0,0]]} for _ in range(2)],
        'bonds':[{'degree0':[[0,1],[-1,2]],'degree1':[[1,1],[0,1]]}]},
        'theory261-homotopy-roos.md')
    return rows

def build():
    install('theory261-native-objects.json',json_data({'schema':'Theory261ReviewedObjects-v1',
      'objects':entries(),'automatic_promotions':0,'authority':'main-reviewed native calibration inputs',
      'universal_atlas_binding':False}))

if __name__=='__main__':build()
