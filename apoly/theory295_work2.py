"""Free-chain verification of the native universal torsion reduction."""
from theory294_work2 import add

DEG={'B':2,'D':0,'Z':1,'C':2,'eta':1}
DIF={'B':{('Z',):1,('D','eta'):1},'D':{},'Z':{},'C':{('eta',):-2},'eta':{}}
def boundary(chain):
    out={}
    for word,coef in chain.items():
        degree=0
        for i,a in enumerate(word):
            for v,c in DIF[a].items():add(out,word[:i]+v+word[i+1:],coef*c*(-1)**degree)
            degree+=DEG[a]
    return out

def audit():
    T={('C','eta'):1,('eta','C'):1}
    assert boundary(T)=={}
    assert boundary({('C','C'):-1})=={k:2*v for k,v in T.items()}
    W={('B','eta'):2,('D','C','eta'):1,('Z','C'):-1}
    rhs=boundary({('B','C'):-1})
    for k,v in T.items():add(rhs,('D',)+k,v)
    assert W==rhs and boundary(W)=={}
    assert 0*3+(-1)*(-1)==1 # E_x . (3H-E_x-E_y-E_z)
    return {'schema':'Theory295UniversalSecondaryCycle-v1',
      'literal_identity':'W=-d(B C)+D(C eta+eta C)',
      'universal_cycle':'T=C eta+eta C','native_doubled_filler':'-C C',
      'D_Pic_coordinates':[3,-1,-1,-1],'exceptional_retraction_intersection':1,
      'order_W_equals_order_T':True,'T_nonzero_proved':False,
      'chain_intersection_everywhere_defined':False,'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory295-work2.json',json_data(audit()))
