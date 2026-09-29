"""Actual torus line-bundle tensors and constant Dolbeault matrix deformations."""
from copy import deepcopy
from fractions import Fraction as Q
from theory317_transfer import rational,wedge,plus,scaled,terms
from theory257_adjudication import ROOT,install,json_data,file_sha

def transpose(A):return [list(x) for x in zip(*A)]
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def sub(A,B):return [[a-b for a,b in zip(x,y)] for x,y in zip(A,B)]
def comm(A,B):return sub(mm(A,B),mm(B,A))
def zero(A):return all(not x for row in A for x in row)
def ser(A):return [[str(x) for x in row] for row in A]
def matrix(A):
    if type(A) is not list or len(A)!=2 or any(type(r) is not list or len(r)!=2 for r in A):raise ValueError('literal two by two matrix')
    return [[rational(v) for v in row] for row in A]

I=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
J=[[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]]
K=mm(I,J)
ALPHA={(0,1):Q(1),(2,3):Q(-1)}
def pull(A,form):
    out={}
    for ij,c in form.items():
        term={():c}
        for i in ij:term=wedge(term,{(j,):Q(x) for j,x in enumerate(A[i]) if x})
        out=plus(out,term)
    return out

def tensors():
    n=[[-int(i==j) for j in range(4)] for i in range(4)]
    unit=[[-x for x in row] for row in n]
    assert all(mm(A,A)==n and mm(transpose(A),A)==unit for A in (I,J,K))
    assert mm(J,I)==[[-x for x in row] for row in K]
    assert all(pull(A,ALPHA)==ALPHA for A in (I,J,K))
    square=wedge(ALPHA,ALPHA);assert square=={(0,1,2,3):Q(-2)}
    return {'I':I,'J':J,'K':K,'alpha':terms(ALPHA),'alpha_squared':terms(square),
            'all_quaternion_metric_and_curvature_identities':True}

def fixture():
    return {'receiver':'projective-flat-torus-L-plus-L-Dolbeault','coefficient':'Q-in-C',
            'U':[['0','1'],['0','0']],'V':[['0','2'],['0','0']]}

def receive_packet(p):
    if type(p) is not dict or set(p)!=set(fixture()):raise ValueError('exact torus Dolbeault packet')
    if p['receiver']!=fixture()['receiver'] or p['coefficient']!='Q-in-C':raise ValueError('fixed projective torus receiver')
    U,V=matrix(p['U']),matrix(p['V']);R=comm(U,V)
    curvature=[comm(A,B) for A,B in ((U,V),(U,transpose(U)),(U,transpose(V)),(V,transpose(V)))]
    return {'schema':'NativeHyperkahlerDolbeault-v1','input':deepcopy(p),'tensors':tensors(),
      'commutator':ser(R),'integrable_constant_Dolbeault_operator':zero(R),
      'leading_tangent_has_second_order_extension':zero(R),
      'chosen_unitary_twist_is_flat':all(zero(C) for C in curvature),
      'chosen_connection_curvature_commutator_observers':[ser(C) for C in curvature],
      'Ext_dimensions':[4,8,4],'fixed_chern_character_coordinates':['2','2','-2'],
      'chern_axes':['rank','coefficient of alpha','coefficient of normalized volume'],
      'new_Hodge_class_produced':False,'polystable_receiver_not_stable_theorem_input':True,
      'all_twistor_fibres_claimed_projective':False,'automatic_promotions':0}

if __name__=='__main__':
    positive=receive_packet(fixture())
    bad=receive_packet({**fixture(),'V':[['0','0'],['1','0']]})
    diagonal=receive_packet({**fixture(),'U':[['1','0'],['0','2']],'V':[['3','0'],['0','4']]})
    assert positive['integrable_constant_Dolbeault_operator'] and not positive['chosen_unitary_twist_is_flat']
    assert not bad['leading_tangent_has_second_order_extension'];assert diagonal['chosen_unitary_twist_is_flat']
    install('theory319-hyperkahler.json',json_data({'schema':'Theory319Hyperkahler-v1',
      'nilpotent_integrable':positive,'obstructed_tangent':bad,'unitary_flat_twist':diagonal,
      'proof':{'path':'theory319-hyperkahler.md','sha256':file_sha(ROOT/'theory319-hyperkahler.md')},
      'authority':'written global bundle and obstruction proofs, exact constant tensor companions','automatic_promotions':0}))
    print('PASS native curvature, Dolbeault commutator and topology separator')
