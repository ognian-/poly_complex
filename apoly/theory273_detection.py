"""Finite algebra behind detection; not a finite model of the Chow variety."""
from fractions import Fraction as Q
from theory258_constructors import matrix, identity, zero, rational_chain_contraction

GOOD = {'coefficient':'Q','ranks':[4,2],
        'boundaries':[[[0,0],[0,0],[1,0],[0,1]]]}
BAD = {'coefficient':'Q','ranks':[4,3],
       'boundaries':[[[0,0,1],[0,0,0],[1,0,0],[0,1,0]]]}

def convolution(a,b):
    return tuple(sum((a[j]*b[(i-j)%4] for j in range(4)),Q(0)) for i in range(4))

def check():
    e=tuple(Q(x,4) for x in (1,-1,1,-1))
    half=(Q(1,2),Q(-1,2),Q(0),Q(0))
    assert convolution(e,e)==e
    assert convolution(half,half)!=half
    p=matrix([[1,0,0,0],[0,1,0,0]],2,4)
    i=matrix([[1,0],[0,1],[0,0],[0,0]],4,2)
    assert p*i==identity(2)
    assert p*matrix(GOOD['boundaries'][0],4,2)==zero(2,2)
    assert p*matrix(BAD['boundaries'][0],4,3)!=zero(2,3)
    good=rational_chain_contraction(GOOD)
    bad=rational_chain_contraction(BAD)
    assert good['homology_ranks']==[2,0]
    assert bad['homology_ranks']==[1,0]
    # The displayed projection descends only for the first relation space.
    return {'C4_idempotent':[str(x) for x in e],
            'wrong_half_projector_rejected':True,
            'positive_homology':good,'hostile_homology':bad,
            'positive_projection_descends':True,'hostile_projection_descends':False,
            'authority':'finite exact algebra only; Chow geometry proved separately'}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory273-detection-validation.json',json_data(check()))
